# EDA Plan

Proposed 2026-11-30. No analysis has been run. "What I expect" holds my own sentences, sorted under the sub-question they fit; my full text is at the end. "What I found" is for me to fill in.

Descriptive problem statement:

> An airline's operations control manager needs to compare the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late and the average arrival delay (minutes, early arrivals counted as negative) across large U.S. airports (averaging 50 or more scheduled departures per day), days of the week, and months, using airport-day data for all reporting carriers from 2019 and June 2021 through July 2022, to identify which airports, days and months have the highest percentages, as a guide for staging reserve crews.

Data: data/processed/airport_days.parquet (58,534 airport-days; definitions in documentation/codebook.md). Every average and percentage will be reported with its count.

## Sub-questions

| Sub-question | Variables involved | Summary or comparison | Chart form | What I expect | What I found |
|---|---|---|---|---|---|
| 1. How is the percentage of operated departures arriving 15 or more minutes late distributed over airport-days? | `share_late` | Number of airport-days and missing; mean, median, standard deviation, quartiles, minimum, maximum; share of airport-days at 0% and at 100% | Histogram with a box plot under it | I expect the percentage of flights arriving 15 or more minutes late to vary across airport-days, with most days having a relatively low percentage of late arrivals and a smaller number experiencing much higher delays. |  |
| 2. How is the average arrival delay distributed over airport-days? | `mean_delay` | The same summary as 1, and the share of airport-days with an average below 0 | Histogram with a box plot under it | I also expect average arrival delay to vary, with some airport-days having negative averages because flights arrive earlier than scheduled and others having positive averages because flights arrive late. |  |
| 3. How are the airport-days spread over airports, days of the week, months and scheduled flights? | `origin`, `day_of_week`, `month`, `year`, `flights_scheduled` | Airport-days per airport, day of week, month and year; mean, median, standard deviation, quartiles, minimum and maximum of scheduled flights | Bar charts for the categories; histogram for scheduled flights | I expect larger airports to have more scheduled departures, but I do not necessarily expect them to have the highest percentage of late flights. |  |
| 4. Do airport-days with a higher percentage late also have a higher average arrival delay? | `share_late`, `mean_delay` | Correlation and number of airport-days; mean delay within tenths of `share_late` | Scatter plot with shaded density (58,521 points) | I expect airport-days with a higher percentage of late flights to generally have higher average arrival delays as well. However, I do not think the relationship will be perfect because a few extremely delayed flights could increase the average delay without greatly changing the overall percentage of flights that are late. |  |
| 5. Which airports have the highest and lowest percentage late and average delay? | `origin`, `share_late`, `mean_delay` | Mean, median and number of airport-days for each of the 74 airports, ranked; the gap between highest and lowest in percentage points and minutes | Ranked dot plot, one dot per airport | I expect larger airports to have more scheduled departures, but I do not necessarily expect them to have the highest percentage of late flights. I think certain airports will consistently experience more delays than others because of differences in airport operations and traffic. |  |
| 6. How do the two outcomes differ by day of the week? | `day_of_week`, `share_late`, `mean_delay` | Mean, median, quartiles and number of airport-days for each day; largest gap in percentage points and minutes | Box plots by day, one panel per outcome | I also expect delays to vary depending on the day of the week and month. For example, busier travel periods may have higher percentages of late arrivals, although I am not sure which specific days or months will be the worst. |  |
| 7. How do the two outcomes differ by month, and is the same month alike in different years? | `month`, `year_month`, `share_late`, `mean_delay` | Mean, median and number of airport-days for each month and each year-month | Line chart over `year_month`, with the gap from December 2019 to June 2021 left open; bar chart by month | I also expect delays to vary depending on the day of the week and month. For example, busier travel periods may have higher percentages of late arrivals, although I am not sure which specific days or months will be the worst. I expect the patterns to differ somewhat between 2019 and June 2021 through July 2022 because these periods may have different travel conditions and flight volumes. |  |
| 8. In which months and on which days of the week is a bad day (30% or more late) most common? | `bad_day`, `month`, `day_of_week` | Number and percentage of airport-days that are bad days for each month, and for each day of week | Stacked bar chart (bad day yes/no) by month and by day | I also expect some days to have unusually high delay percentages, which may be useful to identify when airports could need additional reserve crews. Looking at the 30% bad-day threshold may help identify these particularly difficult days, although this cutoff is mainly connected to the predictive analysis. |  |
| 9. Does the day-of-week pattern hold in every month? | `day_of_week`, `month`, `share_late` | Mean percentage late and number of airport-days for each of the 84 day-and-month cells; whether the highest day is the same in each month | Heat map, day of week by month |  |  |
| 10. Do the same airports rank highest in 2019 and in June 2021 through July 2022? | `origin`, `year`, `share_late` | Each airport's mean percentage late in each period with its number of airport-days; correlation of the two sets of averages; airports that change most | Scatter plot of 2019 against June 2021-July 2022, one dot per airport | I think certain airports will consistently experience more delays than others because of differences in airport operations and traffic. I also want to see whether the same airports experience the most delays in both periods. |  |
| 11. Where are the missing and unusual values, and do they change the averages? | `share_late`, `mean_delay`, `flights_with_result`, `origin`, `year_month` | Airport-days with a missing outcome, with fewer than 10 results and with extreme values, listed by airport and month; averages with and without them | Dot plot of the missing and unusual airport-days by month; table of averages both ways | Finally, I expect the missing-value and unusual-value checks to identify some inconsistencies that may affect the analysis. I also expect some days to have unusually high delay percentages, which may be useful to identify when airports could need additional reserve crews. |  |
| 12. Which numeric variables move together, and with the bad-day target? | `share_late`, `mean_delay`, `bad_day`, `flights_scheduled`, `share_late_7d_lag2`, `share_late_lag2`, `mean_delay_lag2`, `cancel_share_lag2`, `day_of_week`, `month` | Correlation matrix with the number of airport-days behind each pair | Table and heat map of the correlation matrix | I also expect some numeric variables, such as scheduled departures and historical delay measures, to move together. The correlation matrix and heat map should help show which variables have stronger relationships and may be useful for the predictive models. |  |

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

## Decisions and notes

- DECIDED 2026-11-30: averages by group are over airport-days; each airport-day counts once. This applies to every sub-question with averages by group.
- Sub-question 12 also includes the history variables and scheduled flights. The statement does not name them; the matrix is the starting point for the models in Part 8, and they are not used to answer the descriptive statement.
- Sub-question 8 uses `bad_day`, whose 30% cutoff is from the predictive statement. The descriptive statement says "highest percentages" and does not give a cutoff.

## My expectations, in full (2026-11-30)

I expect the percentage of flights arriving 15 or more minutes late to vary across airport-days, with most days having a relatively low percentage of late arrivals and a smaller number experiencing much higher delays. I also expect average arrival delay to vary, with some airport-days having negative averages because flights arrive earlier than scheduled and others having positive averages because flights arrive late.

I expect larger airports to have more scheduled departures, but I do not necessarily expect them to have the highest percentage of late flights. Since the analysis focuses on airport-days rather than individual flights, each airport-day will count equally when comparing averages. I think certain airports will consistently experience more delays than others because of differences in airport operations and traffic.

I also expect delays to vary depending on the day of the week and month. For example, busier travel periods may have higher percentages of late arrivals, although I am not sure which specific days or months will be the worst. I expect the patterns to differ somewhat between 2019 and June 2021 through July 2022 because these periods may have different travel conditions and flight volumes. I also want to see whether the same airports experience the most delays in both periods.

I expect airport-days with a higher percentage of late flights to generally have higher average arrival delays as well. However, I do not think the relationship will be perfect because a few extremely delayed flights could increase the average delay without greatly changing the overall percentage of flights that are late.

I also expect some days to have unusually high delay percentages, which may be useful to identify when airports could need additional reserve crews. Looking at the 30% bad-day threshold may help identify these particularly difficult days, although this cutoff is mainly connected to the predictive analysis.

Finally, I expect the missing-value and unusual-value checks to identify some inconsistencies that may affect the analysis. I also expect some numeric variables, such as scheduled departures and historical delay measures, to move together. The correlation matrix and heat map should help show which variables have stronger relationships and may be useful for the predictive models.
