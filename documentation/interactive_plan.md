# Interactive plan for the HTML report (docs/index.html)

Plan only; nothing is built yet. Written 2026-12-17.

Blanks in the prompt, filled by the assistant at the analyst's request:
- Decision-maker: an airline's operations control manager, who decides each afternoon where to stage reserve crews for the next day.
- Interactions found worth building: hover on figure 10 (tried in scratch/trial_fig10_hover.html and kept by the analyst on 2026-12-17). The zoom on figure 4, the view switch on figure 7 and the explorer are proposed here and have not been tried yet. Figure 5 was made interactive by the analyst's choice on 2026-12-17, so that three views pass without a flag.

Source for every view: data/processed/airport_days.parquet (58,534 airport-days, 58,521 with an arrival result). Summaries will be made by a numbered script and embedded in the page as JSON, so the page loads nothing from the web. Averages are over airport-days, as decided on 2026-11-30.

## Views

| View | Sub-question | Static or interactive | What the reader can do | What changes on screen | Data it needs (from airport_days.parquet) | Data points |
|---|---|---|---|---|---|---|
| Figure 4: share late against average delay | 4 | Interactive (zoom) | Click "Zoom to where most days are" / "Show all days" | The hexagon grid switches between the full range (0-100%, -26 to 291 minutes) and the dense region (0-50%, -30 to 60 minutes) with finer cells; the band-mean line stays | Two pre-counted grids of the 58,521 airport-days with an outcome: full view, cells of 2 points by 5 minutes (611 non-empty cells); zoom view, cells of 1 point by 2 minutes (1,108 cells, covering 57,003 airport-days, 97.4%). Plus the 10 band means with counts (output/tables/fig_04.csv) | 1,729 |
| Figure 5: airports ranked | 5 | Interactive (hover and period switch) | Hover over any airport row; choose the ranking: "Whole period" (the report view), "2019" or "June 2021-July 2022" | Hover shows the airport, its three means with airport-day counts and its rank in each; switching the period re-sorts the 74 rows by that period's mean and moves the dots to their new places | 74 rows: airport, airport-days and mean share late for 2019, the later period and the whole period (output/tables/fig_05.csv) | 222 |
| Figure 6: day of week | 6 | Static | Read both panels | Nothing | 7 all-day means and 21 means by traffic third, each with its count (output/tables/fig_06.csv) | 28 |
| Figure 7: months | 7 | Interactive (step through time) | Switch between "By calendar month" (the report view) and "Month by month" (the 26 year-months with the left-out months marked); hover any point | The x-axis and lines change between the two views; hover shows the month, mean share late and number of airport-days | 24 calendar-month means by period (output/tables/fig_07.csv) and 26 year-month means (eda table 7b), each with its count | 50 |
| Figure 10: 2019 against June 2021-July 2022 | 10 | Interactive (hover) | Hover over any dot | A box shows the airport, both percentages with their airport-day counts, the change in points and scheduled departures per day | 74 rows (output/tables/fig_10.csv) | 74 |
| Figure 12: correlation matrix | 12 | Static | Read the cells | Nothing | 66 pairs of the 12 numeric variables with correlation and pair count (output/tables/fig_12.csv) | 66 |
| Explorer: one airport's week | 5, 6, 8 | Interactive (two controls) | Choose an airport and a period | A bar chart of mean share late by day of week, and a summary table, redraw for the choice | Airport by period by day-of-week summary: 74 x 2 x 7 = 1,036 rows, each with airport-days, sum of share late, bad days, sum of average delay. "All airports" and "Both periods" are computed in the page from these sums, so their means equal the airport-day means in the report exactly | 1,036 |

## Explorer

- Control 1: airport (drop-down: "All airports" then the 74 airports, highest mean share late first). Starting value: "All airports".
- Control 2: period (buttons: "Both periods", "2019", "June 2021-July 2022"). Starting value: "Both periods".
- Chart: mean share late by day of week (Monday to Sunday) for the choice, with the number of airport-days under each bar. At the starting values it matches the left panel of figure 6 (Friday 21.5%, Tuesday 17.4%).
- Summary table that updates: number of airport-days; mean share late; median is not possible from sums, so it is left out; bad days (30% or more late) as a count and percentage; mean average delay; highest and lowest day of week with their means and counts. A day with fewer than 30 airport-days is flagged (a single airport in one period has 52 to 61 of each day, so this should not happen).

## Where the data are larger than about 5,000 points

Only figure 4 (58,521 airport-days). The plan uses pre-counted grids instead of points. Lost: single airport-days cannot be picked out or hovered, and the cell sizes are fixed in advance, so zooming shows the two prepared grids rather than any region the reader drags. The 1,518 airport-days outside the zoom region (2.6%) appear only in the full view.

## Verify

Reason for each interaction:
- Figure 4 zoom: 97.4% of airport-days lie in the bottom-left corner, which the full range squeezes, so zooming shows how delay rises with share late where most days actually are.
- Figure 7 switch: the report view compares calendar months, but a reader checking the title needs the actual months, such as the July 2021 peak (24.0%), which the calendar view averages away.
- Figure 5 hover and switch: an airport's rank depends on the period (DAL is 3rd over the whole period, 23rd in 2019 and 1st in June 2021-July 2022), and re-sorting 74 rows by each period shows which airports move without reading the table.
- Figure 10 hover: the static figure names 8 of 74 airports, and hover answers "which airports changed most" (sub-question 10) without the table.
- Explorer: the manager stages crews for particular airports, and the report figures show only all airports together or one number per airport, not one airport's week.

Flags (could be shown about as well without interaction):
- Figure 4 zoom: a second static panel of the dense region would show the same. The interaction saves space but adds little the static report cannot do.
- Figure 7 switch: the month-by-month line was the old static figure 7; showing both static charts would serve as well.
- Figure 5, figure 10 and the explorer are not flagged: three rankings of 74 airports, labeling 74 dots, or drawing 148 airport-and-period weeks are not practical on a static page.

So three of the five interactive views pass without a flag, meeting the course's three.

Report figures covered: 4, 5, 6, 7, 10 and 12, all six figures in output/figures used in the report (the style sample is not a report figure). None is missing.
