"""Step 16: regression model (Prompt 8.2). Ordinary least squares of share_late on the six predictors
the analyst chose on 2026-12-17 (documentation/model_plan.md), fitted on every row of
data/processed/airport_days.parquet that has the target and all predictors. No split, no selection,
no transformation. Day of week and month enter as categories (baseline Monday and January).

Writes:
  output/tables/model_regression_estimates.csv   estimate, standard error, t, p for every term
  output/tables/model_regression_fit.csv         R-squared, RMSE, rows used and left out
  output/tables/model_regression_examples.csv    three rows worked out step by step (seed 314)
  output/figures/fig_m1_predicted_actual.png/.pdf
  output/figures/fig_m1_errors.png/.pdf
Changes no data. Run: python3 scripts/16_model_regression.py
"""
import textwrap
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from figure_style import INK, MUTED, REPORT_WIDTH, SIZE, cmap, finish, new_figure, report_size, save

ROOT = Path(__file__).resolve().parent.parent
TABLES = ROOT / "output" / "tables"
report_size()
SOURCE = "Source: U.S. Bureau of Transportation Statistics on-time data, Kaggle copy by R. Mulla (CC0); data/processed/airport_days.parquet."
book = (ROOT / "documentation" / "codebook.md").read_text().split("## Flight table")[0]
LABEL = {r[0]: r[1] for r in ([x.strip() for x in l.strip("|").split(" | ")] for l in book.split("\n") if l.startswith("| ")) if len(r) > 2}

TARGET = "share_late"
NUMERIC = ["share_late_7d_lag2", "share_late_lag2", "mean_delay_lag2", "flights_scheduled"]
CATEGORICAL = {"day_of_week": (1, ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]),
               "month": (1, ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"])}

d = pd.read_parquet(ROOT / "data" / "processed" / "airport_days.parquet")
n_all = len(d)

# ---- rows left out, counted variable by variable in this order --------------------------------
keep = pd.Series(True, index=d.index)
left_out = []
for v in [TARGET] + NUMERIC + list(CATEGORICAL):
    miss = keep & d[v].isna()
    left_out.append((v, int(miss.sum())))
    keep &= ~d[v].isna()
m = d[keep].reset_index(drop=True)
n = len(m)
assert n + sum(k for _, k in left_out) == n_all

# ---- design matrix ---------------------------------------------------------------------------
cols, names, labels = [np.ones(n)], ["const"], ["Intercept"]
for v in NUMERIC:
    cols.append(m[v].to_numpy(float)); names.append(v); labels.append(LABEL[v])
for v, (base, cats) in CATEGORICAL.items():
    for k, cat in enumerate(cats, start=1):
        if k == base:
            continue
        cols.append((m[v] == k).to_numpy(float)); names.append(f"{v}={k}"); labels.append(f"{LABEL[v]}: {cat} (vs {cats[base - 1]})")
X = np.column_stack(cols)
y = m[TARGET].to_numpy(float)

# ---- ordinary least squares ------------------------------------------------------------------
b, *_ = np.linalg.lstsq(X, y, rcond=None)
pred = X @ b
err = y - pred
p = X.shape[1]
sse = float(err @ err)
r2 = 1 - sse / float(((y - y.mean()) ** 2).sum())
rmse = np.sqrt(sse / n)
s2 = sse / (n - p)
se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * s2)
t = b / se
pval = 2 * stats.t.sf(np.abs(t), n - p)

est = pd.DataFrame({"term": names, "label": labels, "estimate": b, "std_error": se, "t": t, "p_value": pval})
est.to_csv(TABLES / "model_regression_estimates.csv", index=False, float_format="%.10g")
fit = pd.DataFrame([("rows in the table", n_all), ("rows used", n)] + [(f"left out: {v} missing", k) for v, k in left_out] +
                   [("columns in the model (with intercept)", p), ("R-squared", r2), ("RMSE (proportion)", rmse), ("RMSE (percentage points)", rmse * 100),
                    ("mean of share_late (proportion)", y.mean())], columns=["item", "value"])
fit.to_csv(TABLES / "model_regression_fit.csv", index=False, float_format="%.10g")

print(f"Rows used {n:,} of {n_all:,}; left out: " + ", ".join(f"{v} {k}" for v, k in left_out if k))
print(f"R-squared {r2:.4f}; RMSE {rmse:.4f} (proportion) = {rmse * 100:.2f} percentage points")
print(est.round(8).to_string(index=False))
print("\nFitted equation:\n" + LABEL[TARGET] + " (predicted, proportion) =\n  " +
      "\n  ".join(f"{'+' if v >= 0 else '-'} {abs(v):.8f}" + ("" if nm == "const" else f" x [{lb}]") for v, nm, lb in zip(b, names, labels)))

# ---- figures ---------------------------------------------------------------------------------
def head(fig, title, caption):
    fig.suptitle(title, x=0.01, ha="left", fontsize=SIZE["title"], fontweight="bold")
    finish(fig, textwrap.fill(caption, 128, break_on_hyphens=False))

cap = f"{SOURCE} {n:,} airport-days used ({n_all - n} left out for missing values). Ordinary least squares, all rows; R-squared {r2:.3f}, RMSE {rmse * 100:.2f} points."
fig, ax = new_figure(figsize=(REPORT_WIDTH, 5.2))
hb = ax.hexbin(pred * 100, y * 100, gridsize=(55, 55), bins="log", cmap=cmap("sequential"), mincnt=1, linewidths=0.2, edgecolors="white", extent=(0, 100, 0, 100))
ax.plot([0, 100], [0, 100], color=INK, lw=1, ls=(0, (4, 3)))
ax.text(59, 61.5, "Predicted = actual", ha="right", va="bottom", fontsize=SIZE["tick"] - 1, color=MUTED)
ax.set_xlim(0, 60); ax.set_ylim(0, 100)
ax.set_xlabel(f"Predicted {LABEL[TARGET].lower()} (%)")
ax.set_ylabel(textwrap.fill(f"Actual {LABEL[TARGET].lower()} (%)", 34))
cb = fig.colorbar(hb, ax=ax, pad=.01, shrink=.85)
cb.set_label("Airport-days in each hexagon", fontsize=SIZE["tick"]); cb.set_ticks([k for k in (1, 10, 100, 1000) if k <= hb.get_array().max()], labels=[f"{k:,}" for k in (1, 10, 100, 1000) if k <= hb.get_array().max()]); cb.outline.set_visible(False)
ax.set_title(f"Each hexagon counts airport-days (darker = more); dashed line = predicted equals actual. Predictions run\nfrom {pred.min() * 100:.1f}% to {pred.max() * 100:.1f}%, actual values from {y.min() * 100:.1f}% to {y.max() * 100:.1f}%.",
             fontsize=SIZE["tick"] - .5, color=MUTED, loc="left", fontweight="normal")
head(fig, "Regression model: predicted against actual share arriving late", cap)
save(fig, "fig_m1_predicted_actual")

fig, ax = new_figure(figsize=(REPORT_WIDTH, 4.4))
hb = ax.hexbin(pred * 100, err * 100, gridsize=(55, 40), bins="log", cmap=cmap("sequential"), mincnt=1, linewidths=0.2, edgecolors="white")
ax.axhline(0, color=INK, lw=1, ls=(0, (4, 3)))
ax.set_xlabel(f"Predicted {LABEL[TARGET].lower()} (%)")
ax.set_ylabel(textwrap.fill("Prediction error: actual minus predicted (percentage points)", 34))
cb = fig.colorbar(hb, ax=ax, pad=.01, shrink=.85)
cb.set_label("Airport-days in each hexagon", fontsize=SIZE["tick"]); cb.set_ticks([k for k in (1, 10, 100, 1000) if k <= hb.get_array().max()], labels=[f"{k:,}" for k in (1, 10, 100, 1000) if k <= hb.get_array().max()]); cb.outline.set_visible(False)
ax.set_title(f"Above the dashed line = the day was later than predicted. Errors run from {err.min() * 100:.1f} to {err.max() * 100:.1f} points.",
             fontsize=SIZE["tick"] - .5, color=MUTED, loc="left", fontweight="normal")
head(fig, "Regression model: prediction errors against predicted values", cap)
save(fig, "fig_m1_errors")

# ---- three rows worked out step by step ------------------------------------------------------
rng = np.random.default_rng(314)
pick = rng.choice(n, 3, replace=False)
rows = []
for i in pick:
    r = m.iloc[i]
    print(f"\n--- {r.origin} {r.flight_date:%Y-%m-%d} ({LABEL['day_of_week']} {r.day_of_week}, {LABEL['month']} {r.month}) ---")
    total = 0.0
    for j, nm in enumerate(names):
        x = X[i, j]
        if nm.startswith(("day_of_week=", "month=")) and x == 0:
            continue
        part = b[j] * x
        total += part
        print(f"  {labels[j]:<75s} {b[j]: .8f} x {x:<10.6g} = {part: .6f}")
        rows.append({"origin": r.origin, "flight_date": f"{r.flight_date:%Y-%m-%d}", "term": labels[j], "estimate": b[j], "value": x, "product": part})
    print(f"  {'Predicted':<75s} {total: .6f}  ({total * 100:.2f}%)\n  {'Actual':<75s} {r[TARGET]: .6f}  ({r[TARGET] * 100:.2f}%)\n  Error (actual - predicted) {r[TARGET] - total: .6f}")
    assert abs(total - pred[i]) < 1e-12
    rows.append({"origin": r.origin, "flight_date": f"{r.flight_date:%Y-%m-%d}", "term": "Predicted (sum)", "product": total})
    rows.append({"origin": r.origin, "flight_date": f"{r.flight_date:%Y-%m-%d}", "term": "Actual", "product": r[TARGET]})
pd.DataFrame(rows).to_csv(TABLES / "model_regression_examples.csv", index=False, float_format="%.10g")
