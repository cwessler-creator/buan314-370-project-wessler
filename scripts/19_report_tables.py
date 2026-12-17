"""Step 19: build the generated parts of the static report (report/static). Changes no data.

Every number in the report's tables, equations and figure captions comes from a file written by an earlier
script, so no number is typed by hand. Writes:
  report/static/generated/numbers.tex       one LaTeX command per number, for use in the text (e.g. \\nAirportDays)
  report/static/generated/tab_*.tex         the report tables, built from output/tables
  report/static/generated/eq_*.tex          the two fitted equations, from the estimate tables
  report/static/generated/statements.tex    the three problem statements, copied from documentation/proposal.md
  report/static/generated/captions.tex      figure captions (what is plotted and the counts behind it)
  report/static/generated/app_codebook.tex  Appendix A, from documentation/codebook.md
  report/static/generated/app_wrangling.tex Appendix B, from documentation/wrangling_log.md
  report/static/figures/*.pdf               copies of the figures the report uses, from output/figures

Run: python3 scripts/19_report_tables.py
"""
import re
import shutil
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
T = ROOT / "output" / "tables"
OUT = ROOT / "report" / "static"
GEN = OUT / "generated"
FIG = OUT / "figures"
GEN.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)

FIGURES = ["fig_04_two_outcomes", "fig_05_airports", "fig_06_day_of_week", "fig_07_months", "fig_10_two_periods",
           "fig_12_correlations", "fig_m1_predicted_actual", "fig_m1_errors", "fig_m2_probability"]


def tex(s):
    """Escape text for LaTeX."""
    s = str(s)
    for a, b in [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"),
                 ("{", r"\{"), ("}", r"\}"), ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}")]:
        s = s.replace(a, b)
    s = s.replace("`", "").replace(">=", r"$\geq$").replace("<=", r"$\leq$")
    return s


def n(x):
    return f"{int(round(float(x))):,}"


def pct(x, d=1):
    return f"{100 * float(x):.{d}f}"


def est(x):
    """An estimate, with enough decimals to show it (small slopes get more)."""
    x = float(x)
    d = 8 if abs(x) < 0.001 else 6
    return f"{x:.{d}f}".replace("-", "$-$")


def write(name, text):
    (GEN / name).write_text(text)


# ---------------------------------------------------------------- inputs
reg = pd.read_csv(T / "model_regression_estimates.csv")
cls = pd.read_csv(T / "model_classification_estimates.csv")
regfit = pd.read_csv(T / "model_regression_fit.csv").set_index("item")["value"]
clsfit = pd.read_csv(T / "model_classification_fit.csv").set_index("item")["value"]
conf = pd.read_csv(T / "model_classification_confusion.csv")
scen = pd.read_csv(T / "model_scenarios.csv")
acct = pd.read_csv(T / "09_cleaning_accounting.csv", dtype=str, keep_default_na=False)
f05, f06, f07, f10, f04, f12 = (pd.read_csv(T / f"fig_{k}.csv") for k in ["05", "06", "07", "10", "04", "12"])
table = pd.read_parquet(ROOT / "data" / "processed" / "airport_days.parquet")

# ---------------------------------------------------------------- numbers for the text
has = table["share_late"].notna()
nums = {
    "nAirportDays": n(len(table)),
    "nAirportDaysOutcome": n(has.sum()),
    "nAirports": n(table["origin"].nunique()),
    "nBadDay": n(table["bad_day"].sum()),
    "pctBadDay": pct(table["bad_day"].sum() / has.sum()),
    "meanShareLatePct": pct(table.loc[has, "share_late"].mean()),
    "nUsed": n(regfit["rows used"]),
    "nLeftOut": n(float(regfit["rows in the table"]) - float(regfit["rows used"])),
    "nLeftOutTarget": n(regfit["left out: share_late missing"]),
    "nLeftOutHistory": n(regfit["left out: share_late_7d_lag2 missing"]),
    "rsqReg": f"{float(regfit['R-squared']):.3f}",
    "rmseRegPts": f"{float(regfit['RMSE (percentage points)']):.2f}",
    "rsqCls": f"{float(clsfit['R-squared']):.3f}",
    "minProb": f"{float(clsfit['smallest predicted probability']):.3f}".replace("-", "$-$"),
    "maxProb": f"{float(clsfit['largest predicted probability']):.3f}",
    "nBelowZero": n(clsfit["predictions below 0"]),
    "pctBelowZero": pct(clsfit["predictions below 0 (share)"], 2),
    "nAboveOne": n(clsfit["predictions above 1"]),
    "nCorrect": n(clsfit["classified correctly"]),
    "pctCorrect": pct(clsfit["classified correctly (share)"], 2),
    "nAlwaysNo": n(clsfit["always guessing the more common category (no): correct"]),
    "pctAlwaysNo": pct(clsfit["always guessing the more common category (share)"], 2),
    "cutoff": f"{float(clsfit['cutoff']):.1f}",
}
# flights in the raw files and in the processed file, from the cleaning accounting rows
flat = pd.read_csv(T / "09_cleaning_accounting.csv", header=None, dtype=str, keep_default_na=False)
for label, key in [("Flights in the raw files", "nFlightsRaw"), ("Flights in the processed file", "nFlightsKept"),
                   ("Airport-day rows after grouping", "nAirportDaysAll")]:
    nums[key] = n(flat.loc[flat[1] == label, 2].iloc[0])
nums["dateFirst"] = str(table["flight_date"].min())[:10]
nums["dateLast"] = str(table["flight_date"].max())[:10]
write("numbers.tex", "% Generated by scripts/19_report_tables.py. Do not edit; re-run the script.\n" +
      "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in nums.items()))

# ---------------------------------------------------------------- problem statements (verbatim from the proposal)
stmts = {}
for line in (ROOT / "documentation" / "proposal.md").read_text().splitlines():
    if line.startswith(("| Descriptive |", "| Predictive |", "| Prescriptive |")) and line.count("|") > 6:
        c = [x.strip() for x in line.split("|")[1:-1]]
        stmts[c[0]] = c[-1]
assert set(stmts) == {"Descriptive", "Predictive", "Prescriptive"}
write("statements.tex", "% Generated from documentation/proposal.md by scripts/19_report_tables.py.\n" +
      "".join(f"\\paragraph{{{k}.}} {tex(v)}\n\n" for k, v in stmts.items()))
for k, v in stmts.items():
    write(f"statement_{k.lower()}.tex", tex(v) + "\n")

# ---------------------------------------------------------------- key variables (Section 2), from the codebook
cb = (ROOT / "documentation" / "codebook.md").read_text()
analysis = cb.split("## Analysis table")[1].split("## Flight table")[0]
rows = [[c.strip() for c in l.split("|")[1:-1]] for l in analysis.splitlines() if l.startswith("| ") and not l.startswith("| Name")]
cbt = pd.DataFrame(rows, columns=[c.strip() for c in [l for l in analysis.splitlines() if l.startswith("| Name")][0].split("|")[1:-1]])
key = ["share_late", "bad_day", "share_late_7d_lag2", "share_late_lag2", "mean_delay_lag2", "flights_scheduled",
       "day_of_week", "month"]
role = {"share_late": "Regression target", "bad_day": "Classification target", "day_of_week": "Predictor (category)",
        "month": "Predictor (category)"}


def rng(r):
    v = r["Allowed values or range (observed)"]
    m = re.match(r"^(-?[\d.]+) to (-?[\d.]+)$", v)
    if m and ("." in m.group(1) or "." in m.group(2)):
        return f"{float(m.group(1)):.2f} to {float(m.group(2)):.2f}".replace("-", "$-$")
    return tex(v)


body = "".join(f"\\texttt{{{tex(r['Name'])}}} & {tex(r['Label'])} & {role.get(r['Name'], 'Predictor')} & {tex(r['Units'].replace(' (times 100 for %)', ''))} & {rng(r)} & {tex(r['Missing (count)'])} \\tabularnewline\n"
               for _, r in cbt.set_index("Name", drop=False).loc[key].iterrows())
write("tab_variables.tex", "\\begin{tabular}{@{}>{\\raggedright}p{3.2cm}>{\\raggedright}p{3.9cm}>{\\raggedright}p{2.1cm}>{\\raggedright}p{1.6cm}>{\\raggedright}p{2.5cm}r@{}}\n\\toprule\n"
      "Variable & Meaning & Role & Units & Range (observed) & Missing \\\\\n\\midrule\n" + body + "\\bottomrule\n\\end{tabular}\n")

# ---------------------------------------------------------------- cleaning steps that change rows (Section 3)
steps = acct[acct["step"].str.fullmatch(r"\d+") & (acct["rows_before"] != acct["rows_after"])]
body = "".join(f"{s.step} & {tex(s.what)} & {n(s.rows_before)} & {n(s.rows_after)} & {tex(s.unit)} \\\\\n" for s in steps.itertuples())
write("tab_cleaning.tex", "\\begin{tabular}{@{}rp{6.0cm}rr>{\\raggedright\\arraybackslash}p{2.9cm}@{}}\n\\toprule\nPlan step & What was done & Rows before & Rows after & Rows are \\\\\n\\midrule\n"
      + body + "\\bottomrule\n\\end{tabular}\n")
# accounting of flights and airport-days
acc = flat[flat[0].isin(["flights", "airport-days"])]
body = "".join(f"{tex(r[1])} & {n(r[2])} \\\\\n" + ("\\midrule\n" if r[1] == "Flights in the processed file" else "")
               for r in acc.itertuples(index=False))
write("tab_accounting.tex", "\\begin{tabular}{@{}lr@{}}\n\\toprule\n & Count \\\\\n\\midrule\n" + body + "\\bottomrule\n\\end{tabular}\n")

# ---------------------------------------------------------------- model estimates (Section 5)
def est_table(e):
    out = ""
    for r in e.itertuples():
        p = "$<$0.001" if r.p_value < 0.001 else f"{r.p_value:.3f}"
        out += f"{tex(r.label)} & {est(r.estimate)} & {est(r.std_error)} & {p} \\\\\n"
    return ("\\begin{tabular}{@{}p{7.2cm}rrr@{}}\n\\toprule\nTerm & Estimate & Standard error & p-value \\\\\n\\midrule\n"
            + out + "\\bottomrule\n\\end{tabular}\n")


write("tab_reg_estimates.tex", est_table(reg))
write("tab_cls_estimates.tex", est_table(cls))


def equation(e, lhs):
    terms = [f"{float(e.estimate.iloc[0]):.4f}".replace("-", "-\\,")]
    for r in e.iloc[1:].itertuples():
        if r.term.startswith(("day_of_week", "month")):
            continue
        sign = "-" if r.estimate < 0 else "+"
        v = abs(r.estimate)
        num = f"{v:.8f}" if v < 0.001 else f"{v:.4f}"
        terms.append(f"{sign} {num}\\,\\text{{{tex(r.label)}}}")
    return ("\\begin{align*}\n\\widehat{\\text{" + lhs + "}} = {} & " + " \\\\\n& ".join(terms)
            + " \\\\\n& + \\text{day-of-week and month terms (Table~\\ref{tab:" + ("reg" if "share" in lhs else "cls") + "})}\n\\end{align*}\n")


write("eq_regression.tex", equation(reg, "share late"))
write("eq_classification.tex", equation(cls, "probability of a bad day"))

def fit_rows():
    items = [("Airport-days used", n(regfit["rows used"]), n(clsfit["rows used"])),
             ("Left out: target missing", n(regfit["left out: share_late missing"]), n(clsfit["left out: bad_day missing"])),
             ("Left out: 7-day history incomplete", n(regfit["left out: share_late_7d_lag2 missing"]), n(clsfit["left out: share_late_7d_lag2 missing"])),
             ("R-squared", f"{float(regfit['R-squared']):.4f}", f"{float(clsfit['R-squared']):.4f}"),
             ("Typical error (RMSE, percentage points)", f"{float(regfit['RMSE (percentage points)']):.2f}", "--"),
             ("Predicted probabilities below 0", "--", f"{n(clsfit['predictions below 0'])} ({pct(clsfit['predictions below 0 (share)'], 2)}\\%)"),
             ("Predicted probabilities above 1", "--", f"{n(clsfit['predictions above 1'])} ({pct(clsfit['predictions above 1 (share)'], 2)}\\%)"),
             ("Classified correctly at the 0.5 cutoff", "--", f"{n(clsfit['classified correctly'])} ({pct(clsfit['classified correctly (share)'], 2)}\\%)"),
             ("Correct if always guessing ``not a bad day''", "--", f"{n(clsfit['always guessing the more common category (no): correct'])} ({pct(clsfit['always guessing the more common category (share)'], 2)}\\%)")]
    return "".join(f"{a} & {b} & {c} \\\\\n" for a, b, c in items)


write("tab_fit.tex", "\\begin{tabular}{@{}lrr@{}}\n\\toprule\n & Regression (share late) & Linear probability (bad day) \\\\\n\\midrule\n"
      + fit_rows() + "\\bottomrule\n\\end{tabular}\n")

c = conf.set_index("predicted")
cols = list(c.columns)
body = "".join(f"{tex(i)} & {n(r[cols[0]])} & {n(r[cols[1]])} & {n(r[cols[0]] + r[cols[1]])} \\\\\n" for i, r in c.iterrows())
body += f"Total & {n(c[cols[0]].sum())} & {n(c[cols[1]].sum())} & {n(c.values.sum())} \\\\\n"
write("tab_confusion.tex", "\\begin{tabular}{@{}lrrr@{}}\n\\toprule\n & " + " & ".join(tex(x) for x in cols) + " & Total \\\\\n\\midrule\n"
      + body + "\\bottomrule\n\\end{tabular}\n")

body = "".join(f"{tex(r.case)} & {pct(r.share_late_7d_lag2, 0)}\\% & {pct(r.share_late_lag2, 0)}\\% & {r.mean_delay_lag2:.0f} & {n(r.flights_scheduled)} & {tex(r.day_of_week)} & {tex(r.month)} & {r.predicted_share_late_pct:.1f}\\% & {r.predicted_probability_bad_day:.3f} \\\\\n"
               for r in scen.itertuples())
write("tab_scenarios.tex", "\\begin{tabular}{@{}p{2.7cm}rrrrllrr@{}}\n\\toprule\nCase & \\multicolumn{1}{p{1.2cm}}{\\raggedleft 7-day share late} & \\multicolumn{1}{p{1.2cm}}{\\raggedleft Share late 2 days before} & \\multicolumn{1}{p{1.2cm}}{\\raggedleft Delay 2 days before (min)} & \\multicolumn{1}{p{1.1cm}}{\\raggedleft Flights sched.} & Day & Month & \\multicolumn{1}{p{1.3cm}}{\\raggedleft Predicted share late} & \\multicolumn{1}{p{1.3cm}}{\\raggedleft Predicted prob. bad day} \\\\\n\\midrule\n"
      + body + "\\bottomrule\n\\end{tabular}\n")
write("tab_scenario_descriptions.tex", "\\begin{itemize}\n" + "".join(f"\\item \\textbf{{{tex(r.case)}}} {tex(r.description)}. Outside the data range: {tex(r.outside_data_range)}.\n" for r in scen.itertuples()) + "\\end{itemize}\n")

# ---------------------------------------------------------------- figure captions (what is plotted, with counts)
lo, hi = f05.all_n.min(), f05.all_n.max()
caps = {
    "fig_04_two_outcomes": f"Average arrival delay against the share of operated departures arriving 15 or more minutes late, one point per airport-day ({n(f04['count'].sum())} airport-days with an outcome), with the average delay in each band of share late.",
    "fig_05_airports": f"Share of operated departures arriving 15 or more minutes late, by airport ({n(len(f05))} airports; {n(lo)} to {n(hi)} airport-days each).",
    "fig_06_day_of_week": f"Share of operated departures arriving 15 or more minutes late, by day of week: all airport-days ({n(f06.loc[f06.third == 'All airport-days', 'count'].sum())}) and by third of the airports' traffic.",
    "fig_07_months": f"Share of operated departures arriving 15 or more minutes late, by calendar month and period ({n(f07['count'].min())} to {n(f07['count'].max())} airport-days per point).",
    "fig_10_two_periods": f"Share arriving late in 2019 against the later period (June 2021 to July 2022), one dot per airport ({n(len(f10))} airports; {n((f10.change > 0).sum())} higher in the later period, {n((f10.change < 0).sum())} higher in 2019).",
    "fig_12_correlations": f"Correlations between the outcomes and the predictors known two days before ({n(len(f12))} pairs; each correlation uses every airport-day with both values).",
    "fig_m1_predicted_actual": f"Regression model: predicted against actual share late ({nums['nUsed']} airport-days used to fit the model).",
    "fig_m1_errors": f"Regression model: errors (actual minus predicted) against predicted share late ({nums['nUsed']} airport-days).",
    "fig_m2_probability": f"Linear probability model: predicted probability of a bad day, for actual bad days and other days ({nums['nUsed']} airport-days).",
}
CAPNAME = {"fig_04_two_outcomes": "Outcomes", "fig_05_airports": "Airports", "fig_06_day_of_week": "Days",
           "fig_07_months": "Months", "fig_10_two_periods": "Periods", "fig_12_correlations": "Correlations",
           "fig_m1_predicted_actual": "RegPredicted", "fig_m1_errors": "RegErrors", "fig_m2_probability": "ClsProbability"}
write("captions.tex", "% Generated by scripts/19_report_tables.py. Do not edit; re-run the script.\n"
      + "".join(f"\\newcommand{{\\cap{CAPNAME[k]}}}{{{tex(v)}}}\n" for k, v in caps.items()))
for k in caps:
    shutil.copyfile(ROOT / "output" / "figures" / f"{k}.pdf", FIG / f"{k}.pdf")

# ---------------------------------------------------------------- appendices
def md_table(md, cols, widths):
    lines = [l for l in md.splitlines() if l.startswith("|")]
    head = [c.strip() for c in lines[0].split("|")[1:-1]]
    idx = [head.index(c) for c in cols]
    spec = "".join(f"p{{{w}}}" for w in widths)
    out = f"\\begin{{longtable}}{{@{{}}{spec}@{{}}}}\n\\toprule\n" + " & ".join(f"\\textbf{{{tex(c)}}}" for c in cols) + " \\\\\n\\midrule\n\\endhead\n"
    for l in lines[2:]:
        c = [x.strip() for x in l.split("|")[1:-1]]
        cells = []
        for i in idx:
            v = c[i]
            v = re.sub(r"-?\d+\.\d{5,}", lambda m: f"{float(m.group(0)):.4f}", v)
            cells.append(tex(v).replace("/", "/\\allowbreak{}").replace("\\_", "\\_\\allowbreak{}").replace(",", ",\\allowbreak{}"))
        out += "\\raggedright " + " & \\raggedright ".join(cells) + " \\tabularnewline\n"
    return out + "\\bottomrule\n\\end{longtable}\n"


parts = cb.split("\n## ")
cols = ["Name", "Label", "Type", "Units", "Allowed values or range (observed)", "Missing (count)", "Transformation", "Publisher's definition and where"]
widths = ["2.1cm", "2.4cm", "1.3cm", "1.3cm", "3.0cm", "1.1cm", "3.2cm", "4.8cm"]
app = "% Generated from documentation/codebook.md by scripts/19_report_tables.py.\n"
for p in parts[1:3]:
    title, rest = p.split("\n", 1)
    intro = [l for l in rest.splitlines() if l and not l.startswith("|")][0]
    app += f"\\subsection*{{{tex(title)}}}\n{tex(intro)}\n\n{{\\scriptsize\n" + md_table(rest, cols, widths) + "}\n"
write("app_codebook.tex", app)

wl = (ROOT / "documentation" / "wrangling_log.md").read_text()
first = wl.split("<!-- BEGIN script 09 -->")[0]
second = wl.split("<!-- BEGIN script 09 -->")[1].split("<!-- END script 09 -->")[0]
cols = ["Step", "What changed", "Why", "Rows before", "Rows after", "Script"]
widths = ["1.0cm", "6.8cm", "5.4cm", "1.9cm", "2.2cm", "2.6cm"]
note = [l for l in second.splitlines() if l.startswith("scripts/09")][0]
write("app_wrangling.tex", "% Generated from documentation/wrangling_log.md by scripts/19_report_tables.py.\n"
      "\\subsection*{Steps as carried out by scripts 03 to 08}\n{\\scriptsize\n" + md_table(first, cols, widths) + "}\n"
      "\\subsection*{The same cleaning, one row per plan step (script 09)}\n" + tex(note).replace("/", "/\\allowbreak{}").replace("\\_", "\\_\\allowbreak{}") + "\n\n{\\scriptsize\n" + md_table(second, cols, widths) + "}\n")

print(f"Wrote {len(list(GEN.glob('*.tex')))} generated files to report/static/generated and {len(FIGURES)} figures to report/static/figures.")
print("Numbers:", ", ".join(f"{k}={v}" for k, v in nums.items()))
