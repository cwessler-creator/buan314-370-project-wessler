"""Step 15: report figures, one per sub-question, numbered to match documentation/eda_plan.md.

Loads the project style (scripts/figure_style.py) and draws from the processed data only.
Each figure is saved 6.5 inches wide as PNG and PDF in output/figures, and the summary
table behind it is printed and saved as output/tables/fig_NN.csv. Changes no data.

Titles are finding sentences drafted from the "What I found" text and approved by the analyst on 2026-12-02.
The titles of figures 4 and 12 were drafted by the assistant at the analyst's request on 2026-12-17.
On 2026-12-17 the analyst chose to fix the most serious problem found in each figure
(documentation/figure_review.md): titles of 5, 6 and 10 now say "arriving late" instead of "late departures";
6 is split into two panels; 7 is drawn by calendar month; 10 colors airports above and below the line;
12 leaves out the three calendar variables; 4 states that both measures come from the same flights.

Run: python3 scripts/15_figures.py
"""
import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

from figure_style import COLORS, INK, MUTED, ONE, REPORT_WIDTH, SIZE, cmap, finish, new_figure, report_size, save

ROOT = Path(__file__).resolve().parent.parent
TABLES = ROOT / "output" / "tables"
report_size()
c = pd.read_parquet(ROOT / "data" / "processed" / "airport_days.parquet")
book = (ROOT / "documentation" / "codebook.md").read_text().split("## Flight table")[0]
LABEL = {r[0]: r[1] for r in ([x.strip() for x in l.strip("|").split(" | ")] for l in book.split("\n") if l.startswith("| ")) if len(r) > 2}
UNIT = {r[0]: r[3] for r in ([x.strip() for x in l.strip("|").split(" | ")] for l in book.split("\n") if l.startswith("| ")) if len(r) > 3}
assert UNIT["share_late"].startswith("proportion") and UNIT["flights_scheduled"] == "flights"
PCT = f"{LABEL['share_late']} (%)"
SOURCE = "Source: U.S. Bureau of Transportation Statistics on-time data, Kaggle copy by R. Mulla (CC0); data/processed/airport_days.parquet."
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
A, B = COLORS["period"]
c["pct"] = c.share_late * 100
c["period"] = np.where(c.year == 2019, A, B)
w = c[c.pct.notna()]
N = len(w)


def show(code, table, mapping):
    table.to_csv(TABLES / f"fig_{code}.csv", index=False, float_format="%.4f")
    print(f"\n=== Figure {code} ===\n{table.round(2).to_string(index=False)}\nMapping:")
    for k, v in mapping.items():
        print(f"  {k:7s} {v}")


def head(fig, title, sub, caption):
    fig.suptitle(title, x=0.01, ha="left", fontsize=SIZE["title"], fontweight="bold")
    finish(fig, textwrap.fill(caption, 128, break_on_hyphens=False))


# ---- 5. airports ------------------------------------------------------------------------
g = w.groupby(["origin", "period"]).pct.agg(["count", "mean"]).unstack("period")
t = pd.DataFrame({"origin": g.index, "all_n": w.groupby("origin").pct.count().values, "all_mean": w.groupby("origin").pct.mean().values,
                  "n_2019": g[("count", A)].values, "mean_2019": g[("mean", A)].values, "n_later": g[("count", B)].values, "mean_later": g[("mean", B)].values})
t = t.sort_values("all_mean", ascending=False).reset_index(drop=True)
t["rank"] = t.index + 1
fig, axs = new_figure(figsize=(REPORT_WIDTH, 7.4), ncols=2, sharex=True)  # two columns of 37 so codes can be 8.5 point
for k, ax in enumerate(axs):
    h = t.iloc[37 * k:37 * (k + 1)]
    y = np.arange(len(h))
    ax.hlines(y, h.mean_2019, h.mean_later, color="#c9c8c3", lw=1.2, zorder=1)
    ax.scatter(h.mean_2019, y, s=16, color=COLORS["period"][A], zorder=3, label=A, edgecolor="white", linewidth=.5)
    ax.scatter(h.mean_later, y, s=16, color=COLORS["period"][B], zorder=3, label=B, edgecolor="white", linewidth=.5)
    ax.scatter(h.all_mean, y, s=26, marker="|", color=INK, zorder=4, label="Whole period")
    ax.set_yticks(y, [f"{r} {o}" for r, o in zip(h["rank"], h.origin)], fontsize=SIZE["tick"])
    for lab in ax.get_yticklabels():
        if lab.get_text().split()[-1] in ("EWR", "HNL"):
            lab.set_fontweight("bold")
    ax.set_ylim(len(h) - .4, -.6)
    ax.set_xlabel(textwrap.fill(PCT, 30))
    ax.grid(axis="y", visible=False)
axs[0].set_ylabel(f"{LABEL['origin']}, ranked by whole-period mean")
axs[1].legend(loc="lower right", title="Mean share late", title_fontsize=SIZE["tick"], handletextpad=.3, fontsize=SIZE["tick"] - .5)
ax = axs[0]
r1, r74 = t.iloc[0], t.iloc[-1]
axs[0].set_title(f"Mean over each airport's {t.all_n.min()}-{t.all_n.max()} airport-days; ranks\n1-37 left, 38-74 right. {r1.origin} {r1.all_mean:.1f}%, {r74.origin} {r74.all_mean:.1f}%", fontsize=SIZE["tick"], color=MUTED, loc="left", fontweight="normal")
head(fig, f"{r1.origin}'s departures arrived late most often of 74 airports, and {r74.origin}'s least often", "", f"{SOURCE} {N:,} airport-days with an arrival result, 74 airports; 2019: {int(t.n_2019.sum()):,}, June 2021-July 2022: {int(t.n_later.sum()):,}.")
save(fig, "fig_05_airports")
show("05", t, {"x": "share_late x 100, mean over airport-days (numeric, continuous)", "y": "origin (categorical, unordered; placed in order of whole-period mean)",
               "color": "period (categorical, 2 values: 2019 blue, June 2021-July 2022 orange); black tick = whole period", "size": "none", "shape": "dot = a period's mean, tick = whole-period mean", "panel": "none"})

# ---- 6. day of week by traffic third ------------------------------------------------------
c["third"] = c.groupby(["origin", "period"]).flights_scheduled.transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False))
TH = list(COLORS["traffic"])
w = c[c.pct.notna()]
g = w.groupby(["third", "day_of_week"]).pct.agg(["count", "mean"]).reset_index()
g["third"] = g.third.map(dict(enumerate(TH)))
al = w.groupby("day_of_week").pct.agg(["count", "mean"]).reset_index().assign(third="All airport-days")
t6 = pd.concat([al, g])[["third", "day_of_week", "count", "mean"]]
t6.insert(2, "day", t6.day_of_week.map(lambda d: DAYS[d - 1]))
fig, (ax0, ax) = new_figure(figsize=(REPORT_WIDTH, 4.3), ncols=2, sharey=True)
x = np.arange(7)
SHORT = [d[:3] for d in DAYS]
ax0.plot(x, al["mean"], "-o", color=INK, lw=1.6)
for d in (5, 2):
    v = al.loc[al.day_of_week == d, "mean"].item()
    ax0.annotate(f"{v:.1f}%", (d - 1, v), xytext=(0, -13 if d == 2 else 7), textcoords="offset points", ha="center", fontsize=SIZE["tick"], color=INK, fontweight="bold")
ax0.set_title(f"All {N:,} airport-days\n(8,286 to 8,433 per day)", fontsize=SIZE["tick"], loc="left", fontweight="normal")
for th in TH:
    d = g[g.third == th].sort_values("day_of_week")
    ax.plot(x, d["mean"], "-o", color=COLORS["traffic"][th], label=th, ms=4)
sat = g[g.day_of_week == 6].set_index("third")["count"]
ax.annotate(f"{int(sat[TH[0]]):,} of {int(sat.sum()):,} Saturdays\nare in the fewest-flights third", (5, g[(g.day_of_week == 6) & (g.third == TH[0])]["mean"].item()),
            xytext=(-4, -16), textcoords="offset points", ha="right", va="top", fontsize=SIZE["tick"] - 1.5, color=MUTED)
ax.set_title("Split by thirds of each airport's own days,\nby scheduled departures", fontsize=SIZE["tick"], loc="left", fontweight="normal")
ax.legend(loc="upper left", fontsize=SIZE["tick"] - 1.5, handlelength=1.4)
for a_ in (ax0, ax):
    a_.set_xticks(x, SHORT, fontsize=SIZE["tick"] - .5)
    a_.set_xlabel(LABEL["day_of_week"])
ax0.set_ylabel(textwrap.fill(PCT, 36))
ax0.set_ylim(14.5, 25.5)
fr, tu = al.set_index("day_of_week").loc[[5, 2]].itertuples()
head(fig, f"Departures arrived late most on Fridays ({fr.mean:.1f}%) and least on Tuesdays ({tu.mean:.1f}%)", "", f"{SOURCE} {N:,} airport-days with an arrival result, 74 airports; in the right panel each point uses 833 to 6,329 airport-days (table fig_06).")
save(fig, "fig_06_day_of_week")
show("06", t6, {"x": "day_of_week (categorical, ordered Monday to Sunday)", "y": "share_late x 100, mean over airport-days (numeric, continuous)",
               "color": "third of the airport's own days by flights_scheduled (categorical, ordered, 3 values; light to dark purple); dashed black = all days", "size": "none", "shape": "dot marks each day", "panel": "two: left = all airport-days (the title), right = by traffic third"})

# ---- 7. year-month -----------------------------------------------------------------------
g = w.groupby(["period", "month"]).pct.agg(["count", "mean"]).reset_index()
g["rank_in_period"] = g.groupby("period")["mean"].rank(ascending=False).astype(int)
fig, ax = new_figure(figsize=(REPORT_WIDTH, 3.9))
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
for p in (A, B):
    d = g[g.period == p].sort_values("month")
    ax.plot(d.month, d["mean"], "-o", color=COLORS["period"][p], label=p)
    for m_, off in ((6, 7), (9, -13)):
        v = d.loc[d.month == m_, "mean"].item()
        ax.annotate(f"{v:.1f}", (m_, v), xytext=(10 if p == B else -10, off), textcoords="offset points", ha="center", fontsize=SIZE["tick"] - .5, color=COLORS["period"][p], fontweight="bold")
assert all(g[g.month == 6].rank_in_period == 1) and all(g[g.month == 9].rank_in_period == 12)
ax.set_xticks(range(1, 13), MON)
ax.set_xlabel(LABEL["month"])
ax.set_ylabel(textwrap.fill(PCT, 36))
ax.set_ylim(11, 26.5)
ax.legend(loc="lower left", title="Period", title_fontsize=SIZE["tick"])
ax.set_title("Mean share late by calendar month. In June 2021-July 2022, June and July average two years\n(2021 and 2022); the other months one.", fontsize=SIZE["tick"], color=MUTED, loc="left", fontweight="normal")
head(fig, "June was the latest month and September the least late, in both periods", "", f"{SOURCE} {N:,} airport-days with an arrival result, 74 airports; each point uses {g['count'].min():,} to {g['count'].max():,} airport-days (table fig_07).")
save(fig, "fig_07_months")
show("07", g, {"x": "month (categorical, ordered January to December)", "y": "share_late x 100, mean over airport-days (numeric, continuous)",
               "color": "period (categorical, 2 values; overlaid)", "size": "none", "shape": "dot marks each month", "panel": "none"})

# ---- 10. two periods ----------------------------------------------------------------------
t10 = t[["origin", "n_2019", "mean_2019", "n_later", "mean_later"]].copy()
t10["flights_scheduled_mean"] = t10.origin.map(c.groupby("origin").flights_scheduled.mean())
t10["change"] = t10.mean_later - t10.mean_2019
up = int((t10.change > 0).sum())
r = np.corrcoef(t10.mean_2019, t10.mean_later)[0, 1]
fig, ax = new_figure(figsize=(REPORT_WIDTH, 5.4))
lo, hi = 10, 33
ax.plot([lo, hi], [lo, hi], color=MUTED, lw=1, ls=(0, (4, 3)))
ax.text(31.3, 30.0, "Same in\nboth periods", fontsize=SIZE["tick"] - 1, color=MUTED, ha="center", va="top")
sz = 8 + 140 * t10.flights_scheduled_mean / t10.flights_scheduled_mean.max()
col = np.where(t10.change > 0, COLORS["period"][B], COLORS["period"][A])
ax.scatter(t10.mean_2019, t10.mean_later, s=sz, color=col, alpha=.8, edgecolor="white", linewidth=.6, zorder=3)
for o, dx, dy in (("DAL", 6, 2), ("BWI", 6, -2), ("HOU", -7, 0), ("SFO", 6, -2), ("EWR", -6, 5), ("HNL", 6, 0), ("ATL", -9, 2), ("ORD", 6, -4)):
    d = t10[t10.origin == o].iloc[0]
    ax.annotate(o, (d.mean_2019, d.mean_later), xytext=(dx, dy), textcoords="offset points", ha="left" if dx > 0 else ("right" if dx < 0 else "center"), fontsize=SIZE["tick"], color=INK)
ax.set_xlim(lo, hi)
ax.set_ylim(lo, hi)
ax.set_aspect("equal")
ax.set_xlabel(f"2019: {PCT.lower()}", fontsize=SIZE["label"] - 1)
ax.set_ylabel(textwrap.fill(f"June 2021-July 2022: {PCT.lower()}", 44))
ks = [100, 400, 900]
leg = ax.legend([plt.scatter([], [], s=8 + 140 * k / t10.flights_scheduled_mean.max(), color=MUTED, alpha=.75) for k in ks], [f"{k}" for k in ks],
          title=f"{LABEL['flights_scheduled']}\n(mean per day)", title_fontsize=SIZE["tick"], loc="lower right", labelspacing=1.1, borderpad=.8)
ax.add_artist(leg)
ax.legend([Line2D([], [], ls="", marker="o", ms=7, color=COLORS["period"][B]), Line2D([], [], ls="", marker="o", ms=7, color=COLORS["period"][A])],
          [f"Higher later ({up})", f"Higher in 2019 ({74 - up})"], loc="upper left", fontsize=SIZE["tick"] - .5, handletextpad=.2)
ax.set_title(f"One dot per airport; above the dashed line = later in June 2021-July 2022.\nCorrelation of the two periods {r:.2f} (74 airports).", fontsize=SIZE["tick"], color=MUTED, loc="left", fontweight="normal")
head(fig, f"{up} of 74 airports had a higher share arriving late after June 2021 than in 2019", "", f"{SOURCE} 74 airports; each dot averages 363-365 airport-days in 2019 and 425-426 in June 2021-July 2022 ({N:,} airport-days in all).")
save(fig, "fig_10_two_periods")
show("10", t10, {"x": "share_late x 100, airport mean in 2019 (numeric, continuous)", "y": "share_late x 100, airport mean in June 2021-July 2022 (numeric, continuous)",
                "color": "whether the later period is higher (categorical, 2 values; orange = higher after June 2021, blue = higher in 2019)", "size": "flights_scheduled, airport mean per day (numeric, continuous)", "shape": "none", "panel": "none; labels name 8 airports"})

# ---- 4. the two outcomes ---------------------------------------------------------------------
w4 = c.dropna(subset=["share_late", "mean_delay"])
r4 = w4.share_late.corr(w4.mean_delay)
band = (w4.pct.round(9) // 10).clip(upper=9).astype(int)
t4 = w4.groupby(band).mean_delay.agg(["count", "mean", "median"]).reset_index().rename(columns={"pct": "band"})
t4["band_mid"] = t4.band * 10 + 5
t4["band"] = [f"{b * 10} to under {b * 10 + 10}" if b < 9 else "90 to 100" for b in t4.band]
fig, ax = new_figure(figsize=(REPORT_WIDTH, 4.6))
hb = ax.hexbin(w4.pct, w4.mean_delay, gridsize=(60, 40), bins="log", cmap=cmap("sequential"), mincnt=1, linewidths=0.2, edgecolors="white")
ax.plot(t4.band_mid, t4["mean"], "-o", color=COLORS["bad_day"]["Bad day (30% or more late)"], lw=1.6, ms=4, label="Mean delay in each 10-point band", zorder=4)
ax.axhline(0, color=MUTED, lw=.8)
ax.set_xlabel(PCT)
ax.set_ylabel(textwrap.fill(f"{LABEL['mean_delay']}", 34))
ax.set_xlim(0, 100)
ax.legend(loc="upper left")
cb = fig.colorbar(hb, ax=ax, pad=.01, shrink=.85)
cb.set_label("Airport-days in each hexagon", fontsize=SIZE["tick"])
cb.set_ticks([1, 10, 100, 1000], labels=["1", "10", "100", "1,000"])
cb.outline.set_visible(False)
ax.set_title(f"Each hexagon counts airport-days (darker = more). Correlation {r4:.2f}; both measures come from the same\nflights, so part of the link is built in. The 90-100% band holds only {int(t4['count'].iloc[-1])} airport-days.", fontsize=SIZE["tick"], color=MUTED, loc="left", fontweight="normal")
head(fig, "Average arrival delay rises with the share of departures arriving late", "", f"{SOURCE} {len(w4):,} airport-days with an arrival result, 74 airports.")
save(fig, "fig_04_two_outcomes")
show("04", t4, {"x": "share_late x 100 (numeric, continuous)", "y": "mean_delay, minutes (numeric, continuous)", "color": "number of airport-days in each hexagon (numeric count, one-hue scale, log steps); red line = band means",
               "size": "none", "shape": "hexagon = a bin of airport-days; dot = band mean", "panel": "none"})

# ---- 12. correlation matrix ------------------------------------------------------------------
CAL = ["year", "month", "day_of_week"]  # categories stored as numbers; left out of the figure (still in table 12c)
COUNTS = ["flights_cancelled", "flights_diverted", "flights_with_result"]  # counts that repeat scheduled departures; left out so text fits a slide (still in table 12c)
V = [v for v in c.columns if v in LABEL and pd.api.types.is_numeric_dtype(c[v]) and v not in CAL + COUNTS]
assert len(V) == 9, V
m = c[V].astype(float)
r12 = m.corr()
ok = m.notna().astype(int)
n12 = ok.T @ ok
fig, ax = new_figure(figsize=(REPORT_WIDTH, 7.0))
low = np.tril(np.ones_like(r12, dtype=bool))
im = ax.imshow(np.where(low, r12.values, np.nan), cmap=cmap("diverging"), vmin=-1, vmax=1)
names = [textwrap.fill(LABEL[v], 24) for v in V]
ax.set_xticks(range(len(V)), names, rotation=90, fontsize=SIZE["tick"])
ax.set_yticks(range(len(V)), names, fontsize=SIZE["tick"])
ax.grid(False)
ax.spines[:].set_visible(False)
ax.tick_params(length=0)
for i in range(len(V)):
    for j in range(i + 1):
        x = round(r12.values[i, j], 2) + 0.0
        ax.text(j, i, f"{x:.2f}", ha="center", va="center", fontsize=SIZE["tick"], color="white" if abs(x) > .7 else INK)
for v in ("share_late_7d_lag2", "flights_scheduled"):
    i, j = V.index(v), V.index("share_late")
    a, b = max(i, j), min(i, j)
    ax.add_patch(plt.Rectangle((b - .5, a - .5), 1, 1, fill=False, ec=INK, lw=1.4))
cb = fig.colorbar(im, ax=ax, shrink=.45, pad=.01, ticks=[-1, -.5, 0, .5, 1])
cb.set_label("Correlation (red negative, gray 0, blue positive)", fontsize=SIZE["tick"] - 1)
cb.outline.set_visible(False)
a7, s7 = r12.loc["share_late_7d_lag2", "share_late"], r12.loc["flights_scheduled", "share_late"]
ax.set_title(f"Lower half of the matrix of {len(V)} numeric variables. Boxed: share late with the 7-day history ({a7:.2f},\n{int(n12.loc['share_late_7d_lag2', 'share_late']):,} airport-days) and with scheduled departures ({s7:.2f}, {int(n12.loc['flights_scheduled', 'share_late']):,}). Left out, all in table 12c:\nyear, month and day of week (categories; see figures 6 and 7) and the cancelled, diverted and\nwith-result counts (they repeat scheduled departures).", fontsize=SIZE["tick"] - .5, color=MUTED, loc="left", fontweight="normal")
head(fig, "An airport's recent delays track its lateness more closely than its traffic does", "",
     f"{SOURCE} {len(c):,} airport-days, 74 airports; each pair uses the {int(n12.values.min()):,} to {int(n12.values.max()):,} rows where both values are present.")
save(fig, "fig_12_correlations")
pairs = [(LABEL[a], LABEL[b], r12.loc[a, b], int(n12.loc[a, b])) for i, a in enumerate(V) for b in V[:i]]
show("12", pd.DataFrame(pairs, columns=["Variable", "With", "Correlation", "Airport-days"]).sort_values("Correlation", key=abs, ascending=False),
     {"x": "variable (categorical, in the table's column order)", "y": "variable (same order)", "color": "correlation (numeric, -1 to 1, diverging scale centred on 0)", "size": "none", "shape": "none", "panel": "none; values printed in each cell"})
