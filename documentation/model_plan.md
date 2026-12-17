# Model plan (Prompt 8.1), 2026-12-17

Plan only; nothing is fitted. Blanks in the prompt, filled by the assistant at the analyst's request from documentation/proposal.md:
- Predictive problem statement: "The day before each flight date, an airline's operations control manager wants to use the number of flights scheduled, the day of week, the month, and each large U.S. airport's delay history through two days before the flight date (7-day average percentage late, and the percentage late, average delay and cancellation percentage two days before) to forecast two outcomes for each airport on the following day: the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late (regression) and whether 30% or more of them will arrive 15 or more minutes late (bad day: yes or no; classification), so that reserve crews can be staged a day ahead. The analysis covers all reporting carriers' departures from large U.S. airports averaging 50 or more scheduled departures per day, in 2019 and June 2021 through July 2022."
- Moment of prediction: the afternoon of the day before the flight date, when outcomes are complete only through two days before.
- Numeric target: `share_late` (share of operated departures arriving 15+ minutes late).
- Yes-or-no target: `bad_day`, with 1 = share_late 0.30 or more counted as yes (coding recorded in documentation/codebook.md). 8,931 of 58,521 airport-days (15.26%) are yes.

Source: data/processed/airport_days.parquet; correlations from output/tables/eda_12c_all_numeric_correlations.csv, recomputed here with their counts.

## Candidates (the same six for both targets)

Numeric evidence is the correlation r. Categorical evidence is the gap between the highest and lowest group average, with the correlation ratio (how strongly the group averages separate the days, on the same 0-1 scale as |r|).

| # | Candidate | Type | Evidence with share_late (airport-days) | Evidence with bad_day (airport-days) | Known the day before? | Version of the target? |
|---|---|---|---|---|---|---|
| 1 | `share_late_7d_lag2` 7-day average share late, ending 2 days before | numeric | r = 0.39 (58,456) | r = 0.30 (58,456) | Yes | No, but it is the target's own past |
| 2 | `share_late_lag2` Share late, 2 days before | numeric | r = 0.31 (58,510) | r = 0.24 (58,510) | Yes | No, but it is the target's own past |
| 3 | `mean_delay_lag2` Average arrival delay, 2 days before | numeric | r = 0.25 (58,510) | r = 0.19 (58,510) | Yes | No |
| 4 | `flights_scheduled` Scheduled departures that day | numeric | r = 0.11 (58,521) | r = 0.07 (58,521) | Yes (the schedule is set in advance) | No |
| 5 | `day_of_week` Day of week (7 categories) | categorical | Friday 21.47% (8,362) against Tuesday 17.37% (8,433): gap 4.10 points; correlation ratio 0.13 (58,521) | Thursday 17.99% bad (8,360) against Tuesday 11.37% (8,433): gap 6.62 points; ratio 0.07 (58,521) | Yes | No |
| 6 | `month` Month (12 categories) | categorical | June 23.49% (6,660) against September 13.39% (4,435): gap 10.10 points; ratio 0.25 (58,521) | June 22.06% bad (6,660) against September 4.06% (4,435): gap 18.00 points; ratio 0.15 (58,521) | Yes | No |

Also named in the problem statement but not in the six: `cancel_share_lag2` (share cancelled 2 days before), r = 0.12 with share_late and 0.10 with bad_day (58,521 each); known the day before; not a version of the target.

Not in the statement, for the analyst's information: `origin` (airport, 74 categories), EWR 28.51% against HNL 13.39% (791 airport-days each), correlation ratio 0.26 with share_late; EWR 41.47% bad days against HNL 2.78%, ratio 0.23. Known the day before. It would add 73 columns to the model.

## Flags
- Not known at the moment of prediction: none of the six. Ruled out for this reason and not proposed: same-day `mean_delay`, `cancel_share`, `flights_cancelled`, `flights_diverted`, `flights_with_result`.
- Another version of the target: none of the six. `bad_day` must not predict `share_late` (r = 0.77) and `share_late` must not predict `bad_day`; `mean_delay` (r = 0.89) is a same-day outcome. Candidates 1 and 2 are past values of the target; that is allowed because they are known the day before.
- Pairs above 0.8: `share_late_lag2` with `mean_delay_lag2`, r = 0.89 (58,510). Using both makes each slope hard to read. Other pairs among the candidates are 0.61 or less (7-day average with share late 2 days before: 0.61, 58,456). Note also that the 7-day window (8 to 2 days before) already contains the day 2 days before.

## Rows
All six candidates (and `cancel_share_lag2`) together leave 58,456 airport-days with a target; 78 of the 58,534 are left out: 13 with no outcome and 65 more whose 7-day average is missing (a day in its 7-day window had no outcome).

## The analyst's part (not done by the assistant)
- Choose the predictors for each model (at least two each; across the two models at least one categorical and one numeric).
- For every chosen predictor, write one sentence on why it should matter and in which direction, before anything is fitted.
