# Scenario predictions (Prompt 8.4), 2026-12-17

Script: scripts/18_model_scenarios.py, using the estimates saved by scripts 16 and 17. Table: output/tables/model_scenarios.csv. Predictions are not adjusted. Numbers only; no interpretation.

The three cases were drafted by the assistant at the analyst's request, with values placed against the percentiles of the 58,456 rows used to fit the models.

| Case | 7-day average share late | Share late 2 days before | Average delay 2 days before (min) | Scheduled departures | Day | Month | Predicted share late (regression) | Predicted probability of a bad day (LPM) | Outside the data range? |
|---|---|---|---|---|---|---|---|---|---|
| 1. Hub the size of ORD after a rough week (about the 90th percentile) | 0.30 | 0.35 | 22 | 980 | Friday | June | 32.40% | 0.399 | none |
| 2. Mid-size airport like BNA after an ordinary week (about the median) | 0.18 | 0.17 | 3 | 236 | Wednesday | October | 16.14% | 0.093 | none |
| 3. Airport the size of EWR two days after a storm (about the 99th percentile) | 0.43 | 0.60 | 56 | 430 | Thursday | December | 37.72% | 0.585 | none |

Ranges in the data (58,456 rows): 7-day average 0.0391 to 0.7108; share late 2 days before 0 to 1; average delay 2 days before -25.75 to 290.91 minutes; scheduled departures 23 to 1,268; all 7 days and 12 months appear. Every case value lies inside these ranges. Only each value on its own was checked, not whether the combination of values occurs in the data.

## Arithmetic for case 1
Regression: 0.07606158 + 0.41389195 x 0.30 + 0.15950590 x 0.35 - 0.00037490 x 22 + 0.00002832 x 980 + 0.01257825 (Friday) + 0.03588130 (June)
= 0.076062 + 0.124168 + 0.055827 - 0.008248 + 0.027752 + 0.012578 + 0.035881 = 0.324019 (32.40%).

Classification: -0.12335327 + 1.06517535 x 0.30 + 0.37190520 x 0.35 - 0.00088271 x 22 + 0.00003971 x 980 + 0.01921305 (Friday) + 0.03386761 (June)
= -0.123353 + 0.319553 + 0.130167 - 0.019420 + 0.038920 + 0.019213 + 0.033868 = 0.398948.

Note: scripts 16 and 17 now save their estimates with 10 significant figures (was 6) so this script reproduces the fitted equations exactly; no estimate changed.
