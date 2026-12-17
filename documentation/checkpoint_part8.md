# Part 8 checkpoint (2026-12-17)

Checked by the assistant at the analyst's request. Numbers only.

## 1. Both models fitted by the modeling scripts, with estimates, equations, fit and figures saved — MET
- Regression: scripts/16_model_regression.py; output/tables/model_regression_estimates.csv, model_regression_fit.csv; equation in documentation/model_regression.md; figures fig_m1_predicted_actual and fig_m1_errors (.png, .pdf).
- Classification (linear probability model): scripts/17_model_classification.py; model_classification_estimates.csv, model_classification_fit.csv, model_classification_confusion.csv; equation in documentation/model_classification.md; figure fig_m2_probability (.png, .pdf).
- Both on all 58,456 complete airport-days; 78 left out (13 no target, 65 no 7-day average).

## 2. Expected directions written before fitting, and slopes that came out the other way — PARTLY MET
The expected directions are in documentation/model_plan.md, written before fitting (commit "Record the six chosen predictors and the expected directions before fitting", before the model commits). They were drafted by the assistant at the analyst's request, not in the analyst's words.

Slopes opposite to the expected direction:
| Model | Predictor | Expected | Estimate | p |
|---|---|---|---|---|
| Regression | Average delay, 2 days before | higher (the plan said it "may be small or even negative" with its 0.89 partner in the model) | -0.000374902 per minute | < 0.001 |
| Classification | Average delay, 2 days before | same as above | -0.000882711 per minute | < 0.001 |
| Regression | October (vs January) | lower | +0.00425034 | 0.055 |
| Classification | August (vs January) | higher | -0.00470231 | 0.51 |

No direction was written for March, April and May; their estimates are March +0.00285 and -0.00999, April +0.01265 and +0.00950, May +0.01384 and -0.00803 (regression, classification).

Numbers that bear on October and August (rows used, 58,456): January mean share late 19.09% (4,582 airport-days), 7-day average 21.07%; October 16.94% (4,588), 7-day average 15.76%; August 21.01% (4,585), 7-day average 21.80%; bad-day share January 16.67%, August 17.54%, October 9.76%. The analyst's explanation of the opposite signs, in the analyst's words (rewritten from an assistant draft), is in documentation/model_interpretation.md, section "Opposite signs".

## 3. Predictions worked out from the equations match the script's — MET
Three random rows (seed 314) were summed term by term; the script asserts each sum equals the model's prediction within 1e-12 (documentation/model_regression.md; LAX 0.183944, SLC 0.154608, ORF 0.139746). The scenario script builds each prediction from the saved equations and shows the arithmetic for case 1 (0.324019 and 0.398948).

## 4. Yes-or-no model: share outside 0 to 1, and share correct against always guessing the majority — MET
3,941 of 58,456 predicted probabilities below 0 (6.74%), 0 above 1. Classified correctly at 0.5: 49,678 (84.98%); always guessing "not a bad day": 49,534 (84.74%).

## 5. Three scenario predictions saved, with any beyond the data flagged — MET
output/tables/model_scenarios.csv: 32.40% / 0.399, 16.14% / 0.093, 37.72% / 0.585. No value lies outside the data range (each value checked on its own, not the combination). The cases were drafted by the assistant at the analyst's request.

## 6. Interpretation in the analyst's words, speaking of association, saying fit was measured on the rows used — MET
The analyst rewrote the interpretation in their own words (documentation/model_interpretation.md, "Interpretation, in the analyst's words"). It speaks of association, ends by saying the results are based on the same 58,456 airport-days used to fit the models, and all 42 numbers match the estimates.
