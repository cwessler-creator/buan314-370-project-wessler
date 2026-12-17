# Part 7 checkpoint (2026-12-17)

Checked by the assistant at the analyst's request. Figures: output/figures, made by scripts/15_figures.py from data/processed/airport_days.parquet.

## 1. Six prototyped figures saved by a script, each tied to a sub-question — MET
| Figure | File | Sub-question | Chart form | Variables shown |
|---|---|---|---|---|
| 4 | fig_04_two_outcomes | 4 | Hexagon density with band-mean line | share late, average delay, count of airport-days |
| 5 | fig_05_airports | 5 | Dot plot (dumbbell), ranked | airport, share late, period |
| 6 | fig_06_day_of_week | 6 | Line chart, two panels | day of week, share late, traffic third |
| 7 | fig_07_months | 7 | Line chart, two lines overlaid | month, share late, period |
| 10 | fig_10_two_periods | 10 | Scatter with size and color | share late 2019, share late later period, scheduled departures, higher/lower |
| 12 | fig_12_correlations | 12 | Heat map | 9 numeric variables, correlation |

Five chart forms (course minimum four). Five figures show three or more variables (minimum two). The heat map is one of the six, as required. Each is saved as PNG and PDF, 6.5 inches wide.

## 2. Standards, and each figure checked against its summary table — MET
Numbers: every plotted value was compared with a table written by a different script (12_eda_tables.py or 13_eda_checks.py). Largest difference 0 in every case except figure 7, which is 0.00005 points, caused by 4-decimal rounding in table 7b.

| Figure | Values compared | Against | Largest difference |
|---|---|---|---|
| 4 | 10 band means and counts | eda_04b | 0 |
| 5 | 74 whole-period means and 148 period means, with counts | eda_05a, eda_10a | 0 |
| 6 | 7 all-day means and 21 third-by-day means, with counts | eda_06a, check_06_2 | 0 |
| 7 | 24 period-by-month means and counts | check_07_1; eda_07b (weighted) | 0; 0.00005 |
| 10 | 148 airport means; 54 above the line | eda_10a | 0 |
| 12 | 36 correlations | eda_12c | 0 |

Standards (title states the finding; axes labeled with units; categories in a meaningful order; color with meaning, color-vision safe and fixed per category; one style, no decoration; caption with source and rows; legible text): met by all six, except:
- Fixed 2026-12-17 (analyst chose "Fix them"): figure 5 was 9.2 inches tall with 6.8-point airport codes; it is now two columns of 37 airports, 7.4 inches tall, with 8.5-point codes. Figure 12 had 7.6-point labels and 7-point values; it now shows 9 variables with all text at 8.5 point.

## 3. The four mapping questions, for the figures as they now stand
Figures 4 and 5 are answered in documentation/figure_review.md and did not change in mapping. Figures 6, 7, 10 and 12 were redrawn; their current answers:

- Figure 6. Axes: day of week across (ordered Monday to Sunday), share late (%) up. Color: traffic third (ordered, light to dark purple) in the right panel only. Panels: two, because the all-days line (the title) and the thirds tell different things and overlaying them made Saturday look wrong. Types: ordered category kept in order; ordered thirds on an ordered color ramp.
- Figure 7. Axes: calendar month across (ordered January to December), share late (%) up. Color: period (fixed colors). Overlay: yes, because the reader must compare the two periods month by month on one scale and the lines do not hide each other. Types: month is an ordered category, drawn as points joined in order.
- Figure 10. Axes: 2019 share late across, later share late up (two numeric variables, scatter, equal scales). Size: scheduled departures (numeric). Color: higher or lower in the later period (two categories, the period colors). Overlay: one panel. Types respected; no shape used.
- Figure 12. Axes: the 9 numeric variables on both axes. Color: correlation on a diverging scale centred on 0. One panel. Types: year, month and day of week are left out because they are categories stored as numbers; the cancelled, diverted and with-result counts are left out because they repeat scheduled departures (all stay in table 12c).
- Figure 5 (redrawn 2026-12-17 for slides): same mapping as before, split into two panels of 37 airports (ranks 1-37 and 38-74) on a shared horizontal scale, so airport codes are 8.5 point. The panels are a reading aid, not groups.

## 4. HTML plan — MET
documentation/interactive_plan.md lists all six figures and the explorer. Five are interactive (4, 5, 7, 10 and the explorer); three of them (5, 10, explorer) pass without a flag, each with a one-sentence reason. The explorer has two controls (airport, period), their starting values and the summary table that updates.

## 5. One sentence per figure on what the reader should take from it
Each title is written as that sentence (titles drafted by the assistant; 5, 6, 7 and 10 approved by the analyst on 2026-12-02, reworded on 2026-12-17):
- 4: Average arrival delay rises with the share of departures arriving late.
- 5: EWR's departures arrived late most often of 74 airports, and HNL's least often.
- 6: Departures arrived late most on Fridays (21.5%) and least on Tuesdays (17.4%).
- 7: June was the latest month and September the least late, in both periods.
- 10: 54 of 74 airports had a higher share arriving late after June 2021 than in 2019.
- 12: An airport's recent delays track its lateness more closely than its traffic does.
Being able to say and defend these is the analyst's part of the checkpoint.
