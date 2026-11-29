"""Step 08: keep the modeling period and large airports, add calendar variables
(cleaning plan steps 17-20).

Large airport: averages 50 or more scheduled departures per calendar day over
the modeling period. Output: data/processed/airport_days.parquet and the same
table as airport_days.csv for opening in a spreadsheet.

Run: python3 scripts/08_scope_and_calendar.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data" / "processed"
a = pd.read_parquet(P / "airport_days_all.parquet")
days = pd.date_range("2019-01-01", "2019-12-31").union(pd.date_range("2021-06-01", "2022-07-31"))
b = a[a.flight_date.isin(days)]
avg = b.groupby("origin").flights_scheduled.sum() / len(days)
big = avg[avg >= 50].index
c = b[b.origin.isin(big)].copy()
c["year"] = c.flight_date.dt.year
c["month"] = c.flight_date.dt.month
c["day_of_week"] = c.flight_date.dt.dayofweek + 1
c["year_month"] = c.flight_date.dt.strftime("%Y-%m")
c = c.sort_values(["origin", "flight_date"]).reset_index(drop=True)
hist = [x for x in c.columns if x.endswith("lag2")]
print(f"airport-days: all {len(a):,} | in period {len(b):,} | large airports {len(c):,}")
print(f"flights: all {a.flights_scheduled.sum():,} | in period {b.flights_scheduled.sum():,} | large airports {c.flights_scheduled.sum():,}")
print(f"airports {c.origin.nunique()} | days {len(days)} | with target {c.share_late.notna().sum():,} | bad days {int(c.bad_day.sum()):,}")
print("target present, any history blank:", int((c.share_late.notna() & c[hist].isna().any(axis=1)).sum()))
assert not c.duplicated(["origin", "flight_date"]).any()
assert (len(c), c.share_late.notna().sum(), c.bad_day.sum(), c.origin.nunique()) == (58534, 58521, 8931, 74), "STOP: not the expected counts"
c.to_parquet(P / "airport_days.parquet", index=False)
c.to_csv(P / "airport_days.csv", index=False)
