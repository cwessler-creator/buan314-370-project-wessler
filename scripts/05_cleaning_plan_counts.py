"""Step 05: count the rows or values each cleaning option would affect. REPORT ONLY.

Carries out no cleaning step. Writes output/tables/05_cleaning_plan_counts.csv.

Run: python3 scripts/05_cleaning_plan_counts.py
"""
import csv
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
TABLE = ROOT / "data" / "processed" / "flights_all_years.parquet"
KEY = ["FlightDate", "Operating_Airline", "Flight_Number_Operating_Airline", "Origin", "Dest", "CRSDepTime"]
rows = []


def put(topic, item, value):
    rows.append((topic, item, value))
    print(f"{topic} | {item} | {value}")


def in_period(s):
    return s.between("2019-01-01", "2019-12-31") | s.between("2021-06-01", "2022-07-31")


def year_table(y, cols):
    lo, hi = pd.Timestamp(f"{y}-01-01"), pd.Timestamp(f"{y}-12-31")
    return pq.read_table(TABLE, columns=cols, filters=[("FlightDate", ">=", lo), ("FlightDate", "<=", hi)]).to_pandas()


# Pass 1: daily totals per airport, and the large airports
daily = []
for y in range(2018, 2023):
    d = year_table(y, ["FlightDate", "Origin", "ArrDelay", "ArrDel15", "Cancelled", "Diverted"])
    d["pos"] = d.ArrDelay.clip(lower=0)
    daily.append(d.groupby(["Origin", "FlightDate"], observed=True).agg(
        sched=("Cancelled", "size"), cancelled=("Cancelled", "sum"), diverted=("Diverted", "sum"),
        late=("ArrDel15", "sum"), n=("ArrDel15", "count"), delay=("ArrDelay", "sum"), pos=("pos", "sum")).reset_index())
    del d
a = pd.concat(daily, ignore_index=True)
period = pd.date_range("2018-01-01", "2022-07-31")
period = period[np.asarray(in_period(pd.Series(period)))]
put("period", "calendar days", len(period))
put("period", "all rows", int(a.sched.sum()))
put("period", "rows in 2018", int(a.sched[a.FlightDate.dt.year == 2018].sum()))
put("period", "rows January 2020 - May 2021", int(a.sched[a.FlightDate.between("2020-01-01", "2021-05-31")].sum()))
p = a[in_period(a.FlightDate)]
put("period", "rows in modeling period", int(p.sched.sum()))
avg = p.groupby("Origin").sched.sum() / len(period)
put("large", "airports in modeling period", int(len(avg)))
for cut in (25, 50, 100):
    keep = avg[avg >= cut].index
    q = p[p.Origin.isin(keep)]
    put("large", f"cutoff {cut}: airports", len(keep))
    put("large", f"cutoff {cut}: airport-days", len(q))
    put("large", f"cutoff {cut}: flights kept", int(q.sched.sum()))
    put("large", f"cutoff {cut}: flights left out", int(p.sched.sum() - q.sched.sum()))
h = p[(p.FlightDate.dt.year == 2019)].groupby("Origin").sched.sum() / 365
put("large", "airports averaging 50+ in 2019 alone", int((h >= 50).sum()))
big = avg[avg >= 50].index
q = p[p.Origin.isin(big)].copy()
q["share"] = q.late / q.n.where(q.n > 0)
put("airport-days", "expected (airports x days)", len(big) * len(period))
put("airport-days", "rows", len(q))
put("airport-days", "no flight with an arrival result", int((q.n == 0).sum()))
for k in (5, 10, 20):
    put("airport-days", f"1 to {k - 1} flights with an arrival result", int(((q.n > 0) & (q.n < k)).sum()))
for k in (0.25, 0.30, 0.35):
    v = int((q.share >= k).sum())
    put("bad_day", f"share_late >= {k:.2f}", f"{v} ({100 * v / int(q.share.notna().sum()):.1f}% of {int(q.share.notna().sum())})")
put("bad_day", "airport-days with share_late exactly 0.30", int((q.late * 10 == q.n * 3).sum() - ((q.n == 0)).sum()))
put("in scope", "flights", int(q.sched.sum()))
put("in scope", "cancelled", int(q.cancelled.sum()))
put("in scope", "diverted", int(q.diverted.sum()))
put("in scope", "flights with arrival result", int(q.n.sum()))
put("mean_delay", "average ArrDelay over flights, early negative", round(q.delay.sum() / q.n.sum(), 2))
put("mean_delay", "average ArrDelay over flights, early set to 0", round(q.pos.sum() / q.n.sum(), 2))
put("calendar", "airport-days by month (non-missing target)", "; ".join(f"{m}: {k}" for m, k in q[q.n > 0].groupby(q.FlightDate.dt.month).size().items()))

# History measures on the full timeline
cal = pd.date_range("2018-01-01", "2022-07-31")
w = a[a.Origin.isin(big)].copy()
w["share"] = w.late / w.n.where(w.n > 0)
w["mdelay"] = w.delay / w.n.where(w.n > 0)
w["canc"] = w.cancelled / w.sched
mask = np.asarray(in_period(pd.Series(cal)))
P = {c: w.pivot(index="FlightDate", columns="Origin", values=c).reindex(cal) for c in ("share", "mdelay", "canc")}
y0 = P["share"][mask].notna().to_numpy()
F = {"share late 2 days before": P["share"].shift(2), "average delay 2 days before": P["mdelay"].shift(2),
     "cancellation share 2 days before": P["canc"].shift(2)}
for mp in (7, 5, 1):
    F[f"7-day average, at least {mp} of 7 days present"] = P["share"].rolling(7, min_periods=mp).mean().shift(2)
for name, f in F.items():
    put("history", f"target present but missing: {name}", int((y0 & f[mask].isna().to_numpy()).sum()))
need = F["7-day average, at least 7 of 7 days present"][mask].isna().to_numpy() | F["share late 2 days before"][mask].isna().to_numpy() | F["average delay 2 days before"][mask].isna().to_numpy() | F["cancellation share 2 days before"][mask].isna().to_numpy()
put("history", "target present, any history measure missing (7 of 7 rule)", int((y0 & need).sum()))
bad = w[(w.n == 0)]
put("history", "airport-days with no arrival result, 2018-12-24 to 2022-07-31 timeline used by history", int((bad.FlightDate >= "2018-12-24").sum()))
early = P["share"].loc["2018-12-24":"2018-12-31"]
put("history", "large-airport days missing share late in 2018-12-24 to 2018-12-31", int(early.isna().to_numpy().sum()))

# Pass 2: row-level problems, all years and in scope (modeling period and large origin airports)
tally = {}


def add(name, d, m):
    t = tally.setdefault(name, [0, 0])
    t[0] += int(m.sum())
    t[1] += int((m & d["scope"]).sum())


notes = []
for y in range(2018, 2023):
    d = year_table(y, KEY + ["ArrDelay", "ArrDel15", "Cancelled", "Diverted"])
    d["scope"] = in_period(d.FlightDate) & d.Origin.isin(big)
    op = ~d.Cancelled & ~d.Diverted
    rep = d.duplicated(KEY, keep=False)
    k2 = KEY[:-1]
    loose = d.duplicated(k2, keep=False) & ~rep
    add("repeated identifiers: rows involved", d, rep)
    add("repeated identifiers: rows beyond first", d, d.duplicated(KEY))
    add("repeated identifiers: cancelled rows in a pair", d, rep & d.Cancelled)
    g = d[rep].groupby(KEY).Cancelled.agg(["sum", "size"])
    put("repeats", f"{y}: pairs by number of cancelled rows", g["sum"].value_counts().to_dict())
    if rep.any():
        notes += d.loc[rep, KEY + ["Cancelled", "Diverted", "ArrDelay"]].sort_values(KEY).apply(lambda r: " ".join(map(str, r)), axis=1).tolist()
    add("same flight at two scheduled times: rows involved", d, loose)
    add("same flight at two scheduled times: rows beyond first", d, d.duplicated(k2) & ~d.duplicated(KEY) & loose)
    if loose.any():
        notes += ["LOOSE " + s for s in d.loc[loose, KEY + ["Cancelled", "Diverted", "ArrDelay"]].sort_values(KEY).apply(lambda r: " ".join(map(str, r)), axis=1)]
    add("cancelled or diverted, blank arrival result", d, ~op & d.ArrDel15.isna())
    add("cancelled", d, d.Cancelled)
    add("diverted", d, d.Diverted)
    add("cancelled and diverted", d, d.Cancelled & d.Diverted)
    add("operated, blank ArrDel15", d, op & d.ArrDel15.isna())
    add("ArrDelay below -120", d, d.ArrDelay < -120)
    add("ArrDelay above 1440", d, d.ArrDelay > 1440)
    add("ArrDelay below 0", d, d.ArrDelay < 0)
    add("rows", d, pd.Series(True, index=d.index))
    extra = pq.read_table(ROOT / "data" / "raw" / f"Combined_Flights_{y}.parquet", columns=["ArrTime", "CRSArrTime"]).to_pandas(ignore_metadata=True)
    if len(extra) != len(d):
        raise SystemExit("STOP: raw and combined rows do not line up")
    mins = lambda s: (s % 2400 // 100) * 60 + s % 2400 % 100
    ok = extra.ArrTime.notna() & d.ArrDelay.notna()
    add("ArrDelay disagrees with clock times", d, ok & ((mins(extra.ArrTime) - mins(extra.CRSArrTime) - d.ArrDelay) % 1440 != 0))
    blank = op & d.ArrDel15.isna()
    add("operated, blank ArrDel15, arrival time equals schedule", d, blank & (extra.ArrTime == extra.CRSArrTime))
    if y > 2018:
        notes += [f"BLANK {y} " + s for s in d.loc[blank, KEY + ["scope"]].apply(lambda r: " ".join(map(str, r)), axis=1)]
    del d, extra
for k, (al, sc) in tally.items():
    put("flights: all rows / in scope", k, f"{al} / {sc}")
for n in notes:
    print(n)
with (ROOT / "output" / "tables" / "05_cleaning_plan_counts.csv").open("w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["topic", "item", "value"])
    w.writerows(rows)
