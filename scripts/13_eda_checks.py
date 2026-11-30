"""Step 13: checks on the interpretations of sub-questions 5, 6, 7 and 10.

Reads only; changes no data and removes no rows from any saved file. Each check
was named in the review of the interpretations and approved by the analyst.
Numbers only: no interpretation, no charts. Averages are over airport-days unless
a table says "flights". Groups with fewer than 30 rows are flagged.

Choices made here (not in the data):
- Holiday weeks: the holiday and the 3 days each side, for New Year's Day, Memorial
  Day, July 4, Labor Day, Thanksgiving and Christmas. Windows that run past the edge of the data period are cut short.
- Airline = airline_code (the operating airline, so regional partners are separate).
- A pair of groups is compared only where both sides have 30 or more flights.
- Flagged day = missing, 1-9 results, or beyond 3 interquartile ranges (as in table 11).

Run: python3 scripts/13_eda_checks.py
"""
from pathlib import Path

import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.dataset as ds

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output" / "tables"
A, B = "2019", "June 2021-July 2022"
DAYS = {1: "1 Monday", 2: "2 Tuesday", 3: "3 Wednesday", 4: "4 Thursday", 5: "5 Friday", 6: "6 Saturday", 7: "7 Sunday"}
SH, DL = "Share late (%)", "Average arrival delay (minutes)"
c = pd.read_parquet(ROOT / "data" / "processed" / "airport_days.parquet")
c["pct"] = c.share_late * 100
c["cancel"] = c.cancel_share * 100
c["day"] = c.day_of_week.map(DAYS)
c["period"] = c.year.map(lambda y: A if y == 2019 else B)
made = []


def save(code, title, df, flag=None):
    df = df.copy()
    if flag:
        cols = [flag] if isinstance(flag, str) else flag
        df["Fewer than 30 rows"] = df[cols].min(axis=1).map(lambda v: "YES" if v < 30 else "no")
    df.to_csv(OUT / f"check_{code}.csv", index=False, float_format="%.4f")
    made.append((code, title, df))


def fences(s):
    q1, q3 = s.quantile(.25), s.quantile(.75)
    return q1 - 3 * (q3 - q1), q3 + 3 * (q3 - q1)


rank = lambda s: s.rank(ascending=False, method="min").astype(int)

# ---- flights in scope with a result, grouped once by period, airport, destination, airline
big = set(c.origin.unique())
parts = []
D = lambda s: pa.scalar(pd.Timestamp(s).date())
scan = ds.dataset(ROOT / "data" / "processed" / "flights_clean.parquet").scanner(
    columns=["flight_date", "origin", "dest", "airline_code", "arr_late15"],
    filter=(((pc.field("flight_date") >= D("2019-01-01")) & (pc.field("flight_date") <= D("2019-12-31"))) |
            ((pc.field("flight_date") >= D("2021-06-01")) & (pc.field("flight_date") <= D("2022-07-31")))) & pc.field("arr_late15").is_valid(),
    batch_size=500_000)
for b in scan.to_batches():
    if b.num_rows == 0:
        continue
    f = b.to_pandas()
    f = f[f.origin.isin(big)]
    f["period"] = pd.to_datetime(f.flight_date).dt.year.map(lambda y: A if y == 2019 else B)
    for k in ("origin", "dest", "airline_code"):
        f[k] = f[k].astype(str)
    parts.append(f.groupby(["period", "origin", "dest", "airline_code"]).arr_late15.agg(n="count", late="sum").reset_index())
F = pd.concat(parts).groupby(["period", "origin", "dest", "airline_code"])[["n", "late"]].sum().reset_index()
assert F.n.sum() == c.flights_with_result.sum(), "flights do not match the analysis table"
print("flights with a result:", int(F.n.sum()))


def mix(by):
    """Each airport's flights against the OTHER 73 airports' flights in the same group (destination or airline),
    weighted by the airport's own flights."""
    g = F.groupby(["origin", by])[["n", "late"]].sum().reset_index()
    tot = g.groupby(by)[["n", "late"]].sum().rename(columns={"n": "tn", "late": "tl"})
    g = g.join(tot, on=by)
    g["on"], g["ol"] = g.tn - g.n, g.tl - g.late
    u = g[(g.n >= 30) & (g.on >= 30)].copy()
    u["exp"] = u.n * u.ol / u.on
    t = u.groupby("origin").agg(groups=(by, "size"), n=("n", "sum"), late=("late", "sum"), exp=("exp", "sum")).reset_index()
    t["all"] = t.origin.map(g.groupby("origin").n.sum())
    t["own"], t["other"] = 100 * t.late / t.n, 100 * t.exp / t.n
    t["diff"] = t.own - t.other
    t["r1"], t["r2"] = rank(t.own), rank(t["diff"])
    nm = {"dest": "Destinations", "airline_code": "Airlines"}[by]
    t = t[["origin", "all", "groups", "n", "own", "other", "diff", "r1", "r2"]].sort_values("diff", ascending=False)
    return u, t.rename(columns={"origin": "Origin Airport", "all": "Flights with a result", "groups": f"{nm} compared", "n": "Flights compared", "own": "Own share late (%, flights)",
                                "other": f"Other airports' share late, same {nm.lower()} (%, flights)", "diff": "Difference (points)", "r1": "Rank by own share late", "r2": "Rank by difference"})


# 5 -------------------------------------------------------------------------------------------
u, t = mix("dest")
save("05_1_destinations", "5, check 1: each airport against other airports' flights to the same destinations (flights)", t, "Flights compared")
e = u[u.origin == "EWR"].sort_values("n", ascending=False)
save("05_1b_ewr_destinations", "5, check 1: EWR by destination (flights)", pd.DataFrame({"Destination": e.dest, "EWR flights": e.n, "EWR share late (%)": 100 * e.late / e.n, "Other airports' flights": e.on,
     "Other airports' share late (%)": 100 * e.ol / e.on, "Difference (points)": 100 * e.late / e.n - 100 * e.ol / e.on}), ["EWR flights", "Other airports' flights"])
u, t = mix("airline_code")
save("05_2_airlines", "5, check 2: each airport against other airports' flights on the same airlines (flights)", t, "Flights compared")
e = u[u.origin == "EWR"].sort_values("n", ascending=False)
save("05_2b_ewr_airlines", "5, check 2: EWR by airline (flights)", pd.DataFrame({"Airline code": e.airline_code, "EWR flights": e.n, "EWR share late (%)": 100 * e.late / e.n, "Other airports' flights": e.on,
     "Other airports' share late (%)": 100 * e.ol / e.on, "Difference (points)": 100 * e.late / e.n - 100 * e.ol / e.on}), ["EWR flights", "Other airports' flights"])
lo1, hi1 = fences(c.pct)
lo2, hi2 = fences(c.mean_delay)
c["flag"] = c.share_late.isna() | c.flights_with_result.between(1, 9) | (c.pct > hi1) | (c.pct < lo1) | (c.mean_delay > hi2) | (c.mean_delay < lo2)
k = c[~c.flag]
t = pd.DataFrame({"n": c.groupby("origin").pct.count(), "mean": c.groupby("origin").pct.mean(), "median": c.groupby("origin").pct.median(), "n2": k.groupby("origin").pct.count(), "mean2": k.groupby("origin").pct.mean(),
                  "dm": c.groupby("origin").mean_delay.mean(), "dmed": c.groupby("origin").mean_delay.median(), "dm2": k.groupby("origin").mean_delay.mean()}).reset_index()
for s, d in (("mean", "Rank by mean share late"), ("median", "Rank by median share late"), ("mean2", "Rank by mean share late, unflagged days"), ("dm", "Rank by mean delay"), ("dmed", "Rank by median delay"), ("dm2", "Rank by mean delay, unflagged days")):
    t[d] = rank(t[s])
save("05_3_extreme_days", "5, check 3: airports ranked by median and without flagged days", t.sort_values("mean", ascending=False).rename(columns={"origin": "Origin Airport", "n": "Airport-days counted", "mean": f"{SH}: mean", "median": f"{SH}: median",
     "n2": "Unflagged airport-days counted", "mean2": f"{SH}: mean, unflagged days", "dm": f"{DL}: mean", "dmed": f"{DL}: median", "dm2": f"{DL}: mean, unflagged days"}), "Unflagged airport-days counted")

# 6 -------------------------------------------------------------------------------------------
H = {"New Year's Day": ["2019-01-01", "2020-01-01", "2022-01-01"], "Memorial Day": ["2019-05-27", "2021-05-31", "2022-05-30"], "July 4": ["2019-07-04", "2021-07-04", "2022-07-04"],
     "Labor Day": ["2019-09-02", "2021-09-06"], "Thanksgiving": ["2019-11-28", "2021-11-25"], "Christmas": ["2019-12-25", "2021-12-25"]}
hol = {pd.Timestamp(x) + pd.Timedelta(days=d) for v in H.values() for x in v for d in range(-3, 4)}
c["holiday"] = c.flight_date.isin(hol)


def byday(d):
    g = d.groupby("day")
    return pd.DataFrame({"dates": g.flight_date.nunique(), "n": g.pct.count(), "p": g.pct.mean(), "m": g.mean_delay.mean()})


x, y = byday(c), byday(c[~c.holiday])
t = pd.concat([x, y.add_suffix("2")], axis=1).reset_index()
save("06_1_holiday_weeks", f"6, check 1: day of week with and without holiday weeks ({c[c.holiday].flight_date.nunique()} dates set aside)", t.rename(columns={"day": "Day of Week", "dates": "All dates: dates", "n": "All dates: airport-days", "p": f"All dates: {SH}, mean", "m": f"All dates: {DL}, mean",
     "dates2": "Without holiday weeks: dates", "n2": "Without holiday weeks: airport-days", "p2": f"Without holiday weeks: {SH}, mean", "m2": f"Without holiday weeks: {DL}, mean"}), "Without holiday weeks: airport-days")
c["third"] = c.groupby(["origin", "period"]).flights_scheduled.transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False))
T = {0: "1 Fewest flights", 1: "2 Middle", 2: "3 Most flights"}
g = c.groupby(["third", "day"])
t = pd.DataFrame({"n": g.pct.count(), "p": g.pct.mean(), "m": g.mean_delay.mean()}).reset_index()
t["third"] = t.third.map(T)
save("06_2_traffic", "6, check 2: day of week within thirds of scheduled departures (thirds set within each airport and period)", t.rename(columns={"third": "Third of the airport's own days", "day": "Day of Week", "n": "Airport-days counted", "p": f"{SH}: mean", "m": f"{DL}: mean"}), "Airport-days counted")
dt = c.groupby(["flight_date", "day", "year_month"]).agg(n=("pct", "count"), p=("pct", "mean"), m=("mean_delay", "mean"), can=("cancel", "mean")).reset_index()
g = dt.groupby("day")
t = pd.DataFrame({"Dates counted": g.p.count(), f"Mean of date averages: {SH}": g.p.mean(), f"Median of date averages: {SH}": g.p.median(), f"Standard deviation of date averages: {SH}": g.p.std(),
                  f"Mean of date averages: {DL}": g.m.mean(), f"Median of date averages: {DL}": g.m.median(), f"Standard deviation of date averages: {DL}": g.m.std()}).reset_index().rename(columns={"day": "Day of Week"})
save("06_3_by_date", "6, check 3: each date averaged over its airports first, then by day of week", t, "Dates counted")

# 7 -------------------------------------------------------------------------------------------
g = c.groupby(["month", "period"])
w = pd.DataFrame({"n": g.pct.count(), "p": g.pct.mean(), "m": g.mean_delay.mean()}).unstack("period")
t = pd.DataFrame({"Month": w.index, **{f"{q}: airport-days": w[("n", q)].values for q in (A, B)}, **{f"{q}: {SH}, mean": w[("p", q)].values for q in (A, B)}, **{f"{q}: {DL}, mean": w[("m", q)].values for q in (A, B)}})
for q in (A, B):
    t[f"{q}: rank by share late"] = rank(t[f"{q}: {SH}, mean"])
    t[f"{q}: rank by delay"] = rank(t[f"{q}: {DL}, mean"])
save("07_1_within_period", "7, check 1: months within each period", t, [f"{q}: airport-days" for q in (A, B)])
rows = []
j = c[c.year_month == "2021-07"]
jd = dt[dt.year_month == "2021-07"].sort_values("p", ascending=False)
worst = set(jd.flight_date.head(5))
for nm, d in (("July 2021, all dates", j), ("July 2021, without its worst five dates", j[~j.flight_date.isin(worst)])):
    rows.append((nm, d.flight_date.nunique(), d.pct.count(), d.pct.mean(), d.mean_delay.mean()))
for ym, d in c.groupby("year_month"):
    top = set(dt[dt.year_month == ym].nlargest(5, "p").flight_date)
    d2 = d[~d.flight_date.isin(top)]
    rows.append((f"{ym}, without its worst five dates", d2.flight_date.nunique(), d2.pct.count(), d2.pct.mean(), d2.mean_delay.mean()))
save("07_2_worst_dates", "7, check 2: July 2021 with and without its worst five dates, and every year-month without its own worst five (worst = highest average share late; 26 year-months)",
     pd.DataFrame(rows, columns=["Dates used", "Dates", "Airport-days counted", f"{SH}: mean", f"{DL}: mean"]), "Airport-days counted")
save("07_2b_july_2021_dates", "7, check 2: July 2021 by date (highest share late first)", pd.DataFrame({"Flight date": jd.flight_date.dt.strftime("%Y-%m-%d"), "Airport-days counted": jd.n, f"{SH}: mean": jd.p, f"{DL}: mean": jd.m}), "Airport-days counted")
for code, col, nm in (("07_3_cancellations_month", "month", "Month"), ("07_3b_cancellations_year_month", "year_month", "Year and month")):
    g = c.groupby(col)
    t = pd.DataFrame({"Airport-days with an outcome": g.pct.count(), f"{SH}: mean": g.pct.mean(), "Airport-days (rows)": g.size(), "Share cancelled (%): mean": g.cancel.mean(),
                      "Departures scheduled": g.flights_scheduled.sum(), "Departures cancelled": g.flights_cancelled.sum()}).reset_index().rename(columns={col: nm})
    t["Departures cancelled (% of scheduled, flights)"] = 100 * t["Departures cancelled"] / t["Departures scheduled"]
    t["Rank by share late"], t["Rank by share cancelled"] = rank(t[f"{SH}: mean"]), rank(t["Share cancelled (%): mean"])
    save(code, f"7, check 3: cancellations beside lateness, by {nm.lower()}", t, "Airport-days with an outcome")

# 10 ------------------------------------------------------------------------------------------
def agree(t, a, b, name, n_a, n_b):
    ra, rb = rank(t[a]), rank(t[b])
    return (name, len(t), n_a, n_b, t[a].corr(t[b]), t[a].rank().corr(t[b].rank()), len(set(t[ra <= 10].origin) & set(t[rb <= 10].origin)), int((t[b] > t[a]).sum()), (t[b] - t[a]).mean())


AC = ["Comparison", "Airports", "Airport-days, first side", "Airport-days, second side", "Correlation of means", "Correlation of ranks", "Airports in the 10 highest of both", "Airports higher on the second side", "Mean change, second minus first (points)"]
raw = c.groupby(["origin", "period"]).pct.mean().unstack().reset_index()
m = c.groupby(["origin", "period", "month"]).pct.agg(["count", "mean"]).reset_index()
assert (m.groupby(["origin", "period"]).size() == 12).all()
eq = m.groupby(["origin", "period"])["mean"].mean().unstack().reset_index()
first = c[(c.period == A) | (c.year_month < "2022-06")]
same = first.groupby(["origin", "period"]).pct.mean().unstack().reset_index()
na, nb = int(c[c.period == A].pct.count()), int(c[c.period == B].pct.count())
rows = [agree(raw, A, B, "As in table 10 (all airport-days)", na, nb), agree(eq, A, B, "Each of the 12 months counted equally", na, nb),
        agree(same, A, B, "2019 against June 2021-May 2022 only (12 months)", na, int(first[first.period == B].pct.count()))]
save("10_1_matching_months", "10, check 1: agreement between the periods with months matched", pd.DataFrame(rows, columns=AC))
t = pd.DataFrame({"Origin Airport": raw.origin, "Change, as in table 10 (points)": raw[B] - raw[A], f"Equal months: {A} (%)": eq[A], f"Equal months: {B} (%)": eq[B], "Equal months: change (points)": eq[B] - eq[A]})
cn = c.groupby(["origin", "period"]).pct.count().unstack()
t[f"{A}: airport-days"], t[f"{B}: airport-days"] = cn[A].values, cn[B].values
t[f"Equal months: rank {A}"], t[f"Equal months: rank {B}"] = rank(t[f"Equal months: {A} (%)"]), rank(t[f"Equal months: {B} (%)"])
save("10_1b_matching_months_airports", "10, check 1: airports with each month counted equally", t.sort_values(f"Equal months: {B} (%)", ascending=False), [f"{q}: airport-days" for q in (A, B)])
g = F.groupby(["origin", "airline_code", "period"])[["n", "late"]].sum().unstack("period").fillna(0)
g.columns = [f"{x}_{'a' if y == A else 'b'}" for x, y in g.columns]
g = g.reset_index()
ok = g[(g.n_a >= 30) & (g.n_b >= 30)].copy()
ok["ra"], ok["rb"] = ok.late_a / ok.n_a, ok.late_b / ok.n_b
out = []
for o, d in g.groupby("origin"):
    s = ok[ok.origin == o]
    w = s.n_a / s.n_a.sum()
    out.append((o, int(d.n_a.sum()), int(d.n_b.sum()), 100 * d.late_a.sum() / d.n_a.sum(), 100 * d.late_b.sum() / d.n_b.sum(), len(s), int(s.n_a.sum()), int(s.n_b.sum()), 100 * (w * s.ra).sum(), 100 * (w * s.rb).sum()))
t = pd.DataFrame(out, columns=["Origin Airport", f"{A}: flights", f"{B}: flights", f"{A}: share late (%, flights)", f"{B}: share late (%, flights)", "Airlines in both periods", f"{A}: flights, same airlines", f"{B}: flights, same airlines",
                               f"{A}: share late, same airlines and 2019 mix (%)", f"{B}: share late, same airlines and 2019 mix (%)"])
t["Change, all flights (points)"] = t[f"{B}: share late (%, flights)"] - t[f"{A}: share late (%, flights)"]
t["Change, same airlines and 2019 mix (points)"] = t[f"{B}: share late, same airlines and 2019 mix (%)"] - t[f"{A}: share late, same airlines and 2019 mix (%)"]
save("10_2_same_airlines", "10, check 2: change with the same airlines in their 2019 proportions (flights)", t.sort_values("Change, all flights (points)", ascending=False), [f"{q}: flights, same airlines" for q in (A, B)])
d = g[g.origin.isin(["DAL", "BWI", "HOU"])].copy()
for q, s in ((A, "a"), (B, "b")):
    tot = d.groupby("origin")[f"n_{s}"].transform("sum")
    d[f"{q}: % of the airport's flights"] = 100 * d[f"n_{s}"] / tot
    d[f"{q}: share late (%)"] = 100 * d[f"late_{s}"] / d[f"n_{s}"].where(d[f"n_{s}"] > 0)
d["Change (points)"] = d[f"{B}: share late (%)"] - d[f"{A}: share late (%)"]
d = d.astype({"n_a": int, "n_b": int})[["origin", "airline_code", "n_a", "n_b"] + [f"{q}: {x}" for q in (A, B) for x in ("% of the airport's flights", "share late (%)")] + ["Change (points)"]]
save("10_2b_three_airports", "10, check 2: DAL, BWI and HOU by airline (flights)", d.sort_values(["origin", "n_b"], ascending=[True, False]).rename(columns={"origin": "Origin Airport", "airline_code": "Airline code", "n_a": f"{A}: flights", "n_b": f"{B}: flights"}), [f"{A}: flights", f"{B}: flights"])
alt = (c.flight_date - pd.Timestamp("2019-01-01")).dt.days % 2
c["half"] = alt.map({0: "odd", 1: "even"})
rows = []
for q in (A, B):
    h = c[c.period == q].groupby(["origin", "half"]).pct.mean().unstack().reset_index()
    n = c[c.period == q].groupby("half").pct.count()
    rows.append(agree(h, "odd", "even", f"{q}: alternate dates against the others", int(n["odd"]), int(n["even"])))
c["mth"] = (c.year * 12 + c.month) % 2
for q in (A, B):
    h = c[c.period == q].groupby(["origin", "mth"]).pct.mean().unstack().reset_index().rename(columns={0: "x0", 1: "x1"})
    n = c[c.period == q].groupby("mth").pct.count()
    rows.append(agree(h, "x1", "x0", f"{q}: odd-numbered months against even-numbered months", int(n[1]), int(n[0])))
rows.append(agree(raw, A, B, "2019 against June 2021-July 2022 (table 10)", na, nb))
save("10_3_chance", "10, check 3: how much ranks move within one period (split halves) and between periods", pd.DataFrame(rows, columns=AC))

L = ["# Exploration checks (sub-questions 5, 6, 7 and 10)", "", "Written by scripts/13_eda_checks.py. Numbers only. Averages are over airport-days unless a table says flights.", ""]
for code, title, df in made:
    f = lambda v: f"{v:,.2f}" if isinstance(v, float) else (f"{v:,}" if isinstance(v, int) else str(v))
    L += [f"## {title}", "", f"File: check_{code}.csv", "", "| " + " | ".join(map(str, df.columns)) + " |", "|" + "---|" * len(df.columns), *["| " + " | ".join(f(v) for v in r) + " |" for r in df.itertuples(index=False)], ""]
(OUT / "check_tables.md").write_text("\n".join(L))
for code, title, df in made:
    print(f"{code}: {len(df)} rows" + (f" | groups under 30 rows: {int((df['Fewer than 30 rows'] == 'YES').sum())}" if "Fewer than 30 rows" in df else ""))
