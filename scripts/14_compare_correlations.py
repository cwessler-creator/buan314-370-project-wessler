"""Step 14: compare correlations before and after cleaning. Reads only; changes no data.

The Prompt 2.3 matrix (29 flight-level variables) and the airport-day matrix made after
the rescope came from a chat; the analyst supplied both and they are kept unchanged in
documentation/prompt_2_3_matrix_flights.md and prompt_2_3_matrix_airport_days.md.
From the five raw files this script rebuilds the pairs whose two variables have a
counterpart in the analysis table, checks them against the supplied flight matrix, and
follows each one through the steps that change rows: 12 (group to airport-day),
17 (period), 18 (large airports). It also compares the supplied airport-day matrix with
the analysis table. Supplied values are rounded to two decimals.

Run: python3 scripts/14_compare_correlations.py
"""
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output" / "tables"
V = ["ArrDelay", "ArrDel15", "Cancelled", "Year", "Month", "DayOfWeek"]
X = ["ArrDelayMinutes", "ArrivalDelayGroups", "DepDelay"]  # only for the recorded values
PAIRS = list(combinations(V, 2)) + [("ArrDelay", x) for x in X] + [("ArrDel15", "ArrivalDelayGroups")]
S = {p: np.zeros(6, dtype=np.longdouble) for p in PAIRS}  # n, x, y, xx, yy, xy over rows where both are present
rows = 0
for y in range(2018, 2023):
    f = pq.ParquetFile(ROOT / "data" / "raw" / f"Combined_Flights_{y}.parquet")
    for b in f.iter_batches(batch_size=1_000_000, columns=V + X):
        d = {k: b.column(b.schema.get_field_index(k)).to_pandas().astype("float64").to_numpy() for k in V + X}
        rows += b.num_rows
        for p in PAIRS:
            u, w = d[p[0]], d[p[1]]
            ok = ~(np.isnan(u) | np.isnan(w))
            u, w = u[ok], w[ok]
            S[p] += np.array([len(u), u.sum(), w.sum(), (u * u).sum(), (w * w).sum(), (u * w).sum()], dtype=np.longdouble)
assert rows == 29_193_782, rows


def r_raw(p):
    n, x, y, xx, yy, xy = S[p]
    vx, vy = n * xx - x * x, n * yy - y * y
    return (float((n * xy - x * y) / np.sqrt(vx * vy)) if n > 1 and vx > 0 and vy > 0 else np.nan), int(n)


# The log gives 0.76 for ArrivalDelayGroups without saying which target, so both are shown.
REC = [("ArrDelay", X[0], 0.98), ("ArrDelay", X[1], 0.76), ("ArrDel15", X[1], 0.76), ("ArrDelay", X[2], 0.96)]
rec = pd.DataFrame([(u, x, old, *r_raw((u, x))) for u, x, old in REC], columns=["Variable", "With", "Recorded in the project (2 decimals)", "Rebuilt from raw", "Flights used"])
rec["Source of the recorded value"] = ["prompt_log.md, Prompt 2.3", "prompt_log.md, Prompt 2.3 (target not stated)", "prompt_log.md, Prompt 2.3 (target not stated)", "proposal.md, Prompt 2.4"]
rec.to_csv(OUT / "compare_01_recorded_values.csv", index=False, float_format="%.4f")

NOW = {"ArrDelay": "mean_delay", "ArrDel15": "share_late", "Cancelled": "cancel_share", "Year": "year", "Month": "month", "DayOfWeek": "day_of_week"}
a = pd.read_parquet(ROOT / "data" / "processed" / "airport_days_all.parquet", columns=["origin", "flight_date", "share_late", "mean_delay", "cancel_share"])
a["flight_date"] = pd.to_datetime(a.flight_date)
a["year"], a["month"], a["day_of_week"] = a.flight_date.dt.year, a.flight_date.dt.month, a.flight_date.dt.dayofweek + 1
c = pd.read_parquet(ROOT / "data" / "processed" / "airport_days.parquet")
t = a[a.flight_date.between("2019-01-01", "2019-12-31") | a.flight_date.between("2021-06-01", "2022-07-31")]
assert (len(a), len(t), len(c)) == (580_726, 284_910, 58_534)
big = t[t.origin.isin(c.origin.unique())]
assert len(big) == len(c)


def r_now(d, p):
    q = d[[NOW[p[0]], NOW[p[1]]]].astype(float).dropna()
    return q.iloc[:, 0].corr(q.iloc[:, 1]), len(q)


out = []
for p in combinations(V, 2):
    r0, n0 = r_raw(p)
    if np.isnan(r0):
        continue  # no flight that has an arrival result is cancelled, so there is no raw correlation to compare
    (r1, n1), (r2, n2), (r3, n3) = r_now(a, p), r_now(t, p), r_now(c, p)
    steps = {"12 (one row per airport per day)": r1 - r0, "17 (2019 and June 2021-July 2022)": r2 - r1, "18 (large airports)": r3 - r2}
    out.append((f"{p[0]} / {NOW[p[0]]}", f"{p[1]} / {NOW[p[1]]}", r0, n0, r1, n1, r2, n2, r3, n3, r3 - r0, *steps.values(), "YES" if abs(r3 - r0) > .05 else "no", max(steps, key=lambda k: abs(steps[k])) if abs(r3 - r0) > .05 else ""))
df = pd.DataFrame(out, columns=["Variable (raw / analysis table)", "With (raw / analysis table)", "Raw flights: r", "Flights", "After step 12: r", "Airport-days, step 12", "After step 17: r", "Airport-days, step 17",
                                "Analysis table: r", "Airport-days", "Change, raw to analysis table", "Change at step 12", "Change at step 17", "Change at step 18", "Changed by more than 0.05", "Step with the largest change"])
df.to_csv(OUT / "compare_02_raw_to_clean.csv", index=False, float_format="%.4f")

old = [("share_late", "share_late_7d_lag2", .39), ("share_late", "share_late_lag2", .31), ("share_late", "mean_delay_lag2", .25), ("bad_day", "share_late_7d_lag2", .30), ("bad_day", "share_late_lag2", .24), ("bad_day", "mean_delay_lag2", .19)]
rw = []
for u, w, o in old:
    q = c[[u, w]].astype(float).dropna()
    r = q[u].corr(q[w])
    rw.append((u, w, o, r, r - o, len(q)))
fin = pd.DataFrame(rw, columns=["Variable", "With", "Recorded in proposal.md before cleaning (2 decimals)", "Analysis table: r", "Change", "Airport-days counted"])
fin.to_csv(OUT / "compare_03_proposal_values.csv", index=False, float_format="%.4f")


def supplied(name):
    """The first matrix in a supplied file, as {(variable, variable): value}; blanks left out."""
    L = [l for l in (ROOT / "documentation" / name).read_text().split("\n") if l.startswith("| `") or l.startswith("| | `")]
    cells = [[x.strip().strip("`") for x in l.strip().strip("|").split("|")] for l in L]
    head = cells[0][1:]
    m = {}
    for row in cells[1:]:
        if len(row) == len(head) + 1 and row[0] in head:
            m.update({(row[0], h): float(v) for h, v in zip(head, row[1:]) if v != "–"})
    return head, m


hf, mf = supplied("prompt_2_3_matrix_flights.md")
assert len(hf) == 29 and all(mf.get((b, k)) == v for (k, b), v in mf.items()), "supplied flight matrix not read correctly"
ck = [(p[0], p[1], mf[p], r_raw(p)[0], r_raw(p)[1], r_now(c, p)[0], r_now(c, p)[1]) for p in combinations(V, 2) if p in mf]
fl = pd.DataFrame(ck, columns=["Variable", "With", "Supplied Prompt 2.3 matrix (2 decimals)", "Rebuilt from raw", "Flights", "Analysis table: r", "Airport-days"])
fl["Supplied equals rebuilt to 2 decimals"] = ["yes" if round(x, 2) == round(y, 2) else "NO" for x, y in zip(fl.iloc[:, 2], fl["Rebuilt from raw"])]
fl["Change, supplied to analysis table"] = fl["Analysis table: r"] - fl.iloc[:, 2]
fl["Changed by more than 0.05"] = ["YES" if abs(x) > .05 else "no" for x in fl["Change, supplied to analysis table"]]
fl.to_csv(OUT / "compare_04_supplied_flights.csv", index=False, float_format="%.4f")

ha, ma = supplied("prompt_2_3_matrix_airport_days.md")
assert len(ha) == 11 and all(ma.get((b, k)) == v for (k, b), v in ma.items()), "supplied airport-day matrix not read correctly"
AN = {"share_late": "share_late", "bad_day": "bad_day", "mean_delay": "mean_delay", "late_2d_before": "share_late_lag2", "late_7d_avg_2d_before": "share_late_7d_lag2", "delay_2d_before": "mean_delay_lag2",
      "cancel_2d_before": "cancel_share_lag2", "scheduled": "flights_scheduled", "day_of_week": "day_of_week", "month": "month"}  # avg_distance is not in the analysis table
tgt = c[c.share_late.notna()]  # the supplied matrix used only the 58,521 rows with a target
rw = []
for u, w in combinations(AN, 2):
    q = c[[AN[u], AN[w]]].astype(float).dropna()
    z = tgt[[AN[u], AN[w]]].astype(float).dropna()
    r, rt = q.iloc[:, 0].corr(q.iloc[:, 1]), z.iloc[:, 0].corr(z.iloc[:, 1])
    rw.append((f"{u} / {AN[u]}", f"{w} / {AN[w]}", ma[(u, w)], r, len(q), r - ma[(u, w)], rt, len(z), "YES" if abs(r - ma[(u, w)]) > .05 else "no", "yes" if abs(round(r, 2) - ma[(u, w)]) < 1e-9 else "NO", "yes" if abs(round(rt, 2) - ma[(u, w)]) < 1e-9 else "NO"))
ad = pd.DataFrame(rw, columns=["Variable (supplied / analysis table)", "With (supplied / analysis table)", "Supplied airport-day matrix (2 decimals)", "Analysis table: r", "Airport-days", "Change", "Analysis table, rows with a target: r", "Airport-days with a target",
                               "Changed by more than 0.05", "Same to 2 decimals", "Same to 2 decimals on rows with a target"])
ad.to_csv(OUT / "compare_05_supplied_airport_days.csv", index=False, float_format="%.4f")
print("supplied flight matrix:", len(hf), "variables;", len(fl), "comparable pairs; supplied = rebuilt:", (fl["Supplied equals rebuilt to 2 decimals"] == "yes").sum(), "; changed over 0.05:", (fl["Changed by more than 0.05"] == "YES").sum())
print("supplied airport-day matrix:", len(ha), "variables;", len(ad), "pairs; same to 2 decimals:", (ad["Same to 2 decimals"] == "yes").sum(), "; on rows with a target:", (ad["Same to 2 decimals on rows with a target"] == "yes").sum(), "; largest change:", ad.Change.abs().max())
print(ad[(ad["Same to 2 decimals"] == "NO") | (ad["Same to 2 decimals on rows with a target"] == "NO")].T.to_string())
pd.set_option("display.width", 250, "display.max_columns", 30, "display.max_colwidth", 40)
for d in (rec, df, fin):
    print(d.round(3).to_string(index=False), "\n")
