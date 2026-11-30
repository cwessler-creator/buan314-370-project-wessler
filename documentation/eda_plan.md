# EDA Plan

Proposed 2026-11-30. No analysis has been run. The last two columns are for me to fill in.

Descriptive problem statement:

> An airline's operations control manager needs to compare the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late and the average arrival delay (minutes, early arrivals counted as negative) across large U.S. airports (averaging 50 or more scheduled departures per day), days of the week, and months, using airport-day data for all reporting carriers from 2019 and June 2021 through July 2022, to identify which airports, days and months have the highest percentages, as a guide for staging reserve crews.

Data: data/processed/airport_days.parquet (58,534 airport-days; definitions in documentation/codebook.md). Every average and percentage will be reported with its count.

## Sub-questions

| Sub-question | Variables involved | Summary or comparison | Chart form | What I expect | What I found |
|---|---|---|---|---|---|
| 1. How is the percentage of operated departures arriving 15 or more minutes late distributed over airport-days? | `share_late` | Number of airport-days and missing; mean, median, standard deviation, quartiles, minimum, maximum; share of airport-days at 0% and at 100% | Histogram with a box plot under it |  |  |
| 2. How is the average arrival delay distributed over airport-days? | `mean_delay` | The same summary as 1, and the share of airport-days with an average below 0 | Histogram with a box plot under it |  |  |
| 3. How are the airport-days spread over airports, days of the week, months and scheduled flights? | `origin`, `day_of_week`, `month`, `year`, `flights_scheduled` | Airport-days per airport, day of week, month and year; mean, median, standard deviation, quartiles, minimum and maximum of scheduled flights | Bar charts for the categories; histogram for scheduled flights |  |  |
| 4. Do airport-days with a higher percentage late also have a higher average arrival delay? | `share_late`, `mean_delay` | Correlation and number of airport-days; mean delay within tenths of `share_late` | Scatter plot with shaded density (58,521 points) |  |  |
| 5. Which airports have the highest and lowest percentage late and average delay? | `origin`, `share_late`, `mean_delay` | Mean, median and number of airport-days for each of the 74 airports, ranked; the gap between highest and lowest in percentage points and minutes | Ranked dot plot, one dot per airport |  |  |
| 6. How do the two outcomes differ by day of the week? | `day_of_week`, `share_late`, `mean_delay` | Mean, median, quartiles and number of airport-days for each day; largest gap in percentage points and minutes | Box plots by day, one panel per outcome |  |  |
| 7. How do the two outcomes differ by month, and is the same month alike in different years? | `month`, `year_month`, `share_late`, `mean_delay` | Mean, median and number of airport-days for each month and each year-month | Line chart over `year_month`, with the gap from December 2019 to June 2021 left open; bar chart by month |  |  |
| 8. In which months and on which days of the week is a bad day (30% or more late) most common? | `bad_day`, `month`, `day_of_week` | Number and percentage of airport-days that are bad days for each month, and for each day of week | Stacked bar chart (bad day yes/no) by month and by day |  |  |
| 9. Does the day-of-week pattern hold in every month? | `day_of_week`, `month`, `share_late` | Mean percentage late and number of airport-days for each of the 84 day-and-month cells; whether the highest day is the same in each month | Heat map, day of week by month |  |  |
| 10. Do the same airports rank highest in 2019 and in June 2021 through July 2022? | `origin`, `year`, `share_late` | Each airport's mean percentage late in each period with its number of airport-days; correlation of the two sets of averages; airports that change most | Scatter plot of 2019 against June 2021-July 2022, one dot per airport |  |  |
| 11. Where are the missing and unusual values, and do they change the averages? | `share_late`, `mean_delay`, `flights_with_result`, `origin`, `year_month` | Airport-days with a missing outcome, with fewer than 10 results and with extreme values, listed by airport and month; averages with and without them | Dot plot of the missing and unusual airport-days by month; table of averages both ways |  |  |
| 12. Which numeric variables move together, and with the bad-day target? | `share_late`, `mean_delay`, `bad_day`, `flights_scheduled`, `share_late_7d_lag2`, `share_late_lag2`, `mean_delay_lag2`, `cancel_share_lag2`, `day_of_week`, `month` | Correlation matrix with the number of airport-days behind each pair | Table and heat map of the correlation matrix |  |  |

## Where each sub-question comes from in the statement

| Sub-question | Words in the statement | Kind |
|---|---|---|
| 1 | "the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late" | One variable |
| 2 | "the average arrival delay (minutes, early arrivals counted as negative)" | One variable |
| 3 | "large U.S. airports (averaging 50 or more scheduled departures per day), days of the week, and months" | One variable |
| 4 | "the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late and the average arrival delay" | Two variables, numeric by numeric |
| 5 | "to identify which airports, days and months have the highest percentages" | Two variables, numeric by category; place |
| 6 | "days of the week" | Two variables, numeric by category; time |
| 7 | "months, using airport-day data for all reporting carriers from 2019 and June 2021 through July 2022" | Two variables, numeric by category; time |
| 8 | "to identify which airports, days and months have the highest percentages" | Two variables, category by category; time |
| 9 | "days of the week, and months" | Three variables; time |
| 10 | "large U.S. airports ... using airport-day data ... from 2019 and June 2021 through July 2022" | Three variables; place and time |
| 11 | "the percentage of operated departures ... and the average arrival delay" | One and two variables; missing and unusual values |
| 12 | "the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late and the average arrival delay" | Two variables, numeric by numeric |

## To settle before running

- Averages by group can be taken over airport-days (each airport-day counts once) or over flights (busy days count more). Sub-questions 5-10 use airport-days unless I choose otherwise.
- Sub-question 12 also includes the history variables and scheduled flights. The statement does not name them; the matrix is the starting point for the models in Part 8, and they are not used to answer the descriptive statement.
- Sub-question 8 uses `bad_day`, whose 30% cutoff is from the predictive statement. The descriptive statement says "highest percentages" and does not give a cutoff.
