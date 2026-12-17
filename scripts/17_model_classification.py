"""Step 17: classification model (Prompt 8.3). A linear probability model: ordinary least squares of the
0/1 target bad_day on the same six predictors as the regression model (documentation/model_plan.md),
fitted on every row of data/processed/airport_days.parquet with the target and all predictors.
No split, no selection, no transformation; predicted probabilities are not trimmed, rounded or capped.
Day of week and month enter as categories (baseline Monday and January). Cutoff for a predicted yes: 0.5.

The target is rebuilt here from share_late (1 if 0.30 or more, 0 if under, missing if share_late is
missing) and checked against the stored bad_day column; its coding is recorded in documentation/codebook.md.

Writes:
  output/tables/model_classification_estimates.csv
  output/tables/model_classification_fit.csv
  output/tables/model_classification_confusion.csv
  output/figures/fig_m2_probability.png/.pdf
Changes no data. Run: python3 scripts/17_model_classification.py
"""
import textwrap
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from figure_style import COLORS, INK, MUTED, REPORT_WIDTH, SIZE, finish, new_figure, report_size, save

ROOT = Path(__file__).resolve().parent.parent
TABLES = ROOT / "output" / "tables"
report_size()
SOURCE = "Source: U.S. Bureau of Transportation Statistics on-time data, Kaggle copy by R. Mulla (CC0); data/processed/airport_days.parquet."
book = (ROOT / "documentation" / "codebook.md").read_text().split("## Flight table")[0]
LABEL = {r[0]: r[1] for r in ([x.strip() for x in l.strip("|").split(" | ")] for l in book.split("\n") if l.startswith("| ")) if len(r) > 2}
assert "Coded 1 = bad day (share_late 0.30 or more), 0 = not a bad day" in book  # coding is recorded in the codebook

TARGET = "bad_day"
CUTOFF = 0.5
NUMERIC = ["share_late_7d_lag2", "share_late_lag2", "mean_delay_lag2", "flights_scheduled"]
CATEGORICAL = {"day_of_week": (1, ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]),
               "month": (1, ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"])}

d = pd.read_parquet(ROOT / "data" / "processed" / "airport_days.parquet")
n_all = len(d)

# ---- the 0/1 target, rebuilt from share_late and checked against the stored column ------------
rebuilt = (d.share_late >= 0.30).astype("Int8").where(d.share_late.notna())
assert ((rebuilt == d[TARGET]) | (rebuilt.isna() & d[TARGET].isna())).all()
d["target"] = rebuilt

# ---- rows left out, counted variable by variable in this order --------------------------------
keep = pd.Series(True, index=d.index)
left_out = []
for v in ["target"] + NUMERIC + list(CATEGORICAL):
    miss = keep & d[v].isna()
    left_out.append((TARGET if v == "target" else v, int(miss.sum())))
    keep &= ~d[v].isna()
m = d[keep].reset_index(drop=True)
n = len(m)

# ---- design matrix and ordinary least squares --------------------------------------------------
cols, names, labels = [np.ones(n)], ["const"], ["Intercept"]
for v in NUMERIC:
    cols.append(m[v].to_numpy(float)); names.append(v); labels.append(LABEL[v])
for v, (base, cats) in CATEGORICAL.items():
    for k, cat in enumerate(cats, start=1):
        if k != base:
            cols.append((m[v] == k).to_numpy(float)); names.append(f"{v}={k}"); labels.append(f"{LABEL[v]}: {cat} (vs {cats[base - 1]})")
X = np.column_stack(cols)
y = m["target"].to_numpy(float)
b, *_ = np.linalg.lstsq(X, y, rcond=None)
prob = X @ b
err = y - prob
p = X.shape[1]
sse = float(err @ err)
r2 = 1 - sse / float(((y - y.mean()) ** 2).sum())
se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * sse / (n - p))
t = b / se
pd.DataFrame({"term": names, "label": labels, "estimate": b, "std_error": se, "t": t, "p_value": 2 * stats.t.sf(np.abs(t), n - p)}).to_csv(
    TABLES / "model_classification_estimates.csv", index=False, float_format="%.10g")

# ---- probabilities, classification table -------------------------------------------------------
below, above = int((prob < 0).sum()), int((prob > 1).sum())
pred_yes = prob >= CUTOFF
tab = pd.crosstab(pd.Series(np.where(pred_yes, "Predicted yes (0.5 or more)", "Predicted no (under 0.5)"), name="predicted"),
                  pd.Series(np.where(y == 1, "Actual yes (bad day)", "Actual no"), name="actual"))
tab = tab.reindex(index=["Predicted yes (0.5 or more)", "Predicted no (under 0.5)"], columns=["Actual yes (bad day)", "Actual no"], fill_value=0)
correct = int((pred_yes == (y == 1)).sum())
yes_n = int(y.sum())
common = max(yes_n, n - yes_n)
tab.to_csv(TABLES / "model_classification_confusion.csv")
fit = pd.DataFrame([("rows in the table", n_all), ("rows used", n)] + [(f"left out: {v} missing", k) for v, k in left_out] +
                   [("columns in the model (with intercept)", p), ("R-squared", r2), ("smallest predicted probability", prob.min()), ("largest predicted probability", prob.max()),
                    ("predictions below 0", below), ("predictions below 0 (share)", below / n), ("predictions above 1", above), ("predictions above 1 (share)", above / n),
                    ("cutoff", CUTOFF), ("classified correctly", correct), ("classified correctly (share)", correct / n),
                    ("always guessing the more common category (no): correct", common), ("always guessing the more common category (share)", common / n),
                    ("actual yes rows", yes_n), ("share of yes rows", y.mean()), ("average predicted probability", prob.mean())], columns=["item", "value"])
fit.to_csv(TABLES / "model_classification_fit.csv", index=False, float_format="%.10g")

print(f"Rows used {n:,} of {n_all:,}; left out: " + ", ".join(f"{v} {k}" for v, k in left_out if k))
print(f"R-squared {r2:.4f}")
print(f"Predicted probability: smallest {prob.min():.6f}, largest {prob.max():.6f}; below 0: {below:,} ({below / n:.2%}); above 1: {above:,} ({above / n:.2%})")
print(f"\n{tab.to_string()}\n")
print(f"Classified correctly: {correct:,} of {n:,} ({correct / n:.2%}); always guessing 'no': {common:,} of {n:,} ({common / n:.2%})")
print(f"Share of yes rows {y.mean():.10f} ({yes_n:,} of {n:,}); average predicted probability {prob.mean():.10f}")
print("\nFitted equation:\nProbability of a bad day (predicted) =\n  " +
      "\n  ".join(f"{'+' if v >= 0 else '-'} {abs(v):.8f}" + ("" if nm == "const" else f" x [{lb}]") for v, nm, lb in zip(b, names, labels)))

# ---- figure: predicted probability for the actual yes and no rows -----------------------------
YES, NO = COLORS["bad_day"]["Bad day (30% or more late)"], COLORS["bad_day"]["Not a bad day"]
fig, axs = new_figure(figsize=(REPORT_WIDTH, 4.8), nrows=2, sharex=True)
bins = np.arange(np.floor(prob.min() * 50) / 50, prob.max() + .02, .02)
for ax, val, col, name in ((axs[0], 1, YES, f"Actual bad days ({yes_n:,} airport-days)"), (axs[1], 0, NO, f"Actual other days ({n - yes_n:,} airport-days)")):
    sel = prob[y == val]
    ax.hist(sel, bins=bins, color=col, edgecolor="white", linewidth=.4)
    ax.axvline(CUTOFF, color=INK, lw=1, ls=(0, (4, 3)))
    ax.axvline(0, color=MUTED, lw=.8)
    k = int((sel >= CUTOFF).sum())
    ax.set_title(f"{name}: {k:,} ({k / len(sel):.1%}) at 0.5 or more", fontsize=SIZE["tick"], loc="left", fontweight="normal", color=col if val else INK)
    ax.set_ylabel("Airport-days")
axs[0].text(CUTOFF + .01, axs[0].get_ylim()[1] * .9, "Cutoff 0.5", fontsize=SIZE["tick"] - 1, color=MUTED, va="top")
axs[1].set_xlabel("Predicted probability of a bad day (linear probability model)")
fig.suptitle("Classification model: predicted probability for actual bad days and other days", x=0.01, ha="left", fontsize=SIZE["title"], fontweight="bold")
finish(fig, textwrap.fill(f"{SOURCE} {n:,} airport-days used ({n_all - n} left out for missing values). Ordinary least squares on the 0/1 target, all rows; "
                          f"probabilities run from {prob.min():.3f} to {prob.max():.3f} and are not capped. Bins are 0.02 wide.", 128, break_on_hyphens=False))
save(fig, "fig_m2_probability")
