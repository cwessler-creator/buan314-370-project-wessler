"""Step 12: summary tables for the 12 sub-questions in documentation/eda_plan.md.

Numbers and one heat map (12c): no interpretation, no changes to the data. Averages are
over airport-days (each counts once). Percentages are the proportions in the
data times 100. Groups with fewer than 30 rows are flagged. Labels come from the
codebook. Writes output/tables/eda_01*.csv to eda_12*.csv and all of them in
output/tables/eda_tables.md, and the heat map in output/figures.

Run: python3 scripts/12_eda_tables.py
"""
import re
from pathlib import Path

import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output" / "tables"
c = pd.read_parquet(ROOT / "data" / "processed" / "airport_days.parquet")
book = (ROOT / "documentation" / "codebook.md").read_text().split("## Flight table")[0]
LABEL = {r[0]: r[1] for r in ([x.strip() for x in l.strip("|").split(" | ")] for l in book.split("\n") if l.startswith("| ")) if len(r) > 2}
pct = lambda v: LABEL[v] + " (%)"
SHARE, DELAY, N = pct("share_late"), LABEL["mean_delay"], "Airport-days counted"
DAYS = {1: "1 Monday", 2: "2 Tuesday", 3: "3 Wednesday", 4: "4 Thursday", 5: "5 Friday", 6: "6 Saturday", 7: "7 Sunday"}
c["pct_late"] = c.share_late * 100
c["bad"] = c.bad_day.astype("float")
c["day"] = c.day_of_week.map(DAYS)
c["period"] = c.year.map(lambda y: "2019" if y == 2019 else "June 2021-July 2022")
made = []


def save(code, title, df, flag=None):
    """flag: name of the count column; adds the fewer-than-30 column."""
    if flag:
        df = df.copy()
        df["Fewer than 30 rows"] = df[flag].map(lambda v: "YES" if v < 30 else "no")
    df.to_csv(OUT / f"eda_{code}.csv", index=False, float_format="%.4f")
    made.append((code, title, df))


def summary(s, extras):
    """One-variable summary. Every row shows the count behind it."""
    x = s.dropna()
    rows = [("Rows in the table", len(s), len(s)), ("Missing", int(s.isna().sum()), len(s)), ("Mean", x.mean(), len(x)), ("Median", x.median(), len(x)),
            ("Standard deviation", x.std(), len(x)), ("First quartile", x.quantile(.25), len(x)), ("Third quartile", x.quantile(.75), len(x)),
            ("Minimum", x.min(), len(x)), ("Maximum", x.max(), len(x))]
    rows += [(name, 100 * cond(x).sum() / len(x), f"{int(cond(x).sum())} of {len(x)}") for name, cond in extras]
    return pd.DataFrame(rows, columns=["Statistic", "Value", "Count behind it"])


def stats(g, var, name, dec=4):
    return g[var].agg(**{f"{name}: {N.lower()}": "count", f"{name}: mean": "mean", f"{name}: median": "median",
                         f"{name}: first quartile": lambda x: x.quantile(.25), f"{name}: third quartile": lambda x: x.quantile(.75)})


def both(by, name):
    g = c.groupby(by)
    t = pd.concat([g.size().rename("Rows in the table"), stats(g, "pct_late", SHARE), stats(g, "mean_delay", DELAY)], axis=1).reset_index()
    return t.rename(columns={by: name})


def gap(t, key, what):
    rows = []
    for col, unit in ((f"{SHARE}: mean", "percentage points"), (f"{DELAY}: mean", "minutes")):
        hi, lo, cnt = t.loc[t[col].idxmax()], t.loc[t[col].idxmin()], col.replace(": mean", f": {N.lower()}")
        rows.append((col, hi[key], hi[col], hi[cnt], lo[key], lo[col], lo[cnt], hi[col] - lo[col], unit))
    return pd.DataFrame(rows, columns=["Average", f"Highest {what}", "Highest average", "Count behind highest", f"Lowest {what}", "Lowest average", "Count behind lowest", "Gap", "Gap in"])


# 1-2 the outcomes
save("01_share_late_distribution", f"1. {SHARE}", summary(c.pct_late, [("Percent of airport-days at 0%", lambda x: x == 0), ("Percent of airport-days at 100%", lambda x: x == 100)]))
save("02_mean_delay_distribution", f"2. {DELAY}", summary(c.mean_delay, [("Percent of airport-days with an average below 0", lambda x: x < 0)]))
# 3 how the rows are spread
lab = LABEL["flights_scheduled"]
g = c.groupby("origin")
t = pd.concat([g.size().rename("Airport-days (rows)"), g.flights_scheduled.agg(**{f"{lab}: count": "count", f"{lab}: mean": "mean", f"{lab}: median": "median"})], axis=1).reset_index().rename(columns={"origin": LABEL["origin"]})
save("03a_by_airport", "3a. Airport-days and scheduled departures by airport (most scheduled first)", t.sort_values(f"{lab}: mean", ascending=False), "Airport-days (rows)")
for code, col, name in (("03b_by_day_of_week", "day", LABEL["day_of_week"]), ("03c_by_month", "month", LABEL["month"]), ("03d_by_year", "year", LABEL["year"])):
    t = c.groupby(col).agg(rows=("origin", "size"), with_target=("share_late", "count")).reset_index()
    t["p"] = 100 * t.rows / len(c)
    save(code, f"{code[:3].lstrip('0')}. Airport-days by {name.lower()}", t.rename(columns={col: name, "rows": "Airport-days (rows)", "with_target": "With an outcome", "p": f"Percent of all {len(c)} rows"}), "Airport-days (rows)")
save("03e_scheduled_departures", f"3e. {lab} per airport-day", summary(c.flights_scheduled, []))
# 4 the two outcomes together
p = c.dropna(subset=["share_late", "mean_delay"])
save("04a_correlation", "4a. Correlation of the two outcomes", pd.DataFrame([(SHARE, DELAY, p.share_late.corr(p.mean_delay), len(p))], columns=["Variable", "With", "Correlation", N]))
band = (p.pct_late.round(9) // 10).clip(upper=9).astype(int)
t = p.groupby(band).mean_delay.agg(**{N: "count", f"{DELAY}: mean": "mean", f"{DELAY}: median": "median"}).reset_index()
t["pct_late"] = [f"{b * 10} to under {b * 10 + 10}" if b < 9 else "90 to 100" for b in t.pct_late]
save("04b_delay_by_tenth", f"4b. {DELAY} within bands of 10 percentage points", t.rename(columns={"pct_late": SHARE + " band"}), N)
# 5-7 by airport, day, month
t5 = both("origin", LABEL["origin"])
t5["Rank by mean share late"] = t5[f"{SHARE}: mean"].rank(ascending=False).astype(int)
t5["Rank by mean delay"] = t5[f"{DELAY}: mean"].rank(ascending=False).astype(int)
save("05a_airports", "5a. Outcomes by airport (highest mean share late first)", t5.sort_values(f"{SHARE}: mean", ascending=False), f"{SHARE}: {N.lower()}")
save("05b_airport_gap", "5b. Highest and lowest airports", gap(t5, LABEL["origin"], "airport"))
t6 = both("day", LABEL["day_of_week"])
save("06a_day_of_week", "6a. Outcomes by day of week", t6, f"{SHARE}: {N.lower()}")
save("06b_day_gap", "6b. Highest and lowest days", gap(t6, LABEL["day_of_week"], "day"))
t7 = both("month", LABEL["month"])
save("07a_month", "7a. Outcomes by month (all years together)", t7, f"{SHARE}: {N.lower()}")
t7b = both("year_month", LABEL["year_month"])
save("07b_year_month", "7b. Outcomes by year and month", t7b, f"{SHARE}: {N.lower()}")
save("07c_month_gap", "7c. Highest and lowest months", gap(t7, LABEL["month"], "month"))
save("07d_year_month_gap", "7d. Highest and lowest year-months", gap(t7b, LABEL["year_month"], "year-month"))
# 8 bad days
bl = LABEL["bad_day"]
for code, col, name in (("08a_bad_day_by_month", "month", LABEL["month"]), ("08b_bad_day_by_day", "day", LABEL["day_of_week"])):
    t = c.dropna(subset=["bad"]).groupby(col).bad.agg(["count", "sum"]).reset_index()
    t["no"], t["p"] = t["count"] - t["sum"], 100 * t["sum"] / t["count"]
    t = t.astype({"sum": int, "no": int})
    save(code, f"{code[:3].lstrip('0')}. {bl} by {name.lower()}", t[[col, "count", "sum", "no", "p"]].rename(columns={col: name, "count": N, "sum": f"{bl}: yes", "no": f"{bl}: no", "p": f"{bl}: percent yes"}), N)
# 9 day by month
t9 = c.groupby(["month", "day"]).pct_late.agg(**{N: "count", f"{SHARE}: mean": "mean"}).reset_index().rename(columns={"month": LABEL["month"], "day": LABEL["day_of_week"]})
save("09a_day_by_month", "9a. Share late by day of week within each month", t9, N)
top = t9.loc[t9.groupby(LABEL["month"])[f"{SHARE}: mean"].idxmax()]
low = t9.loc[t9.groupby(LABEL["month"])[f"{SHARE}: mean"].idxmin()]
t = top.rename(columns={LABEL["day_of_week"]: "Highest day", N: "Count behind highest", f"{SHARE}: mean": "Highest mean (%)"}).merge(
    low.rename(columns={LABEL["day_of_week"]: "Lowest day", N: "Count behind lowest", f"{SHARE}: mean": "Lowest mean (%)"}), on=LABEL["month"])
save("09b_highest_day_by_month", "9b. Highest and lowest day in each month", t)
save("09c_highest_day_tally", "9c. Number of months in which each day is highest", t["Highest day"].value_counts().rename_axis("Highest day").reset_index(name="Months (of 12)"))
# 10 airports in the two periods
w = c.groupby(["origin", "period"]).pct_late.agg(["count", "mean"]).unstack("period")
a, b = "2019", "June 2021-July 2022"
t = pd.DataFrame({LABEL["origin"]: w.index, f"{a}: {N.lower()}": w[("count", a)].values, f"{a}: {SHARE}, mean": w[("mean", a)].values,
                  f"{b}: {N.lower()}": w[("count", b)].values, f"{b}: {SHARE}, mean": w[("mean", b)].values})
ca, cb = f"{a}: {SHARE}, mean", f"{b}: {SHARE}, mean"
t[f"Rank {a}"], t[f"Rank {b}"] = t[ca].rank(ascending=False).astype(int), t[cb].rank(ascending=False).astype(int)
t["Change (percentage points)"] = t[cb] - t[ca]
t["Smaller count"] = t[[f"{a}: {N.lower()}", f"{b}: {N.lower()}"]].min(axis=1)
save("10a_airports_two_periods", f"10a. Airports in {a} and {b} (highest in {b} first)", t.sort_values(cb, ascending=False), "Smaller count")
in_a, in_b = set(t.nsmallest(10, f"Rank {a}")[LABEL["origin"]]), set(t.nsmallest(10, f"Rank {b}")[LABEL["origin"]])
save("10b_periods_agreement", "10b. Agreement between the periods", pd.DataFrame(
    [("Correlation of the two sets of airport means", t[ca].corr(t[cb]), f"{len(t)} airports"), ("Correlation of the two sets of ranks", t[f"Rank {a}"].corr(t[f"Rank {b}"]), f"{len(t)} airports"),
     ("Airports in the 10 highest of both periods", len(in_a & in_b), "10 and 10 airports"), (f"Airports higher in {b}", int((t["Change (percentage points)"] > 0).sum()), f"{len(t)} airports")], columns=["Statistic", "Value", "Count behind it"]))
big = t.reindex(t["Change (percentage points)"].abs().sort_values(ascending=False).index).head(10)
save("10c_largest_changes", "10c. Ten airports that change most", big[[LABEL["origin"], f"{a}: {N.lower()}", ca, f"{b}: {N.lower()}", cb, "Change (percentage points)"]], None)
# 11 missing and unusual values. "Extreme" = beyond 3 interquartile ranges of the quartiles (a rule chosen for this table)
def fences(s):
    q1, q3 = s.quantile(.25), s.quantile(.75)
    return q1 - 3 * (q3 - q1), q3 + 3 * (q3 - q1)


lo1, hi1 = fences(c.pct_late)
lo2, hi2 = fences(c.mean_delay)
c["missing"] = c.share_late.isna()
c["few"] = c.flights_with_result.between(1, 9)
c["ext_share"] = (c.pct_late < lo1) | (c.pct_late > hi1)
c["ext_delay"] = (c.mean_delay < lo2) | (c.mean_delay > hi2)
K = {"missing": "Outcome missing", "few": "1 to 9 flights with a result", "ext_share": f"{SHARE} extreme (over {hi1:.2f})", "ext_delay": f"{DELAY} extreme (under {lo2:.2f} or over {hi2:.2f})"}
save("11a_counts", "11a. Missing and unusual airport-days", pd.DataFrame([(v, int(c[k].sum()), 100 * c[k].sum() / len(c), len(c)) for k, v in K.items()], columns=["Kind", "Airport-days", "Percent", "Of rows"]))
rows = c[c.missing | c.few | c.ext_share | c.ext_delay]
show = rows[["origin", "flight_date", "flights_scheduled", "flights_cancelled", "flights_with_result", "pct_late", "mean_delay"]].copy()
show["flight_date"] = show.flight_date.dt.strftime("%Y-%m-%d")
for k, v in K.items():
    show[v] = rows[k].map({True: "yes", False: ""})
save("11b_list", "11b. Every missing or unusual airport-day", show.rename(columns={**{x: LABEL[x] for x in ("origin", "flight_date", "flights_scheduled", "flights_cancelled", "flights_with_result")}, "pct_late": SHARE, "mean_delay": DELAY}))
for code, col, name in (("11c_by_month", "year_month", LABEL["year_month"]), ("11d_by_airport", "origin", LABEL["origin"])):
    t = c.groupby(col).agg(**{"Airport-days (rows)": ("origin", "size"), **{v: (k, "sum") for k, v in K.items()}}).reset_index().rename(columns={col: name})
    t["Any of the four"] = c.assign(any=c.missing | c.few | c.ext_share | c.ext_delay).groupby(col)["any"].sum().values
    save(code, f"{code[:3]}. Missing and unusual airport-days by {name.lower()}", t.sort_values("Any of the four", ascending=False) if col == "origin" else t, "Airport-days (rows)")
out = []
for nm, keep in (("All airport-days with an outcome", ~c.missing), ("Without days of 1 to 9 results", ~c.missing & ~c.few), ("Without extreme share late", ~c.missing & ~c.ext_share),
                 ("Without extreme average delay", ~c.missing & ~c.ext_delay), ("Without any of the three", ~c.missing & ~c.few & ~c.ext_share & ~c.ext_delay)):
    d = c[keep]
    out.append((nm, len(d), d.pct_late.mean(), d.pct_late.median(), d.mean_delay.mean(), d.mean_delay.median()))
save("11e_with_and_without", "11e. Averages with and without the unusual airport-days", pd.DataFrame(out, columns=["Airport-days used", N, f"{SHARE}: mean", f"{SHARE}: median", f"{DELAY}: mean", f"{DELAY}: median"]), N)
# 12 correlation matrix, pairwise
V = ["share_late", "mean_delay", "bad_day", "flights_scheduled", "share_late_7d_lag2", "share_late_lag2", "mean_delay_lag2", "cancel_share_lag2", "day_of_week", "month"]
m = c[V].astype(float)
r = m.corr()
ok = m.notna().astype(int)
cnt = ok.T @ ok
for code, title, tab in (("12a_correlations", "12a. Correlation matrix", r), ("12b_counts", "12b. Airport-days behind each correlation", cnt)):
    tab = tab.copy()
    tab.index = tab.columns = [LABEL[v] for v in V]
    save(code, title, tab.rename_axis("Variable").reset_index(), None)

# 12c-12e every numeric variable in the processed data (all rows; each pair uses the rows where both are present).
# bad_day is the only two-category variable in the table; it is coded 1 = bad day, 0 = not (see the codebook).
V2 = [v for v in pd.read_parquet(ROOT / "data" / "processed" / "airport_days.parquet").select_dtypes("number").columns]
m2 = c[V2].astype(float)
r2 = m2.corr()
ok2 = m2.notna().astype(int)
cnt2 = ok2.T @ ok2
for code, title, tab in (("12c_all_numeric_correlations", f"12c. Correlation matrix of all {len(V2)} numeric variables", r2), ("12d_all_numeric_counts", "12d. Airport-days behind each correlation in 12c", cnt2)):
    tab = tab.copy()
    tab.index = tab.columns = [LABEL[v] for v in V2]
    save(code, title, tab.rename_axis("Variable").reset_index(), None)
pairs = [(LABEL[a], LABEL[b], r2.loc[a, b], int(cnt2.loc[a, b])) for i, a in enumerate(V2) for b in V2[i + 1:]]
npairs = len(pairs)
pairs = sorted((q for q in pairs if abs(q[2]) >= 0.2), key=lambda q: -abs(q[2]))
save("12e_pairs_02", f"12e. Pairs with a correlation of 0.2 or more in absolute value, strongest first ({len(pairs)} of {npairs} pairs)", pd.DataFrame(pairs, columns=["Variable", "With", "Correlation", N]))
cm = LinearSegmentedColormap.from_list("red_gray_blue", ["#b3261e", "#e58a84", "#f0efec", "#7fb0e8", "#1c5cab"])  # red = negative, gray = 0, blue = positive
fig, ax = plt.subplots(figsize=(13.5, 12.5), facecolor="white")
im = ax.imshow(r2.values, cmap=cm, vmin=-1, vmax=1)
names = [textwrap.fill(LABEL[v], 30) for v in V2]
ax.set_xticks(range(len(V2)), names, rotation=90, fontsize=9.5)
ax.set_yticks(range(len(V2)), names, fontsize=9.5)
ax.set_xticks([x - .5 for x in range(1, len(V2))], minor=True)
ax.set_yticks([x - .5 for x in range(1, len(V2))], minor=True)
ax.grid(which="minor", color="white", linewidth=2)
ax.tick_params(which="both", length=0)
ax.spines[:].set_visible(False)
for i in range(len(V2)):
    for j in range(len(V2)):
        x = round(r2.values[i, j], 2) + 0.0
        ax.text(j, i, f"{x:.2f}", ha="center", va="center", fontsize=9.5, color="white" if abs(x) > .7 else "#1a1a19")
lo_n, hi_n = int(cnt2.values.min()), int(cnt2.values.max())
ax.set_title(f"Correlation of the {len(V2)} numeric variables\n{len(c):,} airport-days; each pair uses the {lo_n:,} to {hi_n:,} rows where both variables are present", loc="left", fontsize=13, pad=14)
cb = fig.colorbar(im, ax=ax, shrink=.5, pad=.02, ticks=[-1, -.5, 0, .5, 1])
cb.set_label("Correlation (0 = gray)", fontsize=10)
cb.outline.set_visible(False)
for ext in ("png", "pdf"):
    fig.savefig(ROOT / "output" / "figures" / f"eda_12c_correlation_heatmap.{ext}", dpi=200, bbox_inches="tight", metadata={"CreationDate": None} if ext == "pdf" else None)
plt.close(fig)

L = ["# Exploration tables", "", "Written by scripts/12_eda_tables.py from data/processed/airport_days.parquet. Numbers only. Averages are over airport-days.", ""]
for code, title, df in made:
    f = lambda v: f"{v:,.2f}" if isinstance(v, float) else str(v)
    L += [f"## {title}", "", f"File: eda_{code}.csv", "", "| " + " | ".join(map(str, df.columns)) + " |", "|" + "---|" * len(df.columns),
          *["| " + " | ".join(f(v) for v in r) + " |" for r in df.itertuples(index=False)], ""]
(OUT / "eda_tables.md").write_text("\n".join(L))
for code, title, df in made:
    print(f"{code}: {len(df)} rows | {title}" + (f" | groups under 30 rows: {int((df['Fewer than 30 rows'] == 'YES').sum())}" if "Fewer than 30 rows" in df else ""))
