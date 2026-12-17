# Classification model: linear probability model (Prompt 8.3), 2026-12-17

Script: scripts/17_model_classification.py. Numbers only; no interpretation.

Blanks filled by the assistant at the analyst's request: yes-or-no target `bad_day`, coded 1 for a bad day (share_late 0.30 or more) and 0 otherwise (missing where share_late is missing); predictors: the same six as the regression model (documentation/model_plan.md).

Target: the script rebuilds the 0/1 target from share_late and checks that it equals the stored `bad_day` on every row (it does). The coding was already recorded in documentation/codebook.md (row `bad_day`); the script stops if that record is missing.

## Rows
58,456 of 58,534 airport-days used. Left out for missing values: 13 with no `bad_day` (no departure had an arrival result) and 65 more with no `share_late_7d_lag2`. Baselines: Monday (day of week) and January (month).

## Fitted equation (probability, 0 to 1)
Predicted probability of a bad day =
-0.12335326
+ 1.06517535 x 7-day average share late, ending 2 days before
+ 0.37190520 x Share late, 2 days before
- 0.00088271 x Average arrival delay, 2 days before (minutes)
+ 0.00003971 x Scheduled departures
- 0.05277643 Tuesday - 0.04215848 Wednesday + 0.02077406 Thursday + 0.01921305 Friday - 0.02724941 Saturday + 0.00130597 Sunday
+ 0.02599692 February - 0.00998853 March + 0.00950223 April - 0.00803259 May + 0.03386761 June + 0.00908547 July - 0.00470231 August - 0.03007113 September - 0.00323648 October - 0.04435642 November + 0.03854789 December

Estimates with standard errors, t and p: output/tables/model_classification_estimates.csv.

## Fit (output/tables/model_classification_fit.csv)
- R-squared: 0.1072 (58,456 airport-days)
- Smallest predicted probability: -0.133486; largest: 0.837237 (not trimmed, rounded or capped)
- Below 0: 3,941 of 58,456 (6.74%). Above 1: 0 (0.00%).

## Classification at a cutoff of 0.5 (output/tables/model_classification_confusion.csv)
| | Actual yes (bad day) | Actual no | Total |
|---|---|---|---|
| Predicted yes (0.5 or more) | 364 | 220 | 584 |
| Predicted no (under 0.5) | 8,558 | 49,314 | 57,872 |
| Total | 8,922 | 49,534 | 58,456 |

- Classified correctly: 49,678 of 58,456 (84.98%).
- Always guessing the more common category (no): 49,534 of 58,456 (84.74%).

## Figure
output/figures/fig_m2_probability.png/.pdf: predicted probability for the actual bad days (8,922) and the other days (49,534), in two panels with their own vertical scales, with the 0.5 cutoff marked.

## Verify
Share of yes rows: 0.1526276174 (8,922 of 58,456). Average predicted probability: 0.1526276174. Equal to 10 decimal places, as they must be in a regression with an intercept.
