# Correlation matrix: airport-day table

Pearson correlations, rounded to two decimals. One row = one large U.S. airport (averaging 50 or more scheduled departures a day) on one day: 74 airports, 58,521 airport-days, 2019 and June 2021 to July 2022. Built in memory from the five Kaggle files; nothing was saved to the data. Each cell uses only rows where both variables are present (58,456 to 58,521 rows).

Variables:
- `share_late`: share of the airport's operated departures arriving 15+ minutes late that day (regression target)
- `bad_day`: 1 if `share_late` is 30% or more, else 0 (classification target)
- `mean_delay`: average arrival delay of those departures that day, in minutes (same-day outcome, not a driver)
- `late_2d_before`, `delay_2d_before`, `cancel_2d_before`: the airport's share late, average delay and cancellation share two days earlier
- `late_7d_avg_2d_before`: the airport's average share late over the 7 days ending two days earlier
- `scheduled`: flights scheduled to depart that day, including later-cancelled ones
- `avg_distance`: average scheduled distance of those flights, in miles
- `day_of_week`: 1 = Monday to 7 = Sunday; `month`: 1 to 12

History features were computed on the full 2018 to 2022 timeline before the excluded months were dropped. Correlation measures how closely two variables move together in a straight line; it does not show that one causes the other.

| | `share_late` | `bad_day` | `mean_delay` | `late_2d_before` | `late_7d_avg_2d_before` | `delay_2d_before` | `cancel_2d_before` | `scheduled` | `avg_distance` | `day_of_week` | `month` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `share_late` | 1.00 | 0.77 | 0.89 | 0.31 | 0.39 | 0.25 | 0.12 | 0.11 | 0.04 | 0.04 | -0.08 |
| `bad_day` | 0.77 | 1.00 | 0.67 | 0.24 | 0.30 | 0.19 | 0.10 | 0.07 | 0.04 | 0.03 | -0.06 |
| `mean_delay` | 0.89 | 0.67 | 1.00 | 0.24 | 0.31 | 0.22 | 0.09 | 0.07 | 0.01 | 0.03 | -0.07 |
| `late_2d_before` | 0.31 | 0.24 | 0.24 | 1.00 | 0.61 | 0.89 | 0.43 | 0.09 | 0.04 | 0.05 | -0.09 |
| `late_7d_avg_2d_before` | 0.39 | 0.30 | 0.31 | 0.61 | 1.00 | 0.51 | 0.27 | 0.14 | 0.06 | 0.00 | -0.17 |
| `delay_2d_before` | 0.25 | 0.19 | 0.22 | 0.89 | 0.51 | 1.00 | 0.50 | 0.05 | 0.02 | 0.04 | -0.07 |
| `cancel_2d_before` | 0.12 | 0.10 | 0.09 | 0.43 | 0.27 | 0.50 | 1.00 | -0.01 | -0.05 | -0.01 | -0.16 |
| `scheduled` | 0.11 | 0.07 | 0.07 | 0.09 | 0.14 | 0.05 | -0.01 | 1.00 | 0.17 | -0.02 | 0.01 |
| `avg_distance` | 0.04 | 0.04 | 0.01 | 0.04 | 0.06 | 0.02 | -0.05 | 0.17 | 1.00 | 0.03 | 0.01 |
| `day_of_week` | 0.04 | 0.03 | 0.03 | 0.05 | 0.00 | 0.04 | -0.01 | -0.02 | 0.03 | 1.00 | -0.00 |
| `month` | -0.08 | -0.06 | -0.07 | -0.09 | -0.17 | -0.07 | -0.16 | 0.01 | 0.01 | -0.00 | 1.00 |

## Strongest correlations with each target

**share_late**

| Variable | r | Rows used |
|---|---|---|
| `mean_delay` | 0.886 | 58,521 |
| `bad_day` | 0.772 | 58,521 |
| `late_7d_avg_2d_before` | 0.393 | 58,456 |
| `late_2d_before` | 0.309 | 58,510 |
| `delay_2d_before` | 0.252 | 58,510 |
| `cancel_2d_before` | 0.117 | 58,521 |

**bad_day**

| Variable | r | Rows used |
|---|---|---|
| `share_late` | 0.772 | 58,521 |
| `mean_delay` | 0.671 | 58,521 |
| `late_7d_avg_2d_before` | 0.304 | 58,456 |
| `late_2d_before` | 0.238 | 58,510 |
| `delay_2d_before` | 0.194 | 58,510 |
| `cancel_2d_before` | 0.102 | 58,521 |

`mean_delay`, `share_late` and `bad_day` are all measured on the same day, so they are related outcomes, not drivers. The strongest variable known the day before is `late_7d_avg_2d_before`.
