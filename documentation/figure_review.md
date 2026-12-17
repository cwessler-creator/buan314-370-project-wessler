# Critical review of the six report figures (2026-12-17)

Nothing was changed. Each review answers the course's four questions (documentation/figure_standards.md), lists up to five problems (most serious first) and says whether another chart form would make the intended comparison easier.

## Figure 4: share late against average delay (fig_04_two_outcomes)
**Axes.** Share late (%) across, average arrival delay (minutes) up. Two numeric variables, so a scatter form (here binned into hexagons) is right.
**Color, size, shape.** Color = number of airport-days per hexagon (numeric, log scale). Red line and dots = mean delay per 10-point band. No size; shape only separates hexagons from band means.
**Panels or overlay.** One panel; the band means are overlaid on the density, which is right because they must be read on the same scale.
**Types.** Both axes numeric and continuous; the count scale is numeric. The bands are cut at round 10-point steps, which are only reading aids.
**Problems.**
1. The title and figure do not say that both measures come from the same flights, so a reader may take the 0.89 as two independent things moving together.
2. The color scale is in log steps (1, 10, 100, 1,000). A reader will judge darkness as linear and underrate how many airport-days sit at 10-30% late.
3. The last band mean (90-100%) rests on 28 airport-days but is drawn like the others; the steep end of the line looks as certain as the rest.
4. 20 airport-days above 150 minutes stretch the vertical axis to 300, so the band where most days lie (below 50 minutes) is squeezed into the bottom third.
5. The band means are plotted at band midpoints (5, 15 ...), which a reader may read as exact values of share late.
**Other chart forms.** A plain scatter would hide 58,521 points in overplotting; hexagons are the better choice. A box plot of delay per band would show the spread within each band more clearly, at the cost of losing the continuous view.

## Figure 5: airports ranked (fig_05_airports)
**Axes.** Airport (categorical, 74) down the side, ordered by whole-period mean; share late (%) across. Points per category in a meaningful order, as the standards ask.
**Color, size, shape.** Color = period (2019 blue, June 2021-July 2022 orange); a black bar = whole-period mean. No size.
**Panels or overlay.** Overlay of the two periods in one row per airport, which suits a direct comparison.
**Types.** Airport is unordered and given an order by value; period is a two-level category in color. Correct.
**Problems.**
1. The title says "late departures", but the measure is departures that arrived 15+ minutes late. A reader may take it as departure delay. (Same wording in figures 6 and 10.)
2. The gray bars between the period dots are the strongest marks on the page, so the eye goes to the change between periods (the subject of figure 10), not the ranking the title is about.
3. The whole-period mark is a small black bar; the 2019 and later dots are easier to see than the value the order is based on.
4. Sub-question 5 also covers average delay, which is not shown, so a reader may assume EWR is also first on delay without seeing it.
5. 74 rows at 9.2 inches high is too tall for a slide; airport codes will be illegible there.
**Other chart forms.** For the title's comparison (highest against lowest), a dot plot of the whole-period mean alone, or the top and bottom 10 airports, would be easier to read and fit a slide.

## Figure 6: day of week (fig_06_day_of_week)
**Axes.** Day of week across (ordered Monday to Sunday), share late (%) up. A categorical axis with points in order; the lines join the points.
**Color, size, shape.** Color = traffic third within each airport (ordered, light to dark purple); dashed black line = all airport-days. No size or shape.
**Panels or overlay.** Overlay of four lines; they cross but do not hide one another.
**Types.** Day of week is an ordered category and keeps its order; the thirds are ordered and get an ordered color ramp. Correct. Joining days with lines suggests a continuous path, which is acceptable for the order of a week but not a measured trend.
**Problems.**
1. On Saturday the all-days line (18.4%, 8,358 airport-days) lies below two of the three thirds. This is because 6,329 Saturdays fall in the fewest-flights third and only 833 in the most-flights third. The point counts per line differ greatly (833 to 6,329) and are not visible, so a reader will misread the dashed line as an error or the thirds as equal groups.
2. The title is about the dashed line, but the three colored lines carry most of the ink; a reader looks at Saturday's high point (24.3%) and thinks Saturday is the worst day.
3. The 21.5% label sits next to the middle third's Friday point, not clearly on the dashed line.
4. The vertical axis starts at 15, which magnifies a 4-point gap; acceptable for points and lines but a reader comparing heights may overstate the size of the difference.
5. The thirds are set within each airport and period, which the subtitle says but a reader will easily miss.
**Other chart forms.** For the title alone (Friday against Tuesday), a single dot or bar chart of the seven all-days means is easier. The thirds could go in a second panel if they are kept.

## Figure 7: month by month (fig_07_months)
**Axes.** Year and month across (time left to right), share late (%) up. Correct.
**Color, size, shape.** Color = period (same two colors as figure 5). Gray band = months left out. No size or shape.
**Panels or overlay.** One time axis with a gap. Fine for the time series.
**Types.** Year-month is ordered time and is drawn in order. Correct.
**Problems.**
1. The title compares calendar months (June highest, September lowest, in both periods), but the figure shows a time line. The reader has to find each June and September across 26 points; the comparison the title makes is not drawn.
2. The 17 left-out months are drawn as a band about five months wide, so the time axis is not to scale and a reader may misjudge how far apart the periods are.
3. The highest single point (July 2021, 24.0%) is not labeled, while the subtitle names it; the reader sees the line peak in July and doubts the title.
4. February 2019 (22.2%) is high and unlabeled; it works against "June was the latest" at a glance.
5. The legend sits over the 2021-2022 line area at the lower right and partly covers grid space where readers look for values.
**Other chart forms.** A chart with calendar month (January to December) across and one line per period overlaid (2019, and June 2021-July 2022) would show the title's comparison directly: both lines peak in June and dip in September.

## Figure 10: 2019 against June 2021-July 2022 (fig_10_two_periods)
**Axes.** 2019 share late (%) across, later share late (%) up. Two numeric variables, so a scatter is right; equal scales and a dashed equality line.
**Color, size, shape.** Size = mean scheduled departures per day (numeric). One color. Labels on seven airports.
**Panels or overlay.** One panel. Correct.
**Types.** Both axes numeric; size is numeric. Correct.
**Problems.**
1. The large circles (ATL, ORD, DFW, DEN) cover small ones near 15-20%, so some airports are hidden and the count "54 of 74" cannot be checked by eye.
2. Nothing marks which dots are above the line, so the title's count has to be taken on trust; a different color for above and below would let a reader see it.
3. Most dots are unlabeled; a reader cannot find a particular airport without the table.
4. The x-axis label wraps so that "(%)" stands alone on a second line.
5. Size by scheduled departures adds a third variable that the title does not use; it draws attention to the big airports without saying why.
**Other chart forms.** A slope chart (2019 on the left, later period on the right, one line per airport) shows who went up and down, but with 74 lines it would be crowded. The scatter is the better form; marking above and below the line is the main gain.

## Figure 12: correlation matrix (fig_12_correlations)
**Axes.** The 15 variables on both axes, in the table's column order; color = correlation.
**Color, size, shape.** Color = correlation on a diverging scale centred on 0 (red negative, blue positive); values printed in cells. No size or shape.
**Panels or overlay.** One panel, lower half only.
**Types.** Correlation is numeric on a diverging scale, which is right. But day of week, month and year are categories stored as numbers, and a correlation treats them as continuous (Monday = 1, Sunday = 7), which question 4 warns against.
**Problems.**
1. The correlations for day of week, month and year treat these categories as numbers. A value near 0 (day of week 0.04) can hide a real pattern that is not a straight line, as figure 6 shows.
2. The labels (6.4 point) and cell values (5.6 point) are too small for a slide.
3. The diagonal of 1.00 cells and the four near-duplicate count variables (scheduled, cancelled, diverted, with a result) carry little information and take a third of the space.
4. The title compares two cells (0.39 and 0.11) out of 105; the boxes help, but a reader still scans the whole grid.
5. The variable order is the table's column order, not grouped by meaning (outcomes, history measures, calendar), so related pairs are scattered.
**Other chart forms.** For the title's comparison, a ranked bar or dot chart of each variable's correlation with share late (with the count behind each) is easier to read. The course requires the heat map as one of the six, so a smaller, regrouped heat map plus that chart would serve both.

## Fixes applied (2026-12-17, the analyst chose "Fix the top problems")
- Figure 4: subtitle now says both measures come from the same flights, so part of the link is built in.
- Figure 5: title now "EWR's departures arrived late most often of 74 airports, and HNL's least often".
- Figure 6: split into two panels: left = all airport-days (the title's comparison); right = the traffic thirds, with a note that 6,329 of 8,358 Saturdays are in the fewest-flights third. Title now "Departures arrived late most on Fridays (21.5%) and least on Tuesdays (17.4%)".
- Figure 7: redrawn with calendar month across (January to December) and one line per period, so June (23.4% and 23.6%) and September (13.2% and 13.6%) can be compared directly.
- Figure 10: airports colored orange if higher after June 2021 (54) and blue if higher in 2019 (20); title now "54 of 74 airports had a higher share arriving late after June 2021 than in 2019".
- Figure 12: year, month and day of week left out of the figure (they stay in table 12c); text enlarged from 6.4 and 5.6 point to 7.6 and 7.
- Figure 5 and 12 (second round, analyst chose "Fix them" after the checkpoint): figure 5 split into two columns of 37 airports with 8.5-point codes; figure 12 reduced to 9 variables (cancelled, diverted and with-result counts left out) with all text at 8.5 point.
