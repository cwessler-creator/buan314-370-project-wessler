"""Step 04: audit the raw data. REPORT ONLY.

Profiles all 62 columns over the five raw files and lists problems with counts
and three example rows. Writes documentation/data_audit.md and nothing else.
Fixes nothing, drops nothing, saves no data file.

Run: python3 scripts/04_data_audit.py
"""
import html
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "documentation" / "data_audit.md"
YEARS = range(2018, 2023)
FILES = {y: pq.ParquetFile(RAW / f"Combined_Flights_{y}.parquet") for y in YEARS}
COLS = FILES[2018].schema_arrow.names
KEY = ["FlightDate", "Operating_Airline", "Flight_Number_Operating_Airline", "Origin", "Dest", "CRSDepTime"]
# Numbers that are measurements. Every other number is a code, label or calendar part,
# so it gets most common values instead of a mean.
MEASURES = ["DepDelayMinutes", "DepDelay", "ArrDelayMinutes", "AirTime", "CRSElapsedTime",
            "ActualElapsedTime", "Distance", "TaxiOut", "TaxiIn", "ArrDelay", "DivAirportLandings"]
CLOCK = ["CRSDepTime", "DepTime", "ArrTime", "WheelsOff", "WheelsOn", "CRSArrTime"]
TEXT = [c for c in COLS if pa.types.is_string(FILES[2018].schema_arrow.field(c).type)]
# Cutoffs chosen for this audit (they are not from the data dictionary).
EARLY, LATE, TAXI, SLOW, FAST = -120, 1440, 180, 60, 700


def read(y, cols):
    return FILES[y].read(columns=cols)


def cell(v):
    if v is None or (isinstance(v, float) and np.isnan(v)) or v is pd.NaT:
        return "(blank)"
    if isinstance(v, pd.Timestamp):
        return str(v.date())
    if isinstance(v, (float, np.floating)):
        return f"{v:g}" if abs(v) < 1e6 else f"{v:.0f}"
    return str(v).replace("|", "\\|")


def table(header, rows):
    return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header),
            *["| " + " | ".join(cell(v) for v in r) + " |" for r in rows], ""]


# --- data dictionary ---------------------------------------------------------
page = (RAW / "readme.html").read_text(encoding="utf-8", errors="replace")
DICT = {}
for a, b in re.findall(r"<TR><TD>([A-Za-z0-9_ ]+?)\s*</TD><TD>(.*?)</TD></TR>", page, re.S):
    DICT[a.strip()] = re.sub(r"\s+", " ", html.unescape(b)).strip()

# --- 1. profile every column -------------------------------------------------
total = sum(f.metadata.num_rows for f in FILES.values())
profile, values, whole_decimals, whitespace, placeholders = [], {}, [], [], []
for c in COLS:
    counts, missing, types = Counter(), 0, []
    for y in YEARS:
        a = read(y, [c])[c]
        types.append(str(a.type))
        missing += a.null_count
        for s in pc.value_counts(a.drop_null()).to_pylist():
            counts[s["values"]] += s["counts"]
    values[c] = counts
    n = total - missing
    first = types[0] if len(set(types)) == 1 else "; ".join(f"{y} {t}" for y, t in zip(YEARS, types))
    stats, common = [""] * 4, ""
    if c in MEASURES:
        keys = sorted(counts)
        cum = np.cumsum([counts[k] for k in keys])
        mid = [keys[int(np.searchsorted(cum, p, side="right"))] for p in ((n - 1) // 2, n // 2)]
        mean = sum(float(k) * v for k, v in counts.items()) / n
        stats = [f"{keys[0]:g}", f"{sum(mid) / 2:g}", f"{mean:.2f}", f"{keys[-1]:g}"]
    elif c == "FlightDate":
        stats = [str(min(counts).date()), "", "", str(max(counts).date())]
        common = "; ".join(f"{k.date()} ({v:,})" for k, v in counts.most_common(3))
    elif c == "__index_level_0__":
        stats = [f"{min(counts)}", "", "", f"{max(counts)}"]
        common = "; ".join(f"{k} ({v:,})" for k, v in counts.most_common(3))
    else:
        common = "; ".join(f"{cell(k)} ({v:,})" for k, v in counts.most_common(5))
        if c in CLOCK:
            stats = [f"{min(counts):g}", "", "", f"{max(counts):g}"]
    if "double" in types and all(float(k).is_integer() for k in counts):
        whole_decimals.append(c)
    if c in TEXT:
        whitespace += [(c, k, v) for k, v in counts.items() if k != k.strip() or "  " in k]
        placeholders += [(c, k, v) for k, v in counts.items()
                         if k.strip().lower() in {"", "na", "n/a", "none", "null", "nan", "unknown", "unknow", "-", "?", "missing"}]
    profile.append([c, first, f"{missing:,}", f"{100 * missing / total:.2f}", f"{len(counts):,}",
                    *stats, common, DICT.get(c, "UNDOCUMENTED")])
    print("profiled", c, flush=True)

# --- 2. row-level checks -----------------------------------------------------
def mins(s):
    v = s % 2400
    return (v // 100) * 60 + v % 100


def clock_bad(c):
    return lambda d: d[c].notna() & ((d[c] < 0) | (d[c] > 2400) | (d[c] % 100 >= 60))


def clock_delay(act, crs, delay):
    def f(d):
        ok = d[act].notna() & d[delay].notna()
        gap = (mins(d[act]) - mins(d[crs]) - d[delay]) % 1440
        return ok & (gap != 0)
    return f


def flag(flagcol, delay):
    return lambda d: d[delay].notna() & d[flagcol].notna() & ((d[delay] >= 15).astype(float) != d[flagcol])


def group(g, delay):
    return lambda d: d[delay].notna() & d[g].notna() & (np.clip(np.floor(d[delay] / 15), -2, 12) != d[g])


def floor0(m, delay):
    return lambda d: d[delay].notna() & (d[delay].clip(lower=0) != d[m])


def block(b, crs):
    def f(d):
        t = d[crs] % 2400
        h = (t // 100).astype(int)
        label = h.astype(str).str.zfill(2)
        want = np.where(h < 6, "0001-0559", label + "00-" + label + "59")
        return d[b].notna() & (d[b].to_numpy() != want)
    return f


def bday(d):
    return d.FlightDate.dt


def operated(d):
    return ~d.Cancelled & ~d.Diverted


IMPOSSIBLE = [(f"`{c}` is not a valid hhmm clock time", [c], clock_bad(c)) for c in CLOCK] + [
    ("`Origin` equals `Dest`", [], lambda d: d.Origin == d.Dest),
    ("`Cancelled` and `Diverted` both true", ["Cancelled", "Diverted"], lambda d: d.Cancelled & d.Diverted),
    ("Cancelled flight has an arrival time", ["Cancelled", "ArrTime"], lambda d: d.Cancelled & d.ArrTime.notna()),
    ("Cancelled flight has a departure time (it may have left the gate and returned)", ["Cancelled", "DepTime"], lambda d: d.Cancelled & d.DepTime.notna()),
    ("Operated flight (not cancelled, not diverted) has blank `ArrDel15`", ["Cancelled", "Diverted", "CRSArrTime", "ArrTime", "ArrDel15"], lambda d: operated(d) & d.ArrDel15.isna()),
    ("Operated flight has blank `ArrDel15` although `ArrTime` equals `CRSArrTime`", ["CRSArrTime", "ArrTime", "ArrDelay", "ArrDel15"], lambda d: operated(d) & d.ArrDel15.isna() & (d.ArrTime == d.CRSArrTime)),
    ("Operated flight has blank `DepDelay` although `DepTime` equals `CRSDepTime`", ["DepTime", "DepDelay"], lambda d: operated(d) & d.DepDelay.isna() & (d.DepTime == d.CRSDepTime)),
    ("Operated flight has blank `DepTime`", ["Cancelled", "Diverted", "DepTime"], lambda d: operated(d) & d.DepTime.isna()),
    ("Operated flight has blank `DepDelay`", ["Cancelled", "Diverted", "DepTime", "DepDelay"], lambda d: operated(d) & d.DepDelay.isna()),
    ("Operated flight has blank `ArrTime`", ["Cancelled", "Diverted", "ArrTime"], lambda d: operated(d) & d.ArrTime.isna()),
    ("Operated flight has blank `AirTime`", ["Cancelled", "Diverted", "AirTime"], lambda d: operated(d) & d.AirTime.isna()),
    ("Cancelled or diverted flight has `ArrDelay`", ["Cancelled", "Diverted", "ArrDelay"], lambda d: ~operated(d) & d.ArrDelay.notna()),
    ("`Diverted` true but `DivAirportLandings` is 0", ["Diverted", "DivAirportLandings"], lambda d: d.Diverted & (d.DivAirportLandings == 0)),
    ("Not diverted and not cancelled but `DivAirportLandings` is above 0", ["Cancelled", "Diverted", "DivAirportLandings"], lambda d: operated(d) & (d.DivAirportLandings > 0)),
    ("`DivAirportLandings` is 9 (not explained in readme.html; BTS Technical Directive 27 says 9 signifies an air return where the flight was ultimately canceled)", ["Cancelled", "Diverted", "DivAirportLandings"], lambda d: d.DivAirportLandings == 9),
    ("`Year`, `Quarter`, `Month`, `DayofMonth` or `DayOfWeek` (Monday = 1) disagrees with `FlightDate`", ["Year", "Quarter", "Month", "DayofMonth", "DayOfWeek"],
     lambda d: (bday(d).year != d.Year) | (bday(d).quarter != d.Quarter) | (bday(d).month != d.Month) | (bday(d).day != d.DayofMonth) | (bday(d).dayofweek + 1 != d.DayOfWeek)),
    ("`FlightDate` has a time of day other than midnight", [], lambda d: bday(d).normalize() != d.FlightDate),
    ("`ArrDel15` disagrees with `ArrDelay` >= 15", ["ArrDelay", "ArrDel15"], flag("ArrDel15", "ArrDelay")),
    ("`DepDel15` disagrees with `DepDelay` >= 15", ["DepDelay", "DepDel15"], flag("DepDel15", "DepDelay")),
    ("`ArrDelayMinutes` disagrees with `ArrDelay` (early set to 0)", ["ArrDelay", "ArrDelayMinutes"], floor0("ArrDelayMinutes", "ArrDelay")),
    ("`DepDelayMinutes` disagrees with `DepDelay` (early set to 0)", ["DepDelay", "DepDelayMinutes"], floor0("DepDelayMinutes", "DepDelay")),
    ("`ArrivalDelayGroups` disagrees with `ArrDelay`", ["ArrDelay", "ArrivalDelayGroups"], group("ArrivalDelayGroups", "ArrDelay")),
    ("`DepartureDelayGroups` disagrees with `DepDelay`", ["DepDelay", "DepartureDelayGroups"], group("DepartureDelayGroups", "DepDelay")),
    ("`ArrDelay` disagrees with `ArrTime` minus `CRSArrTime` (allowing for midnight)", ["CRSArrTime", "ArrTime", "ArrDelay"], clock_delay("ArrTime", "CRSArrTime", "ArrDelay")),
    ("`DepDelay` disagrees with `DepTime` minus `CRSDepTime` (allowing for midnight)", ["DepTime", "DepDelay"], clock_delay("DepTime", "CRSDepTime", "DepDelay")),
    ("`ActualElapsedTime` is not `TaxiOut` + `AirTime` + `TaxiIn`", ["TaxiOut", "AirTime", "TaxiIn", "ActualElapsedTime"],
     lambda d: d[["TaxiOut", "AirTime", "TaxiIn", "ActualElapsedTime"]].notna().all(axis=1) & (d.TaxiOut + d.AirTime + d.TaxiIn != d.ActualElapsedTime)),
    ("`ArrDelay` minus `DepDelay` is not `ActualElapsedTime` minus `CRSElapsedTime`", ["DepDelay", "ArrDelay", "ActualElapsedTime", "CRSElapsedTime"],
     lambda d: d[["DepDelay", "ArrDelay", "ActualElapsedTime", "CRSElapsedTime"]].notna().all(axis=1) & (d.ArrDelay - d.DepDelay != d.ActualElapsedTime - d.CRSElapsedTime)),
    ("`DepTimeBlk` disagrees with `CRSDepTime`", ["DepTimeBlk"], block("DepTimeBlk", "CRSDepTime")),
    ("`ArrTimeBlk` disagrees with `CRSArrTime`", ["CRSArrTime", "ArrTimeBlk"], block("ArrTimeBlk", "CRSArrTime")),
    ("`DistanceGroup` disagrees with `Distance` (250-mile steps, top group 11)", ["Distance", "DistanceGroup"], lambda d: np.minimum(d.Distance // 250 + 1, 11) != d.DistanceGroup),
    ("`CRSElapsedTime` is blank", ["CRSElapsedTime"], lambda d: d.CRSElapsedTime.isna()),
    ("`CRSElapsedTime` is 0 or negative", ["CRSElapsedTime"], lambda d: d.CRSElapsedTime <= 0),
    ("`ActualElapsedTime` is 0 or negative", ["ActualElapsedTime"], lambda d: d.ActualElapsedTime <= 0),
    ("`AirTime` is 0 or negative", ["AirTime"], lambda d: d.AirTime <= 0),
    ("`TaxiOut` or `TaxiIn` is negative", ["TaxiOut", "TaxiIn"], lambda d: (d.TaxiOut < 0) | (d.TaxiIn < 0)),
    ("`Distance` is 0 or negative", ["Distance"], lambda d: d.Distance <= 0),
]
IMPLAUSIBLE = [
    (f"`ArrDelay` below {EARLY} (over 2 hours early)", ["CRSArrTime", "ArrTime", "ArrDelay"], lambda d: d.ArrDelay < EARLY),
    (f"`DepDelay` below {EARLY} (over 2 hours early)", ["DepTime", "DepDelay"], lambda d: d.DepDelay < EARLY),
    (f"`ArrDelay` above {LATE} (over 1 day late)", ["DepDelay", "ArrDelay"], lambda d: d.ArrDelay > LATE),
    (f"`DepDelay` above {LATE} (over 1 day late)", ["DepDelay", "ArrDelay"], lambda d: d.DepDelay > LATE),
    (f"`TaxiOut` or `TaxiIn` above {TAXI} minutes", ["TaxiOut", "TaxiIn"], lambda d: (d.TaxiOut > TAXI) | (d.TaxiIn > TAXI)),
    (f"Average speed below {SLOW} or above {FAST} miles per hour (`Distance` / `AirTime`)", ["Distance", "AirTime"],
     lambda d: (d.AirTime > 0) & ((d.Distance / d.AirTime * 60 < SLOW) | (d.Distance / d.AirTime * 60 > FAST))),
    ("`Tail_Number` is blank on an operated flight", ["Tail_Number"], lambda d: operated(d) & d.Tail_Number.isna()),
    ("`Tail_Number` does not start with N", ["Tail_Number"], lambda d: d.Tail_Number.notna() & ~d.Tail_Number.fillna("N").str.startswith("N")),
]
NEEDS = {"Cancelled", "Diverted"}
hits = {name: 0 for name, *_ in IMPOSSIBLE + IMPLAUSIBLE}
by_year = {name: {} for name in hits}
examples = defaultdict(list)
extra_cols = {name: cols for name, cols, _ in IMPOSSIBLE + IMPLAUSIBLE}
pairs = defaultdict(Counter)
PAIRS = [("Origin", "OriginAirportID"), ("OriginAirportID", "Origin"), ("OriginAirportID", "OriginAirportSeqID"), ("Origin", "OriginCityName"),
         ("OriginCityName", "OriginState"), ("OriginState", "OriginStateName"), ("OriginState", "OriginStateFips"),
         ("OriginCityName", "OriginCityMarketID"), ("Operating_Airline", "Airline"), ("Airline", "Operating_Airline"),
         ("Operating_Airline", "IATA_Code_Operating_Airline"), ("Operating_Airline", "DOT_ID_Operating_Airline"),
         ("Marketing_Airline_Network", "IATA_Code_Marketing_Airline"), ("Marketing_Airline_Network", "DOT_ID_Marketing_Airline")]
dup_rows, dup_loose = [], []
year_rows, months = {}, Counter()
for y in YEARS:
    cache = {}

    def col(c):
        if c not in cache:
            a = read(y, [c])[c]
            if pa.types.is_string(a.type):
                a = a.dictionary_encode()
            s = a.to_pandas()
            cache[c] = s.astype(object) if c in ("Tail_Number", "DepTimeBlk", "ArrTimeBlk") else s
        return cache[c]

    n = FILES[y].metadata.num_rows
    year_rows[y] = n
    for c in KEY:
        col(c)
    key = pd.DataFrame({c: cache[c] for c in KEY})
    d = key.duplicated(keep=False)
    k2 = [c for c in KEY if c != "CRSDepTime"]
    l = key.duplicated(subset=k2, keep=False)
    if d.any():
        full = FILES[y].read().take(pa.array(np.flatnonzero(d))).to_pandas(ignore_metadata=True)
        full["row_in_file"] = np.flatnonzero(d)
        dup_rows.append(full)
    dup_loose.append((y, int(key.duplicated(subset=k2).sum()), key[l & ~d].sort_values(k2 + ["CRSDepTime"]).head(6)))
    for k, v in key.FlightDate.dt.to_period("M").value_counts().items():
        months[str(k)] += int(v)
    for name, cols, test in IMPOSSIBLE + IMPLAUSIBLE:
        need = set(cols) | NEEDS
        df = key.copy(deep=False)
        for c in need:
            df[c] = col(c)
        if name == "`Origin` equals `Dest`":
            df["Origin"], df["Dest"] = df.Origin.astype(object), df.Dest.astype(object)
        mask = np.asarray(test(df), dtype=bool)
        k = int(mask.sum())
        hits[name] += k
        by_year[name][y] = k
        if k and len(examples[name]) < 3:
            pick = np.flatnonzero(mask)[: 3 - len(examples[name])]
            show = [c for c in KEY] + [c for c in cols if c not in KEY]
            examples[name] += df.iloc[pick][show].values.tolist()
        for c in list(cache):
            if c not in KEY and c not in NEEDS:
                del cache[c]
    for a, b in PAIRS:
        for r in read(y, [a, b]).group_by([a, b]).aggregate([([], "count_all")]).to_pylist():
            pairs[(a, b)][(r[a], r[b])] += r["count_all"]
    print("checked", y, flush=True)

# --- 3. write the report -----------------------------------------------------
KEYH = [f"`{c}`" for c in KEY]
L = ["# Data Audit: Raw Data Before Cleaning", "",
     "Written by scripts/04_data_audit.py. Report only: nothing was fixed, dropped or saved as data.", "",
     f"Files: data/raw/Combined_Flights_2018.parquet to Combined_Flights_2022.parquet, combined for this report ({total:,} rows, {len(COLS)} columns). "
     "One row should be one flight on one date, identified by " + ", ".join(KEYH) + ".", "",
     "## Columns", "",
     "Percentages and counts are of " + f"{total:,} rows. Minimum, median, mean and maximum are given for measurements (non-blank rows only). "
     "Numbers used as codes, clock times (hhmm), flags or calendar parts get their most common values instead; clock times and dates also show minimum and maximum. "
     "Definitions are from data/raw/readme.html.", ""]
L += table(["Column", "Type", "Missing (count)", "Missing (%)", "Distinct values", "Minimum", "Median", "Mean", "Maximum",
            "Most common values (counts)", "Data dictionary definition"], profile)
L += ["## Problems found", "", "Each problem shows up to three example rows, the first found in file order. Cutoffs marked \"implausible\" were chosen for this audit; the data dictionary gives none.", ""]
summary, body = [], []


def add(section, title, count, header, rows, note=""):
    summary.append([section, title, f"{count:,}" if isinstance(count, int) else count])
    body.extend([f"### {section}. {title}", "", f"Count: {count:,}" if isinstance(count, int) else f"Count: {count}", ""])
    if note:
        body.extend([note, ""])
    if rows:
        body.extend(table(header, rows))


# 3.1 duplicates
dups = pd.concat(dup_rows) if dup_rows else pd.DataFrame(columns=COLS)
repeats = int(dups.duplicated(subset=KEY).sum())
content = [c for c in COLS if c != "__index_level_0__"]
exact = int(dups.duplicated(subset=content).sum())
if len(dups):
    dups = dups.sort_values(KEY)
    g = dups.groupby(KEY, sort=False)
    groups = [x for _, x in g][:3]
    differs = Counter(c for _, x in g for c in content if x[c].astype(str).nunique() > 1)
    show = KEY + [c for c in ("Marketing_Airline_Network", "Flight_Number_Marketing_Airline", "Tail_Number", "DepTime", "ArrDelay", "Cancelled") if c not in KEY]
    rows = [[*(r[c] for c in show), r["row_in_file"]] for x in groups for _, r in x.iterrows()]
    add("Duplicates", "Repeated flight identifiers (rows beyond the first)", repeats, [f"`{c}`" for c in show] + ["row in file"], rows,
        f"{len(dups)} rows are involved, in years {sorted(dups.Year.unique().tolist())}. Rows identical in all columns except `__index_level_0__`: {exact}. "
        "Columns that differ within a repeated identifier (number of identifiers): " + (", ".join(f"`{c}` ({v})" for c, v in differs.most_common()) or "none") + ". Both rows of three identifiers are shown.")
loose = sum(n for _, n, _ in dup_loose)
ex = pd.concat([x for _, _, x in dup_loose]).head(6)
add("Duplicates", "Same date, airline, flight number, origin and destination, ignoring departure time (rows beyond the first; includes the repeats above)", loose, KEYH, ex.values.tolist(),
    "By year: " + ", ".join(f"{y} {n:,}" for y, n, _ in dup_loose) + ". Example rows exclude the exact repeated identifiers.")
for title, checks in (("Impossible or inconsistent", IMPOSSIBLE), ("Implausible", IMPLAUSIBLE)):
    for name, cols, _ in checks:
        if hits[name]:
            show = KEY + [c for c in cols if c not in KEY]
            add(title, name, hits[name], [f"`{c}`" for c in show], examples[name],
                "By year: " + ", ".join(f"{y} {k:,}" for y, k in by_year[name].items()) + ".")

# 3.2 spelling
sp = []
for c in TEXT:
    norm = defaultdict(list)
    for k in values[c]:
        norm[re.sub(r"[^a-z0-9]", "", k.lower())].append(k)
    sp += [(c, sorted(v)) for v in norm.values() if len(v) > 1]
clean = []
if sp:
    add("Spelling", "Values that differ only in capitals, spaces or punctuation", len(sp), ["column", "spellings"], [(c, "; ".join(v)) for c, v in sp[:3]])
else:
    clean.append("Values that differ only in capitals, spaces or punctuation (all text columns)")
if whitespace:
    add("Spelling", "Values with extra spaces", sum(v for *_, v in whitespace), ["column", "value", "rows"], whitespace[:3])
else:
    clean.append("Values with leading, trailing or double spaces")
if placeholders:
    add("Spelling", "Placeholder text instead of a blank", sum(v for *_, v in placeholders), ["column", "value", "rows"], placeholders[:3])
else:
    clean.append("Placeholder text such as NA, unknown or an empty string (checked against a short list)")
for a, b in PAIRS:
    m = defaultdict(dict)
    for (x, z), k in pairs[(a, b)].items():
        m[x][z] = k
    multi = {x: v for x, v in m.items() if len(v) > 1}
    if multi:
        rows = [(x, "; ".join(f"{z} ({k:,} rows)" for z, k in sorted(v.items(), key=lambda t: -t[1]))) for x, v in sorted(multi.items(), key=lambda t: -sum(t[1].values()))[:3]]
        add("Spelling", f"One `{a}` value has more than one `{b}` value", len(multi), [f"`{a}`", f"`{b}` values"], rows, "The count is the number of `" + a + "` values, not rows. The three with the most rows are shown.")
    else:
        clean.append(f"One `{a}` value with more than one `{b}` value")

# Names of carriers in BTS Technical Directives 27, 31, 33, 34 and 36 (see data_provenance.md)
LISTED = ["Alaska", "Allegiant", "American", "Delta", "Endeavor", "Envoy", "ExpressJet", "Frontier", "Hawaiian", "Horizon", "JetBlue",
          "Mesa", "PSA", "Republic", "SkyWest", "Southwest", "Spirit", "United", "Virgin America"]
absent_names = [x for x in LISTED if not any(x.lower() in str(a).lower() for a in values["Airline"])]
if absent_names:
    code = pairs[("Airline", "Operating_Airline")]
    unlisted = [(a, c, k) for (a, c), k in sorted(code.items(), key=lambda r: -r[1]) if not any(x.lower() in str(a).lower() for x in LISTED)]
    add("Spelling", "Carriers BTS lists as required to report that match no `Airline` name", len(absent_names), ["`Airline`", "`Operating_Airline`", "rows"], unlisted[:3],
        "Not found: " + ", ".join(absent_names) + ". `Airline` was added by the uploader. Shown: the three `Airline` names with the most rows that match no carrier on those lists "
        f"({len(unlisted)} such names; code-share partners are not on the lists). Whether these names are correct is UNVERIFIED.")

# 3.3 dates
dates = values["FlightDate"]
lo, hi = min(dates), max(dates)
outside = sum(v for k, v in dates.items() if not (pd.Timestamp("2017-12-31") <= k <= pd.Timestamp("2022-09-30")))
gaps = len(pd.date_range(lo, hi)) - len(dates)
if outside:
    add("Dates", "Dates outside Kaggle's stated period (2017-12-31 to 2022-09-30)", outside, [], [])
else:
    clean.append("Dates outside Kaggle's stated period (2017-12-31 to 2022-09-30)")
(clean.append if not gaps else (lambda s: add("Dates", s, gaps, [], [])))(f"Calendar days with no flights between {lo.date()} and {hi.date()}")
add("Dates", "Days in Kaggle's stated period with no rows", len(pd.date_range("2017-12-31", "2022-09-30")) - len(dates), ["date", "rows"],
    [(x, 0) for x in ("2017-12-31", "2022-08-01", "2022-09-30")], f"The files run {lo.date()} to {hi.date()}. No rows exist to show, so three of the absent dates are listed.")
ratio = [(f"2018-{m:02d}", months[f"2018-{m:02d}"], months[f"2019-{m:02d}"], f"{100 * months[f'2018-{m:02d}'] / months[f'2019-{m:02d}']:.1f}%") for m in range(1, 13)]
low = [r for r in ratio if float(r[3][:-1]) < 75]
add("Dates", "2018 months holding under 75% of the flights in the same 2019 month (cutoff chosen for this audit)", len(low), ["month", "rows", "rows in same 2019 month", "share"], ratio, "All twelve months are shown.")

# 3.4 types
def three(cols):
    t = FILES[2018].read(columns=KEY + [c for c in cols if c not in KEY]).slice(0, 3).to_pandas(ignore_metadata=True)
    show = KEY + [c for c in cols if c not in KEY]
    return [f"`{c}`" for c in show], t[show].values.tolist()


add("Types", "Whole numbers stored as decimals", len(whole_decimals), *three(["DepTime", "ArrDelay", "ArrDel15"]), "Columns: " + ", ".join(f"`{c}`" for c in whole_decimals) + ". Count is columns. `DivAirportLandings` is a whole-number type in 2019 and 2022 only.")
add("Types", "Clock times stored as plain numbers (hhmm)", len(CLOCK), *three(["CRSArrTime", "DepTime", "ArrTime"]), "Columns: " + ", ".join(f"`{c}`" for c in CLOCK) + ". Count is columns. Subtracting two of these does not give minutes.")
codes = [c for c in COLS if "int" in str(FILES[2018].schema_arrow.field(c).type) and re.search(r"ID$|_ID_|Fips|Wac|Flight_Number", c)]
add("Types", "Identification codes stored as numbers", len(codes), *three(["OriginAirportID", "OriginStateFips", "OriginWac"]), "Columns: " + ", ".join(f"`{c}`" for c in codes) + ". Count is columns.")
add("Types", "Indicators stored as true/false where the dictionary says 1=Yes", 2, *three(["Cancelled", "Diverted"]), "Columns: `Cancelled`, `Diverted`. Count is columns.")
add("Types", "One column's type differs between years", 1, ["year", "type of `DivAirportLandings`"], [(y, str(FILES[y].schema_arrow.field("DivAirportLandings").type)) for y in YEARS])

# 3.5 dictionary
undoc = [c for c in COLS if c not in DICT]
add("Dictionary", "Columns the data dictionary does not explain", len(undoc), *three(undoc), "UNDOCUMENTED: " + ", ".join(f"`{c}`" for c in undoc) + ".")
idx = values["__index_level_0__"]
add("Dictionary", "Values of `__index_level_0__` used more than once", sum(1 for v in idx.values() if v > 1), ["value", "rows with it"], idx.most_common(3), "It restarts within the files, so it cannot identify a row.")
absent = [c for c in DICT if c not in COLS]
add("Dictionary", "Columns described in the dictionary but not in the files", len(absent), ["column", "definition"], [(c, DICT[c]) for c in absent[:3]], "All: " + ", ".join(f"`{c}`" for c in absent) + ".")
short = [c for c in COLS if c in DICT and re.sub(r"[^a-z]", "", DICT[c].lower()) == re.sub(r"[^a-z]", "", c.lower())]
if short:
    add("Dictionary", "Columns whose definition only repeats the column name", len(short), ["column", "definition"], [(c, DICT[c]) for c in short[:3]], "All: " + ", ".join(f"`{c}`" for c in short) + ".")
for name, *_ in IMPOSSIBLE + IMPLAUSIBLE:
    if not hits[name]:
        clean.append(name)
L += ["### Summary", ""] + table(["Type of problem", "Problem", "Count"], summary) + body
L += ["## Checks that found nothing", "", *[f"- {c}" for c in clean], ""]
OUT.write_text("\n".join(L))
for s in summary:
    print(s)
print("clean:", clean)
