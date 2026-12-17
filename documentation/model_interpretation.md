# Interpretation of the two models, and its check (Prompt 8.5), 2026-12-17

The blank [YOUR SENTENCES] was filled by the assistant at the analyst's request: the sentences below were drafted by the assistant, one per slope, from output/tables/model_regression_estimates.csv and model_classification_estimates.csv. The check that follows was also run by the assistant on its own sentences, so it is weaker than a check of the analyst's own wording.

Both models: 58,456 airport-days (2019 and June 2021-July 2022, 74 large airports), ordinary least squares, all rows. Baselines: Monday and January.

## Regression model (target: share late, a proportion; 0.01 = 1 percentage point)

1. Holding the other predictors fixed, an airport-day on which the 7-day average share late ending 2 days before is 1 percentage point (0.01) higher has a predicted share late 0.41 percentage points higher (slope 0.413892 per one unit of the predictor), in these 58,456 airport-days.
2. Holding the other predictors fixed, an airport-day on which the share late 2 days before is 1 percentage point (0.01) higher has a predicted share late 0.16 percentage points higher (slope 0.159506 per one unit of the predictor), in these 58,456 airport-days.
3. Holding the other predictors fixed, an airport-day on which the average arrival delay 2 days before is 1 minute longer has a predicted share late 0.04 percentage points lower (slope -0.000374902 per one unit of the predictor), in these 58,456 airport-days.
4. Holding the other predictors fixed, an airport-day on which the number of scheduled departures is 100 departures more has a predicted share late 0.28 percentage points higher (slope 2.83179e-05 per one unit of the predictor), in these 58,456 airport-days.
5. Holding the other predictors fixed, the predicted share late on a Tuesday airport-day is 3.08 percentage points lower than on a Monday airport-day (estimate -0.0308464).
6. Holding the other predictors fixed, the predicted share late on a Wednesday airport-day is 2.61 percentage points lower than on a Monday airport-day (estimate -0.0260994).
7. Holding the other predictors fixed, the predicted share late on a Thursday airport-day is 0.95 percentage points higher than on a Monday airport-day (estimate 0.00953383).
8. Holding the other predictors fixed, the predicted share late on a Friday airport-day is 1.26 percentage points higher than on a Monday airport-day (estimate 0.0125782).
9. Holding the other predictors fixed, the predicted share late on a Saturday airport-day is 2.11 percentage points lower than on a Monday airport-day (estimate -0.0210516).
10. Holding the other predictors fixed, the predicted share late on a Sunday airport-day is 0.04 percentage points higher than on a Monday airport-day (estimate 0.000362396).
11. Holding the other predictors fixed, the predicted share late on a February airport-day is 2.13 percentage points higher than on a January airport-day (estimate 0.0212741).
12. Holding the other predictors fixed, the predicted share late on a March airport-day is 0.29 percentage points higher than on a January airport-day (estimate 0.00285442).
13. Holding the other predictors fixed, the predicted share late on a April airport-day is 1.27 percentage points higher than on a January airport-day (estimate 0.0126531).
14. Holding the other predictors fixed, the predicted share late on a May airport-day is 1.38 percentage points higher than on a January airport-day (estimate 0.0138389).
15. Holding the other predictors fixed, the predicted share late on a June airport-day is 3.59 percentage points higher than on a January airport-day (estimate 0.0358813).
16. Holding the other predictors fixed, the predicted share late on a July airport-day is 2.07 percentage points higher than on a January airport-day (estimate 0.0206656).
17. Holding the other predictors fixed, the predicted share late on a August airport-day is 1.34 percentage points higher than on a January airport-day (estimate 0.013384).
18. Holding the other predictors fixed, the predicted share late on a September airport-day is 1.92 percentage points lower than on a January airport-day (estimate -0.0191956).
19. Holding the other predictors fixed, the predicted share late on a October airport-day is 0.43 percentage points higher than on a January airport-day (estimate 0.00425034).
20. Holding the other predictors fixed, the predicted share late on a November airport-day is 1.63 percentage points lower than on a January airport-day (estimate -0.0163228).
21. Holding the other predictors fixed, the predicted share late on a December airport-day is 2.67 percentage points higher than on a January airport-day (estimate 0.0267371).

## Classification model (linear probability model; target: bad day, 1 = yes; slopes are in probability, 0.01 = 1 percentage point)

22. Holding the other predictors fixed, an airport-day on which the 7-day average share late ending 2 days before is 1 percentage point (0.01) higher has a predicted probability of a bad day 1.07 percentage points higher (slope 1.06518 per one unit of the predictor).
23. Holding the other predictors fixed, an airport-day on which the share late 2 days before is 1 percentage point (0.01) higher has a predicted probability of a bad day 0.37 percentage points higher (slope 0.371905 per one unit of the predictor).
24. Holding the other predictors fixed, an airport-day on which the average arrival delay 2 days before is 1 minute longer has a predicted probability of a bad day 0.09 percentage points lower (slope -0.000882711 per one unit of the predictor).
25. Holding the other predictors fixed, an airport-day on which the number of scheduled departures is 100 departures more has a predicted probability of a bad day 0.40 percentage points higher (slope 3.97147e-05 per one unit of the predictor).
26. Holding the other predictors fixed, the predicted probability of a bad day on a Tuesday airport-day is 5.28 percentage points lower than on a Monday airport-day (estimate -0.0527764).
27. Holding the other predictors fixed, the predicted probability of a bad day on a Wednesday airport-day is 4.22 percentage points lower than on a Monday airport-day (estimate -0.0421585).
28. Holding the other predictors fixed, the predicted probability of a bad day on a Thursday airport-day is 2.08 percentage points higher than on a Monday airport-day (estimate 0.0207741).
29. Holding the other predictors fixed, the predicted probability of a bad day on a Friday airport-day is 1.92 percentage points higher than on a Monday airport-day (estimate 0.0192131).
30. Holding the other predictors fixed, the predicted probability of a bad day on a Saturday airport-day is 2.72 percentage points lower than on a Monday airport-day (estimate -0.0272494).
31. Holding the other predictors fixed, the predicted probability of a bad day on a Sunday airport-day is 0.13 percentage points higher than on a Monday airport-day (estimate 0.00130597).
32. Holding the other predictors fixed, the predicted probability of a bad day on a February airport-day is 2.60 percentage points higher than on a January airport-day (estimate 0.0259969).
33. Holding the other predictors fixed, the predicted probability of a bad day on a March airport-day is 1.00 percentage points lower than on a January airport-day (estimate -0.00998853).
34. Holding the other predictors fixed, the predicted probability of a bad day on a April airport-day is 0.95 percentage points higher than on a January airport-day (estimate 0.00950223).
35. Holding the other predictors fixed, the predicted probability of a bad day on a May airport-day is 0.80 percentage points lower than on a January airport-day (estimate -0.00803259).
36. Holding the other predictors fixed, the predicted probability of a bad day on a June airport-day is 3.39 percentage points higher than on a January airport-day (estimate 0.0338676).
37. Holding the other predictors fixed, the predicted probability of a bad day on a July airport-day is 0.91 percentage points higher than on a January airport-day (estimate 0.00908547).
38. Holding the other predictors fixed, the predicted probability of a bad day on a August airport-day is 0.47 percentage points lower than on a January airport-day (estimate -0.00470231).
39. Holding the other predictors fixed, the predicted probability of a bad day on a September airport-day is 3.01 percentage points lower than on a January airport-day (estimate -0.0300711).
40. Holding the other predictors fixed, the predicted probability of a bad day on a October airport-day is 0.32 percentage points lower than on a January airport-day (estimate -0.00323648).
41. Holding the other predictors fixed, the predicted probability of a bad day on a November airport-day is 4.44 percentage points lower than on a January airport-day (estimate -0.0443564).
42. Holding the other predictors fixed, the predicted probability of a bad day on a December airport-day is 3.85 percentage points higher than on a January airport-day (estimate 0.0385479).

## Check of the 42 sentences (problems only; sentences not rewritten)

Each sentence quotes the estimate it depends on (in brackets after the number). The check covered the five kinds of problem the prompt names:

1. Slope in the wrong units: none. Every slope on a proportion is stated in percentage points, every slope on minutes per minute, and every slope on departures per 100 departures. Not an error, but note: sentences 1, 2, 4, 22, 23 and 25 state the change for 0.01 (1 point) or 100 departures rather than for "one unit"; one unit of a share is a change from 0 to 1 (0 to 100%), which is why a smaller step is used. The one-unit slope is quoted in each.
2. Percentage-point change read as a percent change: none. All 42 sentences say "percentage points"; no sentence says "percent" for a change.
3. "Holding the other predictors fixed" forgotten: none; all 42 sentences include it. But in two places the held-fixed situation is unusual in the data:
   - Sentences 2 and 23 (share late 2 days before; estimates 0.159506 and 0.371905): that day is one of the seven days inside the 7-day average, so raising it while the 7-day average stays fixed means another day in the window must fall.
   - Sentences 3 and 24 (average delay 2 days before; estimates -0.000374902 and -0.000882711): this predictor is correlated 0.89 with share late 2 days before, so a longer delay with the same share late 2 days before is uncommon in the data.
4. Association treated as a cause: none. The sentences describe predicted values ("has a predicted share late ... higher"), not effects; no "causes", "leads to" or "because".
5. Claim that the model will predict new cases as well as it fits these: none. Sentences 1-4 say "in these 58,456 airport-days"; no sentence speaks of future or other airport-days. The models were fitted and judged on the same rows (no split), so nothing here shows how well they would predict new days.

Outside the five checks, for the analyst's information: some day and month estimates cannot be told apart from zero at the 5% level, so a sentence stating their size may read as firmer than the data support. Regression: Sunday (0.000362, p = 0.82), March (0.00285, p = 0.19), October (0.00425, p = 0.055). Classification: Sunday (0.00131, p = 0.81), March (-0.00999, p = 0.16), April (0.00950, p = 0.19), May (-0.00803, p = 0.26), July (0.00909, p = 0.16), August (-0.00470, p = 0.51), October (-0.00324, p = 0.65).

## Opposite signs, in the analyst's words (2026-12-17)

Rewritten by the analyst from the assistant's draft:

1. The average delay two days before departure moves closely with the share of flights delayed two days before (r = 0.89). Since that share is already controlled for, the delay coefficient only captures the less common days when the two measures do not move together. Its negative sign reflects those situations and does not suggest that longer delays lead to fewer late departures.
2. Each monthly coefficient compares that month to January while holding the delay history constant. October's historical delay average is much lower than January's (7-day average of 15.76% vs. 21.07%), but its share of late departures is relatively closer (16.94% vs. 19.09%), which helps explain why October's coefficient is positive. August's negative coefficient in the bad-day model (−0.0047) is very small and statistically insignificant (p = 0.51), meaning it cannot be distinguished from zero.

## Interpretation, in the analyst's words (2026-12-17)

Rewritten by the analyst from the assistant's draft. This is the interpretation used for the checkpoint; the numbered sentences 1-42 above are the assistant's draft.

### Regression model (predicting share late)
1. Keeping all other predictors constant, an airport-day with a 7-day average share late (ending 2 days earlier) that is 1 percentage point higher has a predicted share late that is 0.41 percentage points higher (slope 0.413892).
2. Holding the other variables constant, an airport-day with a share late 2 days earlier that is 1 percentage point higher has a predicted share late that is 0.16 percentage points higher (slope 0.159506).
3. Holding the other predictors constant, an airport-day with an average delay 2 days earlier that is 1 minute longer has a predicted share late that is 0.04 percentage points lower (slope −0.000375).
4. Holding the other predictors constant, an airport-day with 100 additional scheduled departures has a predicted share late that is 0.28 percentage points higher (slope 0.0000283).
5. Days and months: The predicted share late on each day or month is compared with Monday or January, respectively, while keeping the other predictors constant.

| Day | Compared with Monday |
|---|---|
| Tuesday | −3.08 percentage points |
| Wednesday | −2.61 percentage points |
| Thursday | +0.95 percentage points |
| Friday | +1.26 percentage points |
| Saturday | −2.11 percentage points |
| Sunday | +0.04 percentage points |

| Month | Compared with January |
|---|---|
| February | +2.13 percentage points |
| March | +0.29 percentage points |
| April | +1.27 percentage points |
| May | +1.38 percentage points |
| June | +3.59 percentage points |
| July | +2.07 percentage points |
| August | +1.34 percentage points |
| September | −1.92 percentage points |
| October | +0.43 percentage points |
| November | −1.63 percentage points |
| December | +2.67 percentage points |

### Classification model (probability of a bad day)
6. Holding all other predictors constant, a 1 percentage point increase in the 7-day average share late is associated with a predicted probability of a bad day that is 1.07 percentage points higher (slope 1.065175).
7. Holding the other variables constant, a 1 percentage point increase in the share late 2 days earlier is associated with a predicted probability of a bad day that is 0.37 percentage points higher (slope 0.371905).
8. Holding the other predictors constant, an average delay 2 days earlier that is 1 minute longer is associated with a predicted probability of a bad day that is 0.09 percentage points lower (slope −0.000883).
9. Holding all other predictors constant, 100 additional scheduled departures are associated with a predicted probability of a bad day that is 0.40 percentage points higher (slope 0.0000397).
10. Days and months: Each coefficient compares the predicted probability of a bad day with Monday or January, respectively, while holding the other predictors constant.

| Day | Compared with Monday |
|---|---|
| Tuesday | −5.28 percentage points |
| Wednesday | −4.22 percentage points |
| Thursday | +2.08 percentage points |
| Friday | +1.92 percentage points |
| Saturday | −2.72 percentage points |
| Sunday | +0.13 percentage points |

| Month | Compared with January |
|---|---|
| February | +2.60 percentage points |
| March | −1.00 percentage points |
| April | +0.95 percentage points |
| May | −0.80 percentage points |
| June | +3.39 percentage points |
| July | +0.91 percentage points |
| August | −0.47 percentage points |
| September | −3.01 percentage points |
| October | −0.32 percentage points |
| November | −4.44 percentage points |
| December | +3.85 percentage points |

Closing statement: These results represent associations based on the same 58,456 airport-days used to fit the models. They do not establish cause and effect or demonstrate how accurately the models would predict future airport-days.

### Check of the analyst's sentences (Prompt 8.5 rules; problems only)
All 42 numbers (8 slopes, 12 day and 22 month differences) match the estimates in output/tables/model_regression_estimates.csv and model_classification_estimates.csv when rounded to 2 decimals. Wrong units: none. Percentage points read as percent: none. "Holding the other predictors constant" missing: none (sentences 5 and 10 state it for every day and month). Cause: none. Claim about new days: none; the closing statement says the fit was measured on the same rows. Unusual held-fixed situations, as before: sentences 2 and 7 (share late 2 days earlier is one of the seven days in the 7-day average) and sentences 3 and 8 (correlated 0.89 with share late 2 days earlier).
