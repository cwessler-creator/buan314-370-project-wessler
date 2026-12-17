# Regression model (Prompt 8.2), 2026-12-17

Script: scripts/16_model_regression.py. Numbers only; no interpretation.

Blanks filled by the assistant at the analyst's request: numeric target `share_late` (share of operated departures arriving 15+ minutes late, a proportion from 0 to 1; times 100 for %); predictors: the six chosen on 2026-12-17 (documentation/model_plan.md).

## Rows
58,456 of 58,534 airport-days used. Left out for missing values: 13 with no `share_late` (no departure had an arrival result) and 65 more with no `share_late_7d_lag2` (a day in its 7-day window had no outcome). No other predictor caused a row to be left out.

## Baselines
- Day of week: Monday (the other six days are compared with it).
- Month: January (the other eleven months are compared with it).

## Fitted equation (proportion; multiply by 100 for %)
Predicted share late =
0.07606158
+ 0.41389195 x 7-day average share late, ending 2 days before
+ 0.15950590 x Share late, 2 days before
- 0.00037490 x Average arrival delay, 2 days before (minutes)
+ 0.00002832 x Scheduled departures
- 0.03084639 Tuesday - 0.02609943 Wednesday + 0.00953383 Thursday + 0.01257825 Friday - 0.02105164 Saturday + 0.00036240 Sunday
+ 0.02127410 February + 0.00285442 March + 0.01265306 April + 0.01383891 May + 0.03588130 June + 0.02066558 July + 0.01338400 August - 0.01919557 September + 0.00425034 October - 0.01632282 November + 0.02673706 December

(each day and month term is 1 on that day or month and 0 otherwise)

Estimates with standard errors, t and p: output/tables/model_regression_estimates.csv.

## Fit (output/tables/model_regression_fit.csv)
- R-squared: 0.2018 (58,456 airport-days)
- Root mean squared error: 0.1047 as a proportion = 10.47 percentage points (58,456 airport-days)

## Figures
- output/figures/fig_m1_predicted_actual.png/.pdf: predicted against actual, with the predicted = actual line.
- output/figures/fig_m1_errors.png/.pdf: prediction error (actual minus predicted) against predicted.

## Three rows worked out step by step (picked at random, seed 314; output/tables/model_regression_examples.csv)
| Airport and date | Predicted | Actual | Error |
|---|---|---|---|
| LAX 2019-04-29 (Monday, April) | 0.183944 (18.39%) | 0.232659 (23.27%) | +0.048715 |
| SLC 2019-08-06 (Tuesday, August) | 0.154608 (15.46%) | 0.151099 (15.11%) | -0.003509 |
| ORF 2019-05-14 (Tuesday, May) | 0.139746 (13.97%) | 0.105263 (10.53%) | -0.034483 |
Each prediction equals the sum of estimate x value over the terms (the script asserts it matches the model's prediction to 1e-12).
