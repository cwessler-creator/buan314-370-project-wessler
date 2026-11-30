# Proposal: Problem Statements and Viability Scorecard

Caden Wessler, BUAN 314 Final Project. Parts 1 and 2, completed 2026-11-27.

## Problem statements

> **STATUS.** Descriptive: the statement is my own wording (2026-11-29) with three edits suggested by the assistant and accepted by me. Predictive and prescriptive: the statements are my own wording (2026-11-30), with the prescriptive crew-effect edits suggested by the assistant and accepted by me. Prompt 1.4 was run on all three on 2026-11-30; and the edits it led to were suggested by the assistant and accepted by me.

| Version | Decision-maker | Decision or need | Outcome measure (units) | Scope (one row, population, place, period) | Value | Statement |
|---|---|---|---|---|---|---|
| Descriptive | An airline's operations control manager | See where and when departures from large airports run late | Share of departures arriving 15+ minutes late (%); average arrival delay (minutes) | One large U.S. airport on one day; 74 airports averaging 50+ scheduled departures per day; 2019 and June 2021-July 2022 | Shows which airports, days of the week and months most need reserve crews | An airline's operations control manager needs to compare the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late and the average arrival delay (minutes, early arrivals counted as negative) across large U.S. airports (averaging 50 or more scheduled departures per day), days of the week, and months, using airport-day data for all reporting carriers from 2019 and June 2021 through July 2022, to identify which airports, days and months have the highest percentages, as a guide for staging reserve crews. |
| Predictive | Same | Know the day before which airports will have a rough day | Regression: share of departures arriving 15+ minutes late (%). Classification: bad day, yes or no (yes = 30% or more late) | Same; the prediction is made the day before, using outcomes through two days before | Gives a day's warning to stage crews before delays begin | The day before each flight date, an airline's operations control manager wants to use the number of flights scheduled, the day of week, the month, and each large U.S. airport's delay history through two days before the flight date (7-day average percentage late, and the percentage late, average delay and cancellation percentage two days before) to forecast two outcomes for each airport on the following day: the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late (regression) and whether 30% or more of them will arrive 15 or more minutes late (bad day: yes or no; classification), so that reserve crews can be staged a day ahead. The analysis covers all reporting carriers' departures from large U.S. airports averaging 50 or more scheduled departures per day, in 2019 and June 2021 through July 2022. |
| Prescriptive | Same | How many reserve crews to stage at each large airport tomorrow | Forecast late departures (count) | One large airport on one day | Puts a fixed crew pool where delays are most likely | Using the regression's predicted percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late, how many reserve crews should an airline's operations control manager stage at each large U.S. airport (averaging 50 or more scheduled departures per day) for the following day to minimize the number of forecast late-arriving departures remaining after crews are staged? The forecasts cover all reporting carriers in 2019 and June 2021 through July 2022, one airport on one day at a time. The manager has a maximum pool of 20 reserve crews available nationwide and can stage no more than 3 crews at any one airport. For planning purposes, assume the first crew at an airport prevents 10% of its forecast late-arriving departures, the second 6% and the third 3%, where forecast late-arriving departures are the predicted percentage times the flights scheduled (which include flights that are later cancelled or diverted). |

## Variables each statement needs

| Version | Outcome | Drivers | Decision variable |
|---|---|---|---|
| Descriptive | `share_late` (%), `mean_delay` (minutes) | Airport (`Origin`), day of week, month, year | None |
| Predictive | `share_late` (regression); `bad_day` (classification) | Airport's 7-day average share late ending 2 days before; share late 2 days before; average delay 2 days before; cancellation share 2 days before; flights scheduled that day; day of week; month | None |
| Prescriptive | Forecast late departures | Predicted `share_late` for each airport; flights scheduled | Reserve crews staged at each airport for the next day (whole number) |

Assumptions the prescriptive version needs (not in the data): total crews available, 20; maximum per airport, 3; share of an airport's forecast late departures prevented by the first, second and third crew, 10%, 6% and 3%. The first two were set by the analyst and the percentages were suggested by the assistant and accepted 2026-11-30 (replacing a flat 5 per crew, which left many equally good allocations). Test other percentages in the report.

## How the scope was reached

1. **First version: one row per flight.** Predict, the afternoon before, whether each flight arrives 15+ minutes late. The first viability scorecard (Prompt 2.4) failed it on **correlation**. Every variable correlated 0.2 or more with either target was measured during or after the flight (for example `DepDelay` r = 0.96 with `ArrDelay`). The strongest variable known the day before reached only r = 0.16 (the airline's 7-day delay rate ending two days before, with `ArrDel15`).
2. **Rescope chosen: Option A, one row per large airport per day.** Same decision-maker and timing. Aggregating to airport-day lifts the correlation of day-before history with the targets above 0.2 (table below).
3. **Not chosen: Option B, flight-level prediction at takeoff.** It would have passed on correlation, but it gives up the day-ahead warning the decision needs.

## Viability scorecard (airport-day version)

Scored 2026-11-27 from the five downloaded files and the source pages. Recommendation: **go**.

| Criterion | Score (pass / concern / fail) | Evidence | What would resolve it |
|---|---|---|---|
| Access | Pass | All five yearly files downloaded from Kaggle (free account, no payment or permission). | |
| License | Pass | Kaggle page: "License: CC0: Public Domain". Files are 150-310 MB each, above GitHub's 100 MB limit, so the repository carries download instructions instead of the files (Part 4). | |
| Relevance | Pass | Outcome measures come from `ArrDel15` and `ArrDelay`. Both targets (`share_late`, `bad_day`) and several day-before drivers can be built from the file. | |
| Granularity | Pass | One row = one airport on one day, built from flight-level rows; not a national total. | |
| Size | Pass | 58,521 airport-days (74 airports). Building them needs only 6 of the 62 columns. | |
| Variable mix | Pass | Numeric: `share_late`, `mean_delay`, 7-day average share late, flights scheduled. Categorical: airport (74 values), day of week, month. Yes/no: `bad_day` (8,931 bad days, 15.3%). | The 30% cutoff for `bad_day` is my choice; it must be justified in the wrangling log. |
| Correlation | Pass | With `share_late`: 7-day average share late ending 2 days before r = 0.39 (58,456 rows); share late 2 days before r = 0.31 (58,510); average delay 2 days before r = 0.25 (58,510). With `bad_day`: r = 0.30, 0.24, 0.19 for the same three. Not driven by extreme rows: dropping the top 1% of either variable moves r from 0.393 to 0.387. | |
| Documentation | Pass | Kaggle record layout defines 60 of 62 flight columns. Undocumented: `Airline`, `__index_level_0__` (neither is needed). BTS documents day of week as "Monday = 1...Sunday = 7". The airport-day columns are my own and must be defined in the codebook. | |
| Provenance | Pass | Kaggle file traced to BTS TranStats (quotes below). The uploader removed mostly empty columns; record that in data_provenance.md. | |
| Privacy and ethics | Pass | Aggregated to airport-day, so no tail or flight numbers remain. No personal names or contact details. Downloaded normally under CC0. | |
| Room to grow | Concern | The lever (reserve crews per airport per day) is not in the data, and no public source has crew counts. | State the crew pool, per-airport cap and late departures avoided per crew as explicit assumptions, and test how the allocation changes when they change. |

### Source quotes for license and provenance

- License, https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022: "License: CC0: Public Domain".
- Re-upload, same page: "The data contained in the compressed file has been extracted from the Marketing Carrier On-Time Performance (Beginning January 2018) data table of the "On-Time" database from the TranStats data library."
- Original publisher, https://www.transtats.bts.gov/Tables.asp?QO_VQ=EFD: "Includes scheduled and actual departure and arrival times, canceled and diverted flights, taxi-out and taxi-in times, causes of delay and cancellation, air time, and non-stop distance. Use Download for individual flight data."
- Who collects it, https://www.bts.gov/topics/airlines-and-airports/understanding-reporting-causes-flight-delays-and-cancellations: "In 2018, BTS began collecting on-time data on marketing carrier networks, which include mainline carriers and branded code share partners."

The three BTS quotes were taken from web search results, not from the opened pages. Open each address and confirm the wording before citing.
