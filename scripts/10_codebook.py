"""Step 10: build documentation/codebook.md from the processed files.

Ranges and missing shares are computed here. Definitions come from the
publisher's dictionary (data/raw/readme.html). Where it is silent the definition
is UNDOCUMENTED and the label is the analyst's. Changes no data.

To keep labels you have written, put them in LABELS below; the script
rewrites the whole codebook each time it runs.

Run: python3 scripts/10_codebook.py
"""
import html
import re
import sys
from pathlib import Path

import pandas as pd
import pyarrow.compute as pc
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data" / "processed"
LABELS = {  # labels approved by the analyst on 2026-11-30 (suggested by the assistant)
    "flight_date": "Flight date",
    "flights_scheduled": "Scheduled departures",
    "flights_cancelled": "Cancelled departures",
    "flights_diverted": "Diverted departures",
    "flights_with_result": "Departures with an arrival result",
    "share_late": "Share of operated departures arriving 15+ minutes late",
    "mean_delay": "Average arrival delay (minutes, early arrivals negative)",
    "cancel_share": "Share of scheduled departures cancelled",
    "bad_day": "Bad day (30% or more of operated departures late)",
    "share_late_7d_lag2": "7-day average share late, ending 2 days before",
    "share_late_lag2": "Share late, 2 days before",
    "mean_delay_lag2": "Average arrival delay, 2 days before (minutes)",
    "cancel_share_lag2": "Share of departures cancelled, 2 days before",
    "year_month": "Year and month",
}

page = (ROOT / "data" / "raw" / "readme.html").read_text(encoding="utf-8", errors="replace")
DICT = {a.strip(): re.sub(r"\s+", " ", html.unescape(b)).strip()
        for a, b in re.findall(r"<TR><TD>([A-Za-z0-9_ ]+?)\s*</TD><TD>(.*?)</TD></TR>", page, re.S)}

# name: (dictionary column or None, raw columns, type, units, transformation, notes, stated limit, test)
between = lambda lo, hi: (lambda s: ~s.between(lo, hi))
D0, D1 = pd.Timestamp("2019-01-01"), pd.Timestamp("2022-07-31")
in_period = lambda s: ~(s.between("2019-01-01", "2019-12-31") | s.between("2021-06-01", "2022-07-31"))
FINAL = {
    "origin": ("Origin", "Origin", "text", "none", "None", "Identifies the row together with flight_date", "none stated", None),
    "flight_date": ("FlightDate", "FlightDate", "date", "day", "Stored as a date", "Identifies the row together with origin", "2019-01-01 to 2019-12-31 and 2021-06-01 to 2022-07-31 (cleaning plan step 17)", in_period),
    "flights_scheduled": (None, "Origin, FlightDate", "whole number", "flights", "Count of flight rows for the airport and day, cancelled and diverted included", "Predictor. Counted from reports filed after the day; a stand-in for the schedule known the day before", "1 or more (a count of rows)", lambda s: s < 1),
    "flights_cancelled": (None, "Cancelled", "whole number", "flights", "Count of rows where Cancelled is true", "Same-day outcome; never a predictor", "0 or more (a count)", lambda s: s < 0),
    "flights_diverted": (None, "Diverted", "whole number", "flights", "Count of rows where Diverted is true", "Same-day outcome; never a predictor", "0 or more (a count)", lambda s: s < 0),
    "flights_with_result": (None, "ArrDel15", "whole number", "flights", "Count of rows with a non-blank ArrDel15", "Denominator of share_late and mean_delay. Same-day outcome; never a predictor", "0 or more (a count)", lambda s: s < 0),
    "share_late": (None, "ArrDel15", "decimal", "proportion (times 100 for %)", "Mean of the non-blank ArrDel15 values for the airport and day", "Regression target. Cancelled and diverted flights have no arrival result", "0 to 1 (a proportion)", between(0, 1)),
    "mean_delay": (None, "ArrDelay", "decimal", "minutes", "Mean of the non-blank ArrDelay values for the airport and day; early arrivals negative", "Outcome; never a predictor on the same day", "none stated", None),
    "cancel_share": (None, "Cancelled", "decimal", "proportion (times 100 for %)", "flights_cancelled divided by flights_scheduled", "Same-day outcome; never a predictor", "0 to 1 (a proportion)", between(0, 1)),
    "bad_day": (None, "ArrDel15", "whole number (0/1)", "none", "1 if share_late is 0.30 or more, else 0; missing where share_late is missing", "Coded 1 = bad day (share_late 0.30 or more), 0 = not a bad day (share_late under 0.30), missing = no flight with an arrival result. The only two-category variable in this table. Classification target. The reason for 0.30 is in documentation/wrangling_log.md", "0 or 1 (by construction)", lambda s: ~s.isin([0, 1])),
    "share_late_7d_lag2": (None, "ArrDel15", "decimal", "proportion (times 100 for %)", "Mean of the 7 daily share_late values from 8 to 2 calendar days before; missing unless all 7 are present", "Predictor. Nothing from the same day or the day before is used", "0 to 1 (a mean of proportions)", between(0, 1)),
    "share_late_lag2": (None, "ArrDel15", "decimal", "proportion (times 100 for %)", "share_late 2 calendar days before", "Predictor", "0 to 1 (a proportion)", between(0, 1)),
    "mean_delay_lag2": (None, "ArrDelay", "decimal", "minutes", "mean_delay 2 calendar days before", "Predictor", "none stated", None),
    "cancel_share_lag2": (None, "Cancelled", "decimal", "proportion (times 100 for %)", "cancel_share 2 calendar days before", "Predictor", "0 to 1 (a proportion)", between(0, 1)),
    "year": ("Year", "FlightDate", "whole number", "year", "Taken from flight_date", "Same value as the source's Year (audit: 0 disagreements)", "2019, 2021 or 2022 (cleaning plan step 17)", lambda s: ~s.isin([2019, 2021, 2022])),
    "month": ("Month", "FlightDate", "whole number", "none", "Taken from flight_date", "June and July occur in three years, the other months in two", "1 to 12 (calendar)", between(1, 12)),
    "day_of_week": ("DayOfWeek", "FlightDate", "whole number", "none", "Taken from flight_date, Monday = 1 to Sunday = 7", "readme.html gives no coding; the coding is in BTS Technical Directive 27 (documentation/data_provenance.md, B5)", "1 to 7 (calendar)", between(1, 7)),
    "year_month": (None, "FlightDate", "text", "none", "Year and month of flight_date as YYYY-MM", "Keeps a month from mixing different years", "2019-01 to 2019-12 and 2021-06 to 2022-07", lambda s: ~(s.between("2019-01", "2019-12") | s.between("2021-06", "2022-07"))),
}
R = "Renamed and typed; values unchanged"
FLIGHT = {
    "flight_date": ("FlightDate", "FlightDate", "date", "day", R, "", "2018-01-01 or later (BTS table begins January 2018)", lambda s: pd.to_datetime(s) < "2018-01-01"),
    "origin": ("Origin", "Origin", "category", "none", R, "", "none stated", None),
    "dest": ("Dest", "Dest", "category", "none", R, "", "none stated", None),
    "airline_code": ("Operating_Airline", "Operating_Airline", "category", "none", R, "", "none stated", None),
    "flight_number": ("Flight_Number_Operating_Airline", "Flight_Number_Operating_Airline", "text", "none", R, "Range shown is of the number", "none stated", None),
    "sched_dep_hhmm": ("CRSDepTime", "CRSDepTime", "whole number", "local time, hhmm", R, "Not minutes; do not subtract", "a valid hhmm time, 0000 to 2400 (readme.html says hhmm)", lambda s: ~s.between(0, 2400) | (s % 100 >= 60)),
    "arr_delay_min": ("ArrDelay", "ArrDelay", "decimal", "minutes", R, "Known only after the flight", "none stated", None),
    "arr_late15": ("ArrDel15", "ArrDel15", "whole number (0/1)", "none", R, "Coded 1 = arrived 15 or more minutes late, 0 = otherwise, missing = no arrival result. Known only after the flight", "0 or 1 (readme.html says 1=Yes)", lambda s: ~s.isin([0, 1])),
    "cancelled": ("Cancelled", "Cancelled", "true/false", "none", R, "readme.html says 1=Yes; stored as true/false. Coded true = 1 = cancelled, false = 0 = not cancelled", "true or false", lambda s: ~s.isin([True, False])),
    "diverted": ("Diverted", "Diverted", "true/false", "none", R, "readme.html says 1=Yes; stored as true/false. Coded true = 1 = diverted, false = 0 = not diverted", "true or false", lambda s: ~s.isin([True, False])),
}
HEAD = ["Name", "Label", "Type", "Units", "Allowed values or range (observed)", "Missing (count)", "Missing (%)", "From (raw columns)", "Transformation",
        "Publisher's definition and where", "Stated limit (where it comes from)", "Notes"]


def full(v):
    """The number in full, with no rounding."""
    v = float(v)
    return str(int(v)) if v.is_integer() else repr(v)


def observed(s):
    x = s.dropna()
    if name_is_number(x):
        return f"{full(x.astype(float).min())} to {full(x.astype(float).max())}"
    v = x.unique()
    if str(x.dtype) in ("bool", "boolean"):
        return ", ".join(str(i) for i in sorted(v))
    if len(v) <= 100:
        return f"{len(v)} values: " + ", ".join(sorted(map(str, v)))
    return f"{len(v)} values, {min(map(str, v))} to {max(map(str, v))}"


def name_is_number(x):
    return pd.api.types.is_numeric_dtype(x) and str(x.dtype) not in ("bool", "boolean")


def build(meta, get, total):
    rows, outside = [], []
    for name, (d, raw, typ, unit, trans, notes, stated, test) in meta.items():
        s = get(name)
        x = s.dropna()
        miss = total - len(x)
        if name == "flight_date":
            obs = f"{pd.to_datetime(x.min()).date()} to {pd.to_datetime(x.max()).date()}"
        elif name == "flight_number":
            n = x.astype(int)
            obs = f"{n.min()} to {n.max()} ({n.nunique():,} values)"
        else:
            obs = observed(s)
        if test is not None:
            n_out = int(pd.Series(test(x)).sum())
            if n_out:
                outside.append((name, stated, obs, n_out))
        if d is not None:
            if d not in DICT:
                sys.exit(f"STOP: {d} is not in readme.html")
            label, definition = LABELS.get(name, DICT[d].split(". ")[0]), f'"{DICT[d]}" (data/raw/readme.html, {d})'
        else:
            label = LABELS.get(name, "(left for the analyst)")
            src = "; ".join(f'{c}: "{DICT[c]}"' for c in raw.split(", "))
            definition = f"UNDOCUMENTED: readme.html has no entry for this variable. It defines the raw columns used: {src}"
        rows.append([name, label, typ, unit, obs, f"{miss:,}", f"{100 * miss / total:.2f}", raw, trans, definition, stated, notes])
    return rows, outside


def md(rows):
    f = lambda v: str(v).replace("|", "\\|")
    return ["| " + " | ".join(HEAD) + " |", "|" + "---|" * len(HEAD), *["| " + " | ".join(map(f, r)) + " |" for r in rows], ""]


c = pd.read_parquet(P / "airport_days.parquet")
rows1, out1 = build(FINAL, lambda n: c[n], len(c))
f = pq.ParquetFile(P / "flights_clean.parquet")
total2 = f.metadata.num_rows
rows2, out2 = build(FLIGHT, lambda n: f.read(columns=[n])[n].to_pandas(), total2)
# relations between columns (a value can be in range and still not fit its neighbours)
rel = [("flights_cancelled + flights_diverted + flights_with_result is more than flights_scheduled", int((c.flights_cancelled + c.flights_diverted + c.flights_with_result > c.flights_scheduled).sum())),
       ("share_late is missing but flights_with_result is above 0, or the reverse", int((c.share_late.isna() != (c.flights_with_result == 0)).sum())),
       ("bad_day disagrees with share_late >= 0.30", int(((c.share_late >= .30).astype("Int8").where(c.share_late.notna()) != c.bad_day).sum())),
       ("origin and flight_date repeat", int(c.duplicated(["origin", "flight_date"]).sum()))]
match = [n for n in c.columns if n not in FINAL] + [n for n in FINAL if n not in c.columns]
match2 = [n for n in f.schema_arrow.names if n not in FLIGHT] + [n for n in FLIGHT if n not in f.schema_arrow.names]
if match or match2 or len(rows1) != len(c.columns) or len(rows2) != len(f.schema_arrow.names):
    sys.exit(f"STOP: codebook and file do not match: {match} {match2}")
L = ["# Codebook", "", "Written by scripts/10_codebook.py. Ranges and missing shares are computed from the processed files. Publisher's definitions are from the dictionary in data/raw/readme.html. Labels of UNDOCUMENTED variables and of flight_date were approved by the analyst on 2026-11-30. "
     "\"Stated limit\" is the limit the variable should keep to and where it comes from; \"none stated\" means no limit was found.", "",
     "## Analysis table: data/processed/airport_days.parquet (and .csv)", "",
     f"One row = one large airport on one day. {len(c):,} rows, {len(c.columns)} columns; {len(rows1)} rows in this codebook table.", "", *md(rows1),
     "## Flight table: data/processed/flights_clean.parquet (not on GitHub: over 50 MB)", "",
     f"One row = one flight. {total2:,} rows, {len(f.schema_arrow.names)} columns; {len(rows2)} rows in this codebook table. "
     "data/processed/flights_all_years.parquet holds the same rows under the source names shown in the \"From\" column, and airport_days_all.parquet is the analysis table before the scope filters.", "", *md(rows2),
     "## Values outside their stated limit", ""]
bad = [*[("airport_days", *o) for o in out1], *[("flights_clean", *o) for o in out2]]
L += [f"- {t}: {n} ({k}); observed {o}; {m:,} rows" for t, n, k, o, m in bad] or ["None: no variable has an observed value outside its stated limit."]
L += ["", "Relations between columns, number of rows that break each:", "", *[f"- {k}: {v:,}" for k, v in rel], ""]
(ROOT / "documentation" / "codebook.md").write_text("\n".join(L))
print(f"airport_days: {len(c.columns)} columns, {len(rows1)} codebook rows | flights_clean: {len(f.schema_arrow.names)} columns, {len(rows2)} codebook rows")
print("outside stated limit:", bad or "none")
print("relations broken:", rel)
