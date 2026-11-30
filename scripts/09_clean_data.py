"""Step 09: the whole approved cleaning plan in one script, from the raw files.

Applies documentation/cleaning_plan.md steps 1-21 in order and nothing else.
After each step it prints rows before and after and compares the number affected
with the plan's prediction. Any difference stops the script and nothing is saved.

Reads data/raw/Combined_Flights_2018-2022.parquet (the 10 columns approved on
2026-11-29, plus ArrTime and CRSArrTime for the step 10 check only).
Writes data/processed/airport_days.parquet and .csv, output/tables/09_cleaning_accounting.csv
and the generated section of documentation/wrangling_log.md.

Run: python3 scripts/09_clean_data.py
"""
import csv
import sys
from pathlib import Path

import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "processed" / "airport_days.parquet"
LOG = ROOT / "documentation" / "wrangling_log.md"
ACCOUNT = ROOT / "output" / "tables" / "09_cleaning_accounting.csv"
START, END = "<!-- BEGIN script 09 -->", "<!-- END script 09 -->"
REASON = ("I chose 30% because I think the manager should be alerted when a meaningful share of an airport's departures are "
          "significantly delayed, without warning them too frequently; at this threshold, only 15.3% of airport-days are flagged, "
          "making it a reasonable balance between catching major disruptions and avoiding unnecessary reserve crew deployments.")
CAT = pa.dictionary(pa.int32(), pa.string())
NAMES = {"FlightDate": ("flight_date", pa.date32()), "Origin": ("origin", CAT), "Dest": ("dest", CAT),
         "Operating_Airline": ("airline_code", CAT), "Flight_Number_Operating_Airline": ("flight_number", pa.string()),
         "CRSDepTime": ("sched_dep_hhmm", pa.int64()), "ArrDelay": ("arr_delay_min", pa.float64()),
         "ArrDel15": ("arr_late15", pa.int8()), "Cancelled": ("cancelled", pa.bool_()), "Diverted": ("diverted", pa.bool_())}
KEY = ["flight_date", "airline_code", "flight_number", "origin", "dest", "sched_dep_hhmm"]
steps = []


def step(number, what, why, before, after, unit, checks):
    """Record one step; stop if any measured count differs from the plan."""
    print(f"Step {number}: {what}\n    rows before {before:,} | rows after {after:,} ({unit})", flush=True)
    if not checks:
        print("    nothing to count here" + (" (its in-scope counts are checked at step 18)" if number in (13, 14, 15) else ""))
    for label, got, planned in checks:
        print(f"    {label}: {got:,} | plan {planned:,}")
        if got != planned:
            sys.exit(f"STOP at step {number}: {label} is {got:,}, the plan predicted {planned:,}. Nothing was saved.")
    steps.append((number, what, why, before, after, unit, "; ".join(f"{l}: {g:,}" for l, g, _ in checks)))


def minutes(s):
    return (s % 2400 // 100) * 60 + s % 2400 % 100


# ---- read the raw files, one year at a time; steps 1-12 are tallied per year ----
T = dict.fromkeys(["rows", "renamed", "dates", "late_values", "late_blank", "delay_blank_raw", "delay_blank", "rep", "rep_extra", "loose", "both",
                   "cd_blank", "op_blank", "op_blank_ontime", "early2h", "late1d", "clock"], 0)
daily = []
for y in range(2018, 2023):
    f = pq.ParquetFile(ROOT / "data" / "raw" / f"Combined_Flights_{y}.parquet")
    raw = f.read(columns=list(NAMES) + ["ArrTime", "CRSArrTime"]).replace_schema_metadata(None)
    n0 = raw.num_rows
    T["rows"] += n0
    T["delay_blank_raw"] += raw["ArrDel15"].null_count
    arr, crs = raw["ArrTime"].to_pandas(), raw["CRSArrTime"].to_pandas()
    t = raw.select(list(NAMES)).rename_columns([v[0] for v in NAMES.values()])  # step 1
    T["renamed"] = sum(a != b[0] for a, b in NAMES.items())
    t = pa.table({n: (t[n].dictionary_encode() if ty == CAT else t[n].cast(ty)) for n, ty in NAMES.values()})  # step 2
    del raw
    T["dates"] += n0 - t["flight_date"].null_count
    T["late_values"] += n0 - t["arr_late15"].null_count
    T["late_blank"] += t["arr_late15"].null_count
    T["delay_blank"] += t["arr_delay_min"].null_count
    d = t.to_pandas(types_mapper={pa.date32(): None}.get)
    d["flight_date"] = pd.to_datetime(d.flight_date)
    if len(d) != n0:
        sys.exit(f"STOP: rows changed while reading {y}. Nothing was saved.")
    del t
    rep = d.duplicated(KEY, keep=False)
    T["rep"] += int(rep.sum())
    T["rep_extra"] += int(d.duplicated(KEY).sum())
    T["loose"] += int((d.duplicated(KEY[:-1], keep=False) & ~rep).sum())
    op, blank = ~d.cancelled & ~d.diverted, d.arr_late15.isna()
    ok = arr.notna() & d.arr_delay_min.notna()
    d["op_blank"], d["cd_blank"] = op & blank, ~op & blank
    d["late1d"] = d.arr_delay_min > 1440
    d["early2h"] = d.arr_delay_min < -120
    d["neg"] = d.arr_delay_min < 0
    d["clock"] = ok & ((minutes(arr) - minutes(crs) - d.arr_delay_min) % 1440 != 0)
    for k in ("op_blank", "cd_blank", "late1d", "early2h", "clock"):
        T[k] += int(d[k].sum())
    T["op_blank_ontime"] += int((d.op_blank & (arr == crs)).sum())
    T["both"] += int((d.cancelled & d.diverted).sum())
    g = d.groupby(["origin", "flight_date"], observed=True).agg(
        n_rows=("cancelled", "size"), flights_cancelled=("cancelled", "sum"), flights_diverted=("diverted", "sum"),
        flights_with_result=("arr_late15", "count"), late=("arr_late15", "sum"), delay=("arr_delay_min", "sum"), op_blank=("op_blank", "sum"),
        cd_blank=("cd_blank", "sum"), late1d=("late1d", "sum"), early2h=("early2h", "sum"), clock=("clock", "sum"), neg=("neg", "sum")).reset_index()
    g["origin"] = g.origin.astype(str)
    daily.append(g)
    del d, arr, crs, op, blank, ok, rep
    print(f"read {y}: {n0:,} rows", flush=True)

N = T["rows"]
step(0, "Read the raw files (10 columns)", "Append and columns approved 2026-11-29", N, N, "flights", [("rows read", N, 29_193_782)])
step(1, "Rename all 10 columns", "Clearer in tables and figures", N, N, "flights", [("columns renamed", T["renamed"], 10)])
step(2, "Set types, blanks kept", "Prevents averaging a code; dates safe to compare", N, N, "flights",
     [("flight_date values", T["dates"], 29_193_782), ("arr_late15 non-blank values", T["late_values"], 28_347_599),
      ("arr_late15 blanks (raw)", T["delay_blank_raw"], 846_183), ("arr_late15 blanks (after)", T["late_blank"], 846_183), ("arr_delay_min blanks (after)", T["delay_blank"], 846_183)])
step(3, "Repeated flight identifiers: keep", "Not in scope; nothing shows which copy is right", N, N, "flights", [("rows involved, kept", T["rep"], 14), ("repeats beyond the first, kept", T["rep_extra"], 7)])
step(4, "Same flight at two scheduled times: keep", "May be separate flights; not in scope", N, N, "flights", [("rows involved, kept", T["loose"], 8)])
step(5, "Cancelled and diverted blanks: keep row, leave missing", "Statement covers operated departures; counts need the rows", N, N, "flights", [("blanks kept", T["cd_blank"], 845_614)])
step(6, "Operated flights with blank result: keep row, leave missing", "Leaving it blank assumes nothing", N, N, "flights", [("blanks kept", T["op_blank"], 569), ("of these, arrival equals schedule", T["op_blank_ontime"], 548)])
step(7, "Both cancelled and diverted: keep", "Not in scope", N, N, "flights", [("rows kept", T["both"], 2)])
step(8, "Over 2 hours early: keep", "Not in scope", N, N, "flights", [("rows kept", T["early2h"], 77)])
step(9, "Over 1 day late: keep", "share_late is right either way", N, N, "flights", [("rows kept", T["late1d"], 882)])
step(10, "Delay disagrees with clock times: keep", "Nothing shows which column is wrong", N, N, "flights", [("rows kept", T["clock"], 107)])
step(11, "Problems in left-out columns: no action", "No planned variable uses them", N, N, "flights", [])

a = pd.concat(daily, ignore_index=True)
assert not a.duplicated(["origin", "flight_date"]).any()
A = len(a)
step(12, "Group into one row per airport per day", "The unit of analysis is the airport-day", N, A, "flights before, airport-days after",
     [("flights counted in the groups", int(a.n_rows.sum()), 29_193_782), ("airport-days", A, 580_726)])
n = a.flights_with_result.where(a.flights_with_result > 0)
a["share_late"] = a.late / n
step(13, "Create share_late; keep days with no result, outcomes missing", "Keeps the calendar complete", A, A, "airport-days",
     [])
a["mean_delay"] = a.delay / n
step(14, "Create mean_delay, early arrivals negative", "Matches the dictionary's ArrDelay", A, A, "airport-days", [])
a["bad_day"] = (a.share_late >= 0.30).astype("Int8").where(a.share_late.notna())
step(15, "Create bad_day, cutoff 0.30", f'Reason in the analyst\'s words: "{REASON}"', A, A, "airport-days", [])
a["cancel_share"] = a.flights_cancelled / a.n_rows
cal = pd.date_range(a.flight_date.min(), a.flight_date.max())
wide = {c: a.pivot(index="flight_date", columns="origin", values=c).reindex(cal) for c in ("share_late", "mean_delay", "cancel_share")}
for name, frame in {"share_late_7d_lag2": wide["share_late"].rolling(7, min_periods=7).mean().shift(2), "share_late_lag2": wide["share_late"].shift(2),
                    "mean_delay_lag2": wide["mean_delay"].shift(2), "cancel_share_lag2": wide["cancel_share"].shift(2)}.items():
    frame.index.name, frame.columns.name = "flight_date", "origin"
    a = a.merge(frame.stack().rename(name).dropna().reset_index(), on=["origin", "flight_date"], how="left", validate="one_to_one")
hist = [c for c in a.columns if c.endswith("lag2")]
step(16, "Create history measures ending 2 calendar days before; all 7 days required", "Nothing from the same day or the day before is used", A, len(a), "airport-days",
     [("rows lost", A - len(a), 0)])
days = pd.date_range("2019-01-01", "2019-12-31").union(pd.date_range("2021-06-01", "2022-07-31"))
b = a[a.flight_date.isin(days)]
step(17, "Keep 2019 and June 2021-July 2022", "Other months are incomplete or disrupted", len(a), len(b), "airport-days",
     [("flights left out", int(a.n_rows.sum() - b.n_rows.sum()), 12_902_584), ("flights kept", int(b.n_rows.sum()), 16_291_198), ("airport-days kept", len(b), 284_910)])
avg = b.groupby("origin").n_rows.sum() / len(days)
c = b[b.origin.isin(avg[avg >= 50].index)].copy()
target = c.share_late.notna()
step(18, "Keep airports with 50 or more scheduled departures a day", "Matches the problem statement", len(b), len(c), "airport-days",
     [("airports kept", int(c.origin.nunique()), 74), ("airport-days kept", len(c), 58_534), ("flights kept", int(c.n_rows.sum()), 13_779_246),
      ("flights left out", int(b.n_rows.sum() - c.n_rows.sum()), 2_511_952),
      ("step 5 in scope: cancelled or diverted blanks", int(c.cd_blank.sum()), 326_282), ("step 6 in scope: operated blanks", int(c.op_blank.sum()), 1),
      ("step 8 in scope", int(c.early2h.sum()), 0), ("step 9 in scope", int(c.late1d.sum()), 376), ("step 10 in scope", int(c["clock"].sum()), 61),
      ("step 13 in scope: days with no result", int((~target).sum()), 13), ("step 13 in scope: days with 1 to 9 results", int(c.flights_with_result.between(1, 9).sum()), 11),
      ("step 13 in scope: days with a target", int(target.sum()), 58_521), ("step 14 in scope: early arrivals kept negative", int(c.neg.sum()), 8_291_152),
      ("step 15 in scope: bad days", int(c.bad_day.sum()), 8_931), ("step 16 in scope: target but 7-day blank", int((target & c.share_late_7d_lag2.isna()).sum()), 65),
      ("step 16 in scope: target but share lag blank", int((target & c.share_late_lag2.isna()).sum()), 11),
      ("step 16 in scope: target but delay lag blank", int((target & c.mean_delay_lag2.isna()).sum()), 11),
      ("step 16 in scope: target but cancel lag blank", int((target & c.cancel_share_lag2.isna()).sum()), 0),
      ("step 16 in scope: target but any history blank", int((target & c[hist].isna().any(axis=1)).sum()), 65)])
c["year"], c["month"], c["day_of_week"] = c.flight_date.dt.year, c.flight_date.dt.month, c.flight_date.dt.dayofweek + 1
step(19, "Create year, month, day_of_week (Monday = 1)", "Needed to compare days and months", len(c), len(c), "airport-days", [("rows given calendar values", int(c.day_of_week.notna().sum()), 58_534)])
c["year_month"] = c.flight_date.dt.strftime("%Y-%m")
step(20, "Add year_month", "Keeps a month from mixing years", len(c), len(c), "airport-days", [("rows given year_month", int(c.year_month.notna().sum()), 58_534)])
c = c.rename(columns={"n_rows": "flights_scheduled"})
step(21, "flights_scheduled counts every scheduled flight", "Closest to the schedule known the day before", len(c), len(c), "airport-days",
     [("rows given flights_scheduled", int(c.flights_scheduled.notna().sum()), 58_534),
      ("cancelled or diverted flights included", int(c.flights_cancelled.sum() + c.flights_diverted.sum()), 326_282)])

# ---- the accounting ---------------------------------------------------------
fl = [("Flights in the raw files", N), ("Removed at steps 1-11", 0), ("Removed at step 12 (grouped, none lost)", N - int(a.n_rows.sum())),
      ("Removed at step 17", int(a.n_rows.sum() - b.n_rows.sum())), ("Removed at step 18", int(b.n_rows.sum()) - int(c.flights_scheduled.sum())),
      ("Removed at steps 13-16 and 19-21", 0)]
end_flights = N - sum(v for _, v in fl[1:])
ad = [("Airport-day rows after grouping", A), ("Removed at step 17", len(a) - len(b)), ("Removed at step 18", len(b) - len(c)), ("Removed at steps 13-16 and 19-21", 0)]
end_days = A - sum(v for _, v in ad[1:])
if end_flights != int(c.flights_scheduled.sum()) or end_days != len(c):
    sys.exit("STOP: the accounting does not add up. Nothing was saved.")
cols = ["origin", "flight_date", "flights_scheduled", "flights_cancelled", "flights_diverted", "flights_with_result", "share_late", "mean_delay",
        "cancel_share", "bad_day", "share_late_7d_lag2", "share_late_lag2", "mean_delay_lag2", "cancel_share_lag2", "year", "month", "day_of_week", "year_month"]
c = c[cols].sort_values(["origin", "flight_date"]).reset_index(drop=True)
if OUT.exists():
    old = pd.read_parquet(OUT)
    try:
        pd.testing.assert_frame_equal(old, c, check_dtype=False, check_exact=True)
        print("Identical to the existing airport_days.parquet, value for value.")
    except AssertionError as e:
        sys.exit(f"STOP: the result differs from the existing airport_days.parquet. Nothing was saved.\n{e}")
c.to_parquet(OUT, index=False)
c.to_csv(OUT.with_suffix(".csv"), index=False)
if len(pd.read_parquet(OUT)) != end_days:
    sys.exit("STOP: the saved file has the wrong number of rows.")
with ACCOUNT.open("w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["step", "what", "rows_before", "rows_after", "unit", "counts_checked_against_plan"])
    w.writerows([(s[0], s[1], s[3], s[4], s[5], s[6]) for s in steps])
    w.writerow([])
    w.writerow(["accounting", "", "count"])
    w.writerows([("flights", *x) for x in fl] + [("flights", "Flights in the processed file", end_flights)])
    w.writerows([("airport-days", *x) for x in ad] + [("airport-days", "Rows in the processed file", end_days)])
for title, rows, end in (("FLIGHTS", fl, end_flights), ("AIRPORT-DAYS", ad, end_days)):
    print(title)
    for label, v in rows:
        print(f"    {label}: {v:,}")
    print(f"    = in the processed file: {end:,}")
block = [START, "", "## Single cleaning script: one row per plan step", "",
         "scripts/09_clean_data.py applies the approved plan from the raw files in one run and gives the same table as rows 1-9 above (scripts 03, 06, 07 and 08). "
         "These rows describe the same cleaning, not a second one. Counts checked against the plan are in output/tables/09_cleaning_accounting.csv.", "",
         "| Step | What changed | Why | Rows before | Rows after | Script |", "|---|---|---|---|---|---|"]
block += [f"| Plan {s[0]} | {s[1]} | {s[2]} | {s[3]:,} | {s[4]:,} ({s[5]}) | scripts/09_clean_data.py |" for s in steps if s[0] > 0] + ["", END]
text = LOG.read_text()
block = "\n".join(block)
text = text.split(START)[0] + block + text.split(END)[1] if START in text else text.rstrip() + "\n\n" + block + "\n"
LOG.write_text(text)
