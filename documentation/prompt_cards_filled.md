# Every prompt card, with its blanks filled in

Made 2026-12-18 at the analyst's request; Prompts 1.3 to 3.1 added the same day from the cards the analyst pasted. Each card is in its original wording; every blank that was in [BRACKETS] is replaced by the value that was actually used, in **bold**. Cards with no blanks are copied as they were. The prompt log (documentation/prompt_log.md) is unchanged and still records each card as it was sent.

Sources of the fills: the prompt log's summaries, documentation/proposal.md, data_provenance.md, cleaning_plan.md, eda_plan.md, figure_standards.md, model_plan.md, model_interpretation.md, output/tables/model_scenarios.csv and scripts/01_download_data.py.

| # | Log entry | Date | Card | Blanks filled |
|---|---|---|---|---|
| 1 | 1 | 2026-11-27 | Prompt 1.3 · Three versions of the problem statement | 2 |
| 2 | 2 | 2026-11-27 | Prompt 1.4 · Check the statements against the five parts | 1 |
| 3 | not logged | 2026-11-27 (not logged) | Prompt 2.1 · Search for data sets | 5 |
| 4 | 3 | 2026-11-27 | Prompt 2.2 · Read the file and report | 5 |
| 5 | 4 | 2026-11-27 | Prompt 2.3 · Correlation matrix | 4 |
| 6 | 5 | 2026-11-27 | Prompt 2.4 · Viability scorecard (flight-level) | 2 |
| 7 | 7 | 2026-11-27 | Prompt 2.4 · Viability scorecard (airport-day), rerun | 2 |
| 8 | 8 | 2026-11-27 | Prompt 3.1 · Folder layout and README | 3 |
| 9 | 10 | 2026-11-27 to 2026-11-28 | Prompt 3.2 · Git and GitHub | none (no blanks) |
| 10 | 11 | 2026-11-28 | End-of-day commit check | none (no blanks) |
| 11 | 12 | 2026-11-28 | Something broke: restore a file | 3 |
| 12 | 13 | 2026-11-28 | Download script and provenance | 5 |
| 13 | 16 | 2026-11-28 | Provenance fields | none (no blanks) |
| 14 | 20 | 2026-11-29 | Before joining (adapted to an append) | 3 |
| 15 | 26 | 2026-11-29 | Data audit | 2 |
| 16 | 31 | 2026-11-29 | Cleaning plan | 1 |
| 17 | 40 | 2026-11-30 | Cleaning script | none (no blanks) |
| 18 | 46 | 2026-11-30 | Codebook | none (no blanks) |
| 19 | 53 | 2026-11-30 | Prompt 1.4 · Rerun on your own statements | 1 |
| 20 | 56 | 2026-11-30 | Validation script | 1 |
| 21 | 60 | 2026-11-30 | EDA sub-questions | 1 |
| 22 | 62 | 2026-11-30 | Exploration script | none (no blanks) |
| 23 | 67 | 2026-11-30 | Alternative explanations | 2 |
| 24 | 75 | 2026-11-30 | Correlation matrix after cleaning | 3 |
| 25 | 77 | 2026-11-30 | Prompt 7.1 · One style and one palette | 1 |
| 26 | 79 | 2026-12-02 | Prompt 7.1 · pasted again | 1 |
| 27 | 80 | 2026-12-02 | Figure prompt · figure 5 | 6 |
| 28 | 80 | 2026-12-02 | Figure prompt · figure 6 | 6 |
| 29 | 80 | 2026-12-02 | Figure prompt · figure 7 | 6 |
| 30 | 80 | 2026-12-02 | Figure prompt · figure 10 | 6 |
| 31 | 92 | 2026-12-17 | Figure review | 2 |
| 32 | 94 | 2026-12-17 | Interaction trial | 4 |
| 33 | 96 | 2026-12-17 | Interactive plan | 2 |
| 34 | 98 | 2026-12-17 | Part 7 checkpoint | none (no blanks) |
| 35 | 100 | 2026-12-17 | Prompt 8.1 · Plan the two models | 5 |
| 36 | 102 | 2026-12-17 | Prompt 8.2 · Regression model | 2 |
| 37 | 103 | 2026-12-17 | Prompt 8.3 · Classification model | 3 |
| 38 | 104 | 2026-12-17 | Prompt 8.4 · Scenario predictions | 3 |
| 39 | 105 | 2026-12-17 | Prompt 8.5 · Check the interpretation | 1 |
| 40 | 106 | 2026-12-17 | Part 8 checkpoint | none (no blanks) |
| 41 | 110 | 2026-12-17 | Prompt 9.1 · Master script and README | 1 |
| 42 | 111 | 2026-12-17 | Software versions | 1 |
| 43 | 112 | 2026-12-17 | Fresh-copy reproducibility check | none (no blanks) |
| 44 | 114 | 2026-12-17 | Part 9 checkpoint | none (no blanks) |
| 45 | 117 | 2026-12-17 | Prompt 10.1 · Typeset my draft | 1 |
| 46 | 120 | 2026-12-18 | Number audit | none (no blanks) |

## 1. Prompt 1.3 · Three versions of the problem statement

Prompt log entry 1, 2026-11-27.

Context: My research question is: **Using only information available the afternoon before departure, can we predict which U.S. domestic flights will arrive 15 or more minutes late, and which factors (airline, airport, route, time of day, day of week and season) drive that risk?**. The decision-maker is **an airline's operations control manager, who decides each afternoon where to stage reserve crews and spare aircraft, and which tight passenger connections to protect, for the next day's flights**. A business problem statement, as my course defines it, names five things: the decision-maker, the decision or need, the outcome measure with units, the scope (what one row is, which population, place and period), and the value of knowing the answer.

Ask: Draft three versions of the problem statement for the same decision-maker and the same data: descriptive (what happened), predictive (what could happen) and prescriptive (what should be done). Under each, list the variables it would need: the outcome, the likely drivers, and for the prescriptive version the decision variable.

Constraints: One or two sentences each. The descriptive version must be answerable by summarizing and charting historical data, with no forecasting. The predictive version must have two sub-specifications, a regression problem with a numeric target and a classification problem with a binary (yes or no) target, and must name the moment the prediction is made. The prescriptive version must name a decision the decision-maker controls, an objective, and at least one constraint.

Verify: Finish with a table: the five parts as rows, the three versions as columns, and the words from each statement that fill each cell. Mark any empty cell.

*Note:* Filled with the values the analyst pasted on 2026-12-18.

## 2. Prompt 1.4 · Check the statements against the five parts

Prompt log entry 2, 2026-11-27.

Context: Here are my three problem statements in my own words: 

**Descriptive: An airline's operations control manager needs to see how the share of U.S. domestic flights arriving 15+ minutes late (%) and the average arrival delay (minutes) differed by airline, origin airport, route, departure hour, day of week and month, across individual scheduled flights in 2019 and June 2021–July 2022. Knowing where and when delays concentrated shows the manager which hubs and time slots most need reserve crews and spare aircraft.**

**Predictive: Each afternoon, using only the next day's schedule, the calendar and delay history through that afternoon, the operations control manager wants two estimates for every U.S. domestic flight scheduled the next day, from a model trained on flights from 2019 and June 2021–July 2022: how many minutes late the flight will arrive (regression), and whether it will arrive 15+ minutes late, yes or no (classification). These day-ahead estimates let the manager stage reserves and protect connections before delays begin.**

**Prescriptive: Given tomorrow's predicted flight delays, how many reserve crews should the operations control manager stage at each hub airport to minimize total predicted arrival delay minutes across the network, using no more than the fixed number of reserve crews available and a set maximum at any one hub? Putting a fixed reserve pool where predicted delays are highest cuts missed connections without adding crews.**



Ask: Check each statement against the five parts. List every vague word (for example "improve," "optimize," "insights," "factors," "performance") and say what measurable thing should replace it. Say whether a classmate could tell from each statement what one row of the data would be.

Constraints: List problems only. Do not rewrite the statements for me.

Verify: End with a count of problems per statement, so I can see whether my next draft is better.

*Note:* Filled with the values the analyst pasted on 2026-12-18. These are the flight-level statements that the rescope to airport-days (Prompt 2.4) later replaced.

## 3. Prompt 2.1 · Search for data sets

Not in the prompt log (run in the claude.ai chat, 2026-11-27).

Context: My three business problem statements are: 

**Descriptive: An airline's operations control manager needs to see how the share of U.S. domestic flights arriving 15+ minutes late (%) and the average arrival delay (minutes) differed by airline, origin airport, route, departure hour, day of week and month, across individual scheduled flights in 2019 and June 2021–July 2022. Knowing where and when delays concentrated shows the manager which hubs and time slots most need reserve crews and spare aircraft.**

**Predictive: Each afternoon, using only the next day's schedule, the calendar and delay history through that afternoon, the operations control manager wants two estimates for every U.S. domestic flight scheduled the next day, from a model trained on flights from 2019 and June 2021–July 2022: how many minutes late the flight will arrive (regression), and whether it will arrive 15+ minutes late, yes or no (classification). These day-ahead estimates let the manager stage reserves and protect connections before delays begin.**

**Prescriptive: Given tomorrow's predicted flight delays, how many reserve crews should the operations control manager stage at each hub airport to minimize total predicted arrival delay minutes across the network, using no more than the fixed number of reserve crews available and a set maximum at any one hub? Putting a fixed reserve pool where predicted delays are highest cuts missed connections without adding crews.**

 The ideal data set has one row per **scheduled U.S. domestic flight**, covers **flights between U.S. airports in 2019 and June 2021–July 2022**, and includes **arrival delay in minutes and whether the flight arrived 15 or more minutes late** plus variables such as **airline, origin airport, destination airport, scheduled departure and arrival times, day of week, month, flight distance and scheduled flight time**. It needs roughly 500 rows or more, at least three numeric variables, and at least two categorical variables, one of which has two categories or can be reduced to two.

Ask: Search the web for publicly downloadable data sets that fit. Give me up to six in a table: name, original publisher, address of the page you visited, file format, approximate rows and columns, what one row is, period covered, license, and whether a data dictionary exists. Then rank them for my descriptive statement and say in one line what each lacks.

Constraints: List only sources you found in this search, with the address you opened. Write "not stated" wherever the page does not give a row count or a license; do not estimate. Prefer the original publisher. If a candidate is a re-upload on a sharing site, find the original and list that. Exclude simulated or synthetic data.

Verify: For each candidate, tell me the title and publisher name I should see when I open the link, so I can confirm the page exists and matches your description.

*Note:* Filled with the values the analyst pasted on 2026-12-18. This card is not in the prompt log: it was run in the claude.ai chat and never logged.

## 4. Prompt 2.2 · Read the file and report

Prompt log entry 3, 2026-11-27.

Context: I downloaded **Combined_Flights_2018.parquet, Combined_Flights_2019.parquet, Combined_Flights_2020.parquet, Combined_Flights_2021.parquet and Combined_Flights_2022.parquet** from **https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022** into this folder, with its data dictionary **the record layout in readme.html on that same Kaggle page**. I am deciding whether it can support these problem statements: 

**Descriptive: An airline's operations control manager needs to see how the share of U.S. domestic flights arriving 15+ minutes late (%) and the average arrival delay (minutes) differed by airline, origin airport, route, departure hour, day of week and month, across individual scheduled flights in 2019 and June 2021–July 2022. Knowing where and when delays concentrated shows the manager which hubs and time slots most need reserve crews and spare aircraft.**

**Predictive: Each afternoon, using only the next day's schedule, the calendar and delay history through that afternoon, the operations control manager wants two estimates for every U.S. domestic flight scheduled the next day, from a model trained on flights from 2019 and June 2021–July 2022: how many minutes late the flight will arrive (regression), and whether it will arrive 15+ minutes late, yes or no (classification). These day-ahead estimates let the manager stage reserves and protect connections before delays begin.**

**Prescriptive: Given tomorrow's predicted flight delays, how many reserve crews should the operations control manager stage at each hub airport to minimize total predicted arrival delay minutes across the network, using no more than the fixed number of reserve crews available and a set maximum at any one hub? Putting a fixed reserve pool where predicted delays are highest cuts missed connections without adding crews.**



Ask: Using **Python**, read the file and report: number of rows and columns; each column's name, type and share of missing values; the earliest and latest date; the number of distinct values in each categorical column; and five sample rows. State how many variables are numeric, how many are categorical, and which categorical variables have exactly two categories. Tell me what one row represents and test whether the column or columns that should identify a row are unique. Then map every variable my three statements need to a column in the file, or write "absent."

Constraints: Read only. Do not clean, rename, filter or save anything. Do not guess what a column means: quote the data dictionary, or write "undocumented."

Verify: Show the row count next to the count stated on the source page. Show the result of the uniqueness test as a number of duplicated identifiers.

*Note:* Filled with the values the analyst pasted on 2026-12-18.

## 5. Prompt 2.3 · Correlation matrix

Prompt log entry 4, 2026-11-27.

Context: You have just inspected **Combined_Flights_2018.parquet, Combined_Flights_2019.parquet, Combined_Flights_2020.parquet, Combined_Flights_2021.parquet and Combined_Flights_2022.parquet**. My numeric target is **`ArrDelay` (arrival delay, minutes)**. My yes-or-no target is **`ArrDel15`**, where **arriving 15 or more minutes late (ArrDel15 = 1)** counts as yes.

Ask: Build the correlation matrix of all numeric variables, adding my yes-or-no target coded 1 for yes and 0 for no, and any other two-category variable coded the same way. Show the matrix rounded to two decimals. Then list, for each of my two targets, the five variables most strongly correlated with it, with the correlation and the number of rows used.

Constraints: Read only: create the 0 and 1 columns in memory and save nothing. Use only rows where both variables are present. Leave identifier columns out. Do not describe any correlation as causal.

Verify: For the strongest correlation with each target, show a scatter plot or a table of group averages, so I can see that it is not produced by a few extreme rows.

*Note:* These are the flight-level targets used at the time; after the rescope to airport-days they became `share_late` and `bad_day`.

## 6. Prompt 2.4 · Viability scorecard (flight-level)

Prompt log entry 5, 2026-11-27.

Context: You have inspected **Combined_Flights_2018.parquet, Combined_Flights_2019.parquet, Combined_Flights_2020.parquet, Combined_Flights_2021.parquet and Combined_Flights_2022.parquet** and built its correlation matrix. My course scores a data source on eleven criteria: access, license, relevance, granularity, size, variable mix, correlation, documentation, provenance, privacy and ethics, and room to grow into prescriptive work. **the course's scorecard table (its text was not saved; the eleven criteria are the ones named in this sentence, and the scored airport-day table is in documentation/proposal.md)**

Ask: Score each criterion pass, concern or fail, with the evidence from the file or the source page. Then recommend one of: go, rescope, or no-go. If you recommend rescope, propose two revised versions of my descriptive and predictive problem statements that this data set can support, and say what each gives up.

Constraints: Every "concern" must say what would resolve it. Do not soften a fail. The decision is mine; give me the evidence.

Verify: For license and provenance, quote the sentence on the source page you relied on, with its address.

## 7. Prompt 2.4 · Viability scorecard (airport-day), rerun

Prompt log entry 7, 2026-11-27.

Context: You have inspected **Combined_Flights_2018.parquet, Combined_Flights_2019.parquet, Combined_Flights_2020.parquet, Combined_Flights_2021.parquet and Combined_Flights_2022.parquet, grouped into 58,521 airport-days at the 74 large airports** and built its correlation matrix. My course scores a data source on eleven criteria: access, license, relevance, granularity, size, variable mix, correlation, documentation, provenance, privacy and ethics, and room to grow into prescriptive work. **the course's scorecard table (its text was not saved; the eleven criteria are the ones named in this sentence, and the scored airport-day table is in documentation/proposal.md)**

Ask: Score each criterion pass, concern or fail, with the evidence from the file or the source page. Then recommend one of: go, rescope, or no-go. If you recommend rescope, propose two revised versions of my descriptive and predictive problem statements that this data set can support, and say what each gives up.

Constraints: Every "concern" must say what would resolve it. Do not soften a fail. The decision is mine; give me the evidence.

Verify: For license and provenance, quote the sentence on the source page you relied on, with its address.

*Note:* Same card, rerun after you chose Option A (one row per large airport per day).

## 8. Prompt 3.1 · Folder layout and README

Prompt log entry 8, 2026-11-27.

Context: This empty folder will hold my BUAN 314-370 course project: an exploratory data analysis in **Python** that must be fully reproducible. I am not a programmer; you will write and run the code. The folder layout I need is: **data/raw, data/processed, scripts, output/tables, output/figures, documentation, docs, report/static, presentation and scratch (the course's layout as created in the first commit; the pasted text itself was not saved)**.

Ask: Create that folder layout. Create a README with my project title **BUAN 314 Final Project**, my name, and placeholders for the links to my reports and video. Create an ignore file for Git that keeps out temporary files, a scratch folder for quick trials, operating-system clutter, any file holding passwords or keys, and any file over 50 MB. Start each documentation file with a title and an empty table with the right column headings.

Constraints: Create nothing outside this folder. Do not write analysis code yet.

Verify: Show me the folder tree when you are done, and the headings you put in each documentation file.

## 9. Prompt 3.2 · Git and GitHub

Prompt log entry 10, 2026-11-27 to 2026-11-28.

Prompt 3.2. 

Context: "This project folder is not under version control yet. I have a GitHub account with the username cwessler-creator. I have never used Git." 

Ask: "Put this folder under Git, make the first commit, create a public repository on my GitHub account named buan314-370-project-wessler, and push. If my computer is not signed in to GitHub, walk me through signing in one step at a time and wait for me after each step. Set my Git commit email to my GitHub private no-reply address, not my personal email. Also run: git config core.hooksPath .githooks" 

Constraints: "Tell me what you are about to create on GitHub and wait for my yes. Before committing, list any file larger than 50 MB and leave it out. Explain each step in one plain sentence." 

Verify: "Give me the repository's web address. Confirm that nothing is left uncommitted and that GitHub holds the same commit as my computer."

## 10. End-of-day commit check

Prompt log entry 11, 2026-11-28.

Context: "I am finishing for today." 

Ask: "List every file created or changed since the last commit. Check that the wrangling log, codebook and prompt log reflect today's work and fix any gaps. Then commit and push." 

Constraints: "Show me the commit message before you commit. It must say what changed and why, in a sentence a classmate would understand." 

Verify: "Tell me the date and message of the latest commit on GitHub, and three bullet points on where to pick up next time."

## 11. Something broke: restore a file

Prompt log entry 12, 2026-11-28.

Context: "Something broke: **nothing; nothing had broken (the card was sent to see what it does)**. It was working **not needed**." 

Ask: "Show me the last ten commits with dates and messages. Tell me which files changed between the last working commit and now. Then propose how to restore **not needed** to its last working version." 

Constraints: "Change nothing until I approve the plan. Do not erase or rewrite earlier commits; the restore must be a new commit." 

Verify: "After restoring, rerun the step that failed and show me that it works."

*Note:* These blanks were never filled at the time, because nothing was broken. The fills say so; no other value would be true.

## 12. Download script and provenance

Prompt log entry 13, 2026-11-28.

Context: "My data source is **the Kaggle dataset "Flight Status Prediction" (Combined_Flights_2018.parquet to Combined_Flights_2022.parquet)**, published by **Rob Mulla on Kaggle (original publisher: U.S. Bureau of Transportation Statistics, TranStats)**. The landing page is **https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022** and the file address is **https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/{file name}**. Its data dictionary is at **https://www.kaggle.com/api/v1/datasets/download/robikscube/flight-delay-dataset-20182022/readme.html**." 

Ask: "Write the first numbered script. It downloads the data file and the data dictionary into data/raw under their original names, then writes to documentation/data_provenance.md: the addresses, the date and time, each file's size and checksum, and the rows and columns of the data file. Run it." 

Constraints: "Never edit a raw file. If the file is already present with the same checksum, do not download it again. If the download cannot be scripted because the site needs a click-through or a sign-in, stop, tell me exactly what to click, and record those manual steps in the provenance file after I place the file in data/raw. No passwords or keys in the script." 

Verify: "Show the row count beside the count stated on the publisher's page. Show the first five rows so I can compare them with the file opened in a spreadsheet."

*Note:* The file address stands for each of the five Combined_Flights_YEAR.parquet files at the same address pattern; the data dictionary is the dataset's readme.html.

## 13. Provenance fields

Prompt log entry 16, 2026-11-28.

Context: "documentation/data_provenance.md has the download facts. My course requires these fields as well:" (course table of fields pasted: Source and publisher; Address and date; Version; License and citation; How obtained; File facts; What it covers; Known limits). 

Ask: "Read the publisher's landing page and documentation and fill in the remaining fields. Add a suggested citation in the publisher's preferred form." 

Constraints: "For every field, quote or point to the sentence on the publisher's page that supports it. Where you cannot find support, write UNVERIFIED and leave it for me. Do not fill gaps from general knowledge." 

Verify: "List the fields marked UNVERIFIED and where I might look to settle each one."

## 14. Before joining (adapted to an append)

Prompt log entry 20, 2026-11-29.

"insetad of a join which I am being prompted top use we should merge eveything into one table, using an append." 

Context: "I have two raw tables: **Combined_Flights_2018.parquet: one row is one scheduled flight in 2018** and **Combined_Flights_2019.parquet to Combined_Flights_2022.parquet: one row is one scheduled flight in each later year**. I want to add **all the rows of B, with the same 10 columns (an append, not a join): FlightDate, Operating_Airline, Flight_Number_Operating_Airline, Origin, Dest, CRSDepTime, ArrDelay, ArrDel15, Cancelled, Diverted** from B to A." 

Ask: "Before joining anything, tell me: which column or columns link the tables; whether those values are unique in each table; the relationship that implies (one-to-one, many-to-one, or many-to-many); how many rows of A have no match in B, and of B in A; and how many rows the joined table should have." 

Constraints: "Report only; do not join yet. If the relationship is many-to-many, stop and explain why that would multiply rows." 

Verify: "After I approve, perform the join in a script and show rows before, rows after, and the expected count side by side."

*Note:* You asked for an append instead of a join, so table B is the four later yearly files and the rows are stacked under A.

## 15. Data audit

Prompt log entry 26, 2026-11-29.

Context: "The raw data are in data/raw with their data dictionary. One row should be **one scheduled flight on one date**, identified by **FlightDate, Operating_Airline, Flight_Number_Operating_Airline, Origin, Dest and CRSDepTime**." 

Ask: "Profile every column and save the result as documentation/data_audit.md: type, share missing, number of distinct values; for numeric columns the minimum, median, mean and maximum; for categorical columns the most common values and their counts. Then list every problem you see, with counts: duplicated identifiers, impossible or implausible values, categories spelled more than one way, dates outside the stated period, columns stored as the wrong type, and columns the data dictionary does not explain." 

Constraints: "Report only. Fix nothing, drop nothing, save no new data file." 

Verify: "For each problem, show three example rows so I can see it for myself."

## 16. Cleaning plan

Prompt log entry 31, 2026-11-29.

Context: "You have audited the raw data. My descriptive problem statement is: The operations control manager needs to understand how the percentage of operated departures arriving 15 or more minutes late and the average arrival delay (minutes) differ across large U.S. airports (averaging 50 or more scheduled departures per day), days of the week, and months, using airport-day data from 2019 and June 2021 through July 2022, to identify where and when delays are most common, as a guide for staging reserve crews. . The variables that matter most are **the outcomes `share_late` (%), `mean_delay` (minutes) and `bad_day`; the main drivers airport, day of week and month, and for prediction the 7-day average share late ending 2 days before, the share late, average delay and cancellation share 2 days before, and the flights scheduled that day**." 

Ask: "Propose a numbered cleaning plan as a table: the problem, the evidence, at least two ways to handle it, the one you recommend and why, and how many rows or values each option would affect. Include steps to rename columns clearly, set types, and create any new variables my analysis needs." 

Constraints: "Do not carry out any step. For missing or implausible values, always include the option of keeping the row and marking the value as missing, next to the option of dropping the row." 

Verify: "Add a last column, "My decision," left blank for me to fill in."

## 17. Cleaning script

Prompt log entry 40, 2026-11-30.

Context: "Here is the cleaning plan with my decision on every row:" (21-row table pasted: A for every step except step 20, B). 

Ask: "Write the cleaning script. It reads the raw file, applies only the steps I approved, in order, and writes the result to data/processed. After each step it reports rows before and after. Add one row per step to documentation/wrangling_log.md. Run it." 

Constraints: "No step that is not in the approved plan. No silent changes: if a step affects a different number of rows than the plan predicted, stop and tell me." 

Verify: "Show the accounting: rows in the raw file, minus rows removed at each step, equals rows in the processed file."

## 18. Codebook

Prompt log entry 46, 2026-11-30.

Context: "The processed data are in data/processed. The publisher's data dictionary is in data/raw." 

Ask: "Write documentation/codebook.md with one row per variable in the processed data: name, plain-English label, type, units, allowed values or range, share missing, the raw column or columns it comes from, how it was transformed, and notes." 

Constraints: "Take each definition from the publisher's data dictionary and say where. Where the dictionary is silent, write UNDOCUMENTED and leave the label for me. Compute the ranges and missing shares from the processed file; do not copy them from the dictionary." 

Verify: "Confirm that the number of rows in the codebook equals the number of columns in the processed file, and list any variable whose observed values fall outside its stated range.r"

## 19. Prompt 1.4 · Rerun on your own statements

Prompt log entry 53, 2026-11-30.

Context: Here are my three problem statements in my own words: **Descriptive: The operations control manager needs to understand how the percentage of operated departures arriving 15 or more minutes late and the average arrival delay (minutes) differ across large U.S. airports (averaging 50 or more scheduled departures per day), days of the week, and months, using airport-day data from 2019 and June 2021 through July 2022, to identify where and when delays are most common, as a guide for staging reserve crews. Predictive: The day before each flight date, the manager wants to use the flight schedule and each large U.S. airport's delay history through two days before the flight date to forecast two outcomes for the following day: the percentage of operated departures arriving 15 or more minutes late (regression) and whether 30% or more of operated departures will arrive late (bad day: yes or no; classification). The analysis focuses on large U.S. airports averaging 50 or more scheduled departures per day. Prescriptive: Using the predicted percentage of operated departures arriving 15 or more minutes late, how many reserve crews should the manager stage at each large U.S. airport for the following day to minimize the number of forecast late departures remaining after crews are staged? The manager has a maximum pool of 20 reserve crews available nationwide and can stage no more than 3 crews at any one airport. For planning purposes, assume the first crew at an airport prevents 10% of its forecast late departures, the second 6% and the third 3%, where forecast late departures are the predicted percentage times the flights scheduled.**.

Ask: Check each statement against the five parts. List every vague word (for example "improve," "optimize," "insights," "factors," "performance") and say what measurable thing should replace it. Say whether a classmate could tell from each statement what one row of the data would be.

Constraints: List problems only. Do not rewrite the statements for me.

Verify: End with a count of problems per statement, so I can see whether my next draft is better.

*Note:* Your three statements as they stood when the check was run (documentation/proposal.md at commit 0cdd067, 2026-11-30). You accepted edits after the check; the current wording is in documentation/proposal.md.

## 20. Validation script

Prompt log entry 56, 2026-11-30.

Context: "The processed data and codebook are complete." 

Ask: "Write a validation script that stops with a clear message if any of these is false: the identifier is unique; the row count equals **58,534**; every numeric variable lies inside its codebook range; every categorical variable takes only its codebook values; the row accounting from the wrangling log adds up. Run it." 

Constraints: "The script only checks; it changes nothing. If a test fails, report it and do not adjust the test to make it pass." 

Verify: "Show the list of tests with pass or fail beside each one."

## 21. EDA sub-questions

Prompt log entry 60, 2026-11-30.

Context: "My descriptive problem statement is: **The operations control manager needs to understand how the percentage of operated departures arriving 15 or more minutes late and the average arrival delay (minutes) differ across large U.S. airports (averaging 50 or more scheduled departures per day), days of the week, and months, using airport-day data from 2019 and June 2021 through July 2022, to identify where and when delays are most common, as a guide for staging reserve crews.**. The processed data and codebook are in this project." 

Ask: "Propose 10 to 12 sub-questions that together answer the statement. Save them as a table in documentation/eda_plan.md with these columns: sub-question, variables involved, the summary or comparison that would answer it, the chart form that would show it, "what I expect" and "what I found."" 

Constraints: "Every sub-question must trace to words in my problem statement. Cover one-variable, two-variable and three-variable questions, and time or place if available. Run no analysis. Leave the last two columns blank." 

Verify: "For each sub-question, name the part of the problem statement it serves."

*Note:* Filled with the descriptive statement as saved at the time (2026-11-29). It was edited later the same day (2026-11-30, after Prompt 1.4); the current wording is in documentation/proposal.md.

## 22. Exploration script

Prompt log entry 62, 2026-11-30.

Context: "documentation/eda_plan.md holds my approved sub-questions and my expectations." 

Ask: "Write the exploration script. For each sub-question it computes the summary table that answers it and saves the table in output/tables under a name that matches the sub-question number. Run it and show me each table." 

Constraints: "Numbers only; no interpretation and no charts yet. Show the count behind every mean, median and percentage. Flag any group with fewer than 30 rows. Use the variable labels from the codebook in the table headings." 

Verify: "For two tables of my choosing, show me how to recompute one cell by filtering the processed data in a spreadsheet."

## 23. Alternative explanations

Prompt log entry 67, 2026-11-30.

Context: "For sub-question **1 to 12 (all twelve)** the table is in output/tables. My interpretation is: **the interpretations you pasted on 2026-11-30, given in full below**." 

Ask: "Give me the three strongest alternative explanations for this pattern. Consider a third variable driving both, how rows came to be in the data, small groups, a few extreme values, and how the variable was measured. For each, name one check on my data that would tell the explanations apart." 

Constraints: "Do not rewrite my interpretation. Do not tell me it is good. Run a check only if I ask." 

Verify: "Say which of my words claim more than the table shows, for example "causes," "leads to" or "because.""

*Note:* You sent your interpretations for all 12 sub-questions in one later message. They are in full here:

> 1. How is the percentage of flights arriving 15+ minutes late distributed?
> Main results (Table 1):
> - 58,534 airport-days in total.
> - 13 airport-days have missing outcomes, leaving 58,521 usable observations.
> - Mean: 19.56%.
> - Median: 16.96%.
> - Standard deviation: 11.72 percentage points.
> - Middle 50% of airport-days fall between 11.43% and 24.78%.
> - Range: 0% to 100%.
> What this tells you: The typical airport-day had roughly 17% of operated departures arriving at least 15 minutes late. The mean being higher than the median suggests that some airport-days with especially high delay percentages pull the average upward.
> Worth thinking about: The distribution has considerable variation. Some airport-days have very few late arrivals, while others have a much larger share. That supports looking beyond one overall average to identify particular airports and periods with more delays.
> 2. How is average arrival delay distributed?
> Main results (Table 2):
> - Mean average arrival delay: 5.91 minutes.
> - Median: 2.94 minutes.
> - Standard deviation: 13.97 minutes.
> - Middle 50%: −2.59 to 10.67 minutes.
> - Minimum: −25.75 minutes.
> - Maximum: 290.91 minutes.
> - 36.76% of airport-days had a negative average delay.
> What this tells you: The typical airport-day had a relatively small positive average delay, but there were some airport-days with extremely high average delays. The negative values mean flights arrived early on average, not that the data is necessarily incorrect.
> Worth thinking about: The mean is almost twice the median, which suggests unusually delayed airport-days are pulling the average upward. It is useful to discuss both statistics rather than relying only on the mean.
> 3. How are observations spread across airports, days, months, and scheduled flights?
> Main results (Tables 3a–3e):
> - Airports: 74 airports, with 791 airport-days for each airport.
> - Scheduled departures: ORD averaged 976.70 per day, ATL 974.95, and DFW 809.41. ELP averaged 50.14.
> - Days of the week: Each day has approximately 8,300–8,400 airport-days.
> - Months: The number of observations varies by month. June has 6,660 and July has 6,882, while February has 4,144.
> - Years: 27,010 observations are from 2019, 15,836 from 2021, and 15,688 from 2022.
> - Scheduled departures per airport-day: Mean of 235.41; median of 151; range of 23–1,268.
> What this tells you: The dataset is balanced across airports and fairly evenly distributed across days of the week. However, the monthly and yearly observation counts differ because the analysis uses selected time periods rather than a complete set of calendar years.
> Worth thinking about: Each airport-day counts as one observation, regardless of how many flights the airport handled. This means a day at a smaller airport has the same weight as a day at a much busier airport when calculating the overall averages. Scheduled departures provide context for that difference.
> 4. Do airport-days with a higher percentage of late flights also have higher average arrival delays?
> Main results (Tables 4a–4b):
> - Correlation between percentage late and average arrival delay: 0.89.
> - Airport-days with less than 10% late flights averaged −6.55 minutes.
> - Airport-days with 20–30% late flights averaged 10.17 minutes.
> - Airport-days with 40–50% late flights averaged 31.22 minutes.
> - Airport-days with 80–90% late flights averaged 99.04 minutes.
> What this tells you: There is a strong positive relationship between the two outcomes. As the percentage of late flights increases, average arrival delay generally increases as well.
> Worth thinking about: This is a strong relationship, but the two measures are not identical. The percentage late measures how many flights were late, while average delay measures how many minutes flights were early or late on average. A small number of extremely delayed flights can affect the average delay substantially.
> 5. Which airports have the highest and lowest delay levels?
> Main results (Tables 5a–5b):
> Measure ; Highest ; Lowest
> Mean percentage late ; EWR: 28.51% ; HNL: 13.39%
> Mean arrival delay ; EWR: 14.42 min ; ANC: 0.82 min
> - EWR had the highest average for both measures.
> - The difference between EWR and HNL was 15.12 percentage points in the percentage of late flights.
> - The difference between EWR and ANC was 13.59 minutes in average arrival delay.
> What this tells you: Delay levels differ substantially across airports. EWR stands out as having the highest average delay levels, while HNL and ANC are at the low end for the two different measures.
> Worth thinking about: The airports with the lowest results are not the same for both measures. Also, these are averages over the full period, so they do not mean that EWR was the worst airport every single day.
> 6. How do delays differ by day of the week?
> Main results (Tables 6a–6b):
> Measure ; Highest day ; Lowest day
> Mean percentage late ; Friday: 21.47% ; Tuesday: 17.37%
> Mean arrival delay ; Thursday: 7.78 min ; Tuesday: 3.37 min
> - The Friday-to-Tuesday difference in percentage late is 4.10 percentage points.
> - The Thursday-to-Tuesday difference in average arrival delay is 4.42 minutes.
> What this tells you: Tuesday had the lowest average for both measures, while Thursday and Friday had some of the highest delay levels.
> Worth thinking about: The two measures do not identify exactly the same worst day. Friday had the highest percentage of late flights, but Thursday had the highest average arrival delay. That is another example of why both measures are useful.
> 7. How do delays differ by month and year?
> Main results (Tables 7a–7d):
> - June had the highest mean percentage late: 23.49%.
> - September had the lowest: 13.39%.
> - June also had the highest average arrival delay: 10.57 minutes.
> - September had the lowest average arrival delay: −0.09 minutes.
> - Looking at individual year-month combinations, July 2021 had the highest percentage late at 24.03% and the highest average delay at 11.12 minutes.
> - September 2019 had the lowest percentage late at 13.17% and the lowest average delay at −0.28 minutes.
> - The gap between those two months was 10.86 percentage points for percentage late and 11.40 minutes for average delay.
> What this tells you: Delay levels vary across months, and the seasonal pattern is not necessarily the same in every year. June and July stand out as higher-delay periods in these results, while September is generally lower.
> Worth thinking about: Comparing all years together can hide differences between individual years. July 2021 being the highest does not mean every July had the same delay pattern. It is useful to distinguish the overall monthly averages from the year-month comparison.
> 8. When are bad days most common?
> A bad day is defined as an airport-day when 30% or more of operated departures arrive at least 15 minutes late.
> Main results (Tables 8a–8b):
> - Overall, 8,931 of 58,521 airport-days (15.3%) were classified as bad days.
> - By month:
> - June: 22.06%.
> - July: 20.13%.
> - December: 19.03%.
> - September: 4.06%.
> - November: 4.80%.
> - By day of the week:
> - Thursday: 17.99%.
> - Friday: 17.95%.
> - Sunday: 17.14%.
> - Tuesday: 11.37%.
> What this tells you: Bad days are more common during certain months and on certain days of the week. June and July stand out by month, while Thursday and Friday stand out by day of the week.
> Worth thinking about: This analysis uses the 30% threshold, so it does not count every airport-day with delays as a bad day. The threshold is a chosen definition for identifying more serious delay days, not a naturally occurring dividing line.
> 9. Does the day-of-week pattern hold in every month?
> Main results (Tables 9a–9c):
> - The day with the highest percentage late changes depending on the month.
> - Friday had the highest percentage late in 4 of the 12 months.
> - Thursday was highest in 3 months.
> - Sunday and Monday were each highest in 2 months.
> - Saturday was highest in 1 month.
> - Tuesday and Wednesday were never the highest.
> Examples:
> - February: Friday was highest at 26.52%.
> - June: Sunday was highest at 25.61%.
> - July: Thursday was highest at 23.58%.
> - December: Monday was highest at 25.19%.
> What this tells you: The overall pattern of higher delays toward the end of the week does not hold perfectly in every month. Friday is often one of the higher-delay days, but the highest day changes depending on the month.
> Worth thinking about: This suggests that looking at day of week alone may not capture every pattern. Month and day of week may interact, so it is useful to consider them together rather than assuming Friday is always the worst.
> 10. Do the same airports have the highest delay levels in both periods?
> The comparison is between 2019 and June 2021 through July 2022.
> Main results (Tables 10a–10c):
> - Correlation between airport averages in the two periods: 0.57.
> - Correlation between airport rankings: 0.60.
> - Only 4 airports were in the top 10 in both periods.
> - 54 of 74 airports had a higher average percentage late in June 2021–July 2022.
> - DAL had the largest increase: 19.62% to 31.70%, a rise of 12.08 percentage points.
> - BWI increased by 10.04 percentage points.
> - HOU increased by 8.79 percentage points.
> - SFO had the largest decrease among the listed airports: 22.07% to 15.59%, a drop of 6.48 percentage points.
> - EWR was ranked first in 2019 but fourth in the later period.
> What this tells you: Airport delay rankings changed between the two periods. There is some relationship between the rankings, but it is not especially strong. Many airports experienced higher average delay percentages in the later period.
> Worth thinking about: The results show that airport performance was not consistent across the two periods. However, they do not explain why the changes happened. You could mention that the periods may have had different operating conditions, but you would need additional evidence to identify the actual causes.
> 11. Where are the missing and unusual values, and do they affect the results?
> Main results (Tables 11a–11e):
> - 13 airport-days (0.02%) had missing outcomes.
> - 11 airport-days (0.02%) had only 1–9 flights with an arrival result.
> - 383 airport-days (0.65%) had an unusually high percentage late, above 64.84%.
> - 818 airport-days (1.40%) had unusually low or high average arrival delays, below −42.40 or above 50.48 minutes.
> - The largest number of flagged airport-days occurred in January 2022, with 73.
> - EWR had the most flagged airport-days by airport, with 61.
> The sensitivity check in Table 11e is particularly useful:
> Data included ; Mean percentage late ; Mean arrival delay
> All airport-days with an outcome ; 19.56% ; 5.91 min
> Without 1–9 flight days ; 19.55% ; 5.90 min
> Without extreme percentage-late days ; 19.19% ; 5.44 min
> Without extreme average-delay days ; 18.98% ; 4.97 min
> Without any of the three ; 18.91% ; 4.91 min
> What this tells you: The 11 airport-days with only a small number of flights have almost no effect on the overall averages. Removing extreme observations has a larger effect, particularly on average arrival delay.
> Worth thinking about: An unusual value is not automatically an error. An airport-day with very high delays could reflect a real operational disruption. Removing those observations would also remove some of the most important days for the manager. The sensitivity analysis helps show how much they influence the overall results without assuming they should automatically be deleted.
> 12. Which numeric variables move together?
> Main results (Tables 12a–12b):
> Some of the strongest relationships in the correlation matrix are:
> Variables ; Correlation
> Percentage late and average arrival delay ; 0.89
> Percentage late and bad-day indicator ; 0.77
> Average arrival delay and bad-day indicator ; 0.67
> Seven-day average percentage late and percentage late two days before ; 0.61
> Percentage late two days before and average delay two days before ; 0.89
> Scheduled departures and percentage late ; 0.11
> Other observations:
> - Scheduled departures have relatively weak correlations with the delay outcomes.
> - Day of week and month also have relatively weak correlations with the delay outcomes when represented numerically.
> - The correlation between the seven-day historical average and the percentage late two days before suggests that recent delay patterns tend to move together.
> What this tells you: Historical delay measures appear to have more meaningful relationships with future delay outcomes than scheduled departure volume does on its own. This supports examining recent airport delay history when building the predictive models.
> Worth thinking about: Correlation does not prove that one variable causes another, and a strong correlation does not automatically mean a model will make accurate predictions. Also, the bad-day indicator is created from the percentage-late outcome using the 30% cutoff, so their correlation is expected to be relatively high. Table 12b is useful because it shows how many airport-days are behind each correlation; most of the counts are around 58,000." (pasted: the sub-question interpretations for the alternative-explanations prompt)

## 24. Correlation matrix after cleaning

Prompt log entry 75, 2026-11-30.

Context: "The processed data and codebook are complete. My numeric target is **`share_late` (share of operated departures arriving 15+ minutes late)**. My yes-or-no target is **`bad_day`**, coded 1 for **30% or more of the airport's operated departures arriving 15+ minutes late** and 0 otherwise." 

Ask: "Add to the exploration script the correlation matrix of every numeric variable in the processed data, including my yes-or-no target and any other two-category variable coded 0 and 1. Save it in output/tables. Draw it as a heat map with the value printed in each cell and save that in output/figures. Then list the pairs with a correlation of 0.2 or more in absolute value, strongest first." 

Constraints: "Use the codebook labels on the heat map and a color scale centered on zero, so positive and negative are told apart. Record in the codebook how each 0 and 1 variable is coded. State the number of rows used. No causal wording." 

Verify: "Compare this matrix with the one from Prompt 2.3. List any correlation that changed by more than 0.05 after cleaning, and the cleaning step responsible."

## 25. Prompt 7.1 · One style and one palette

Prompt log entry 77, 2026-11-30.

Context: All figures in my project must look like one family, in the LaTeX report and in the HTML report. The categorical variables I will color by are **period (2019; June 2021-July 2022), bad day (yes: 30% or more late; no) and thirds of each airport's own days by scheduled departures (fewest, middle, most)**.

Ask: Create one script that defines the figure style for the project and a fixed color for every category of those variables. Every later figure script will load it. Also save the colors in a small file the HTML report can use, so the two reports match.

Constraints: White background, light gridlines, text large enough for a slide. Colors must be distinguishable under the common forms of color-vision deficiency. A category keeps its color everywhere.

Verify: Save a sample figure showing every category in its color, and tell me how you checked the palette for color-vision deficiency.

## 26. Prompt 7.1 · pasted again

Prompt log entry 79, 2026-12-02.

Context: All figures in my project must look like one family, in the LaTeX report and in the HTML report. The categorical variables I will color by are **period (2019; June 2021-July 2022), bad day (yes: 30% or more late; no) and thirds of each airport's own days by scheduled departures (fewest, middle, most)**.

Ask: Create one script that defines the figure style for the project and a fixed color for every category of those variables. Every later figure script will load it. Also save the colors in a small file the HTML report can use, so the two reports match.

Constraints: White background, light gridlines, text large enough for a slide. Colors must be distinguishable under the common forms of color-vision deficiency. A category keeps its color everywhere.

Verify: Save a sample figure showing every category in its color, and tell me how you checked the palette for color-vision deficiency.

*Note:* Pasted again with the blank empty; it was already done (same fill as above), so nothing was rerun.

## 27. Figure prompt · figure 5

Prompt log entry 80, 2026-12-02.

Context: Sub-question **5**: **Which airports have the highest and lowest percentage late and average delay?**. The finding, in my words: **EWR had the most late departures of 74 large airports and HNL the fewest (28.5% against 13.4% of operated departures arriving 15+ minutes late, 791 airport-days each)**. The comparison the reader should see first is **the highest airport (EWR) against the lowest (HNL)**.

Ask: Make a figure that shows **each airport's mean share late (`origin`, `share_late`)** as a **ranked dot plot, one dot per airport**. Add it to the figures script and save it in output/figures as both PNG and PDF, 6.5 inches wide, numbered to match the sub-question.

Constraints: Use my finding sentence as the title. Take axis labels and units from the codebook. Add a caption with the source and the number of rows. Load the project style. Draw from the processed data only.

Verify: Print the summary table behind the figure so I can check the picture against the numbers. List which variable is mapped to each axis, color, size, shape and panel, and the type of each variable.

*Note:* Sent once with the blanks empty; you then chose "Do 5, 6, 7, 10" and "Keep the titles". One filled copy per figure. The titles were changed later at the figure review (documentation/figure_review.md).

## 28. Figure prompt · figure 6

Prompt log entry 80, 2026-12-02.

Context: Sub-question **6**: **How do the two outcomes differ by day of the week?**. The finding, in my words: **Fridays had the most late departures (21.5%, 8,362 airport-days) and Tuesdays the fewest (17.4%, 8,433)**. The comparison the reader should see first is **Friday against Tuesday**.

Ask: Make a figure that shows **mean share late by day of week, one line per third of scheduled departures (`day_of_week`, `share_late`, `flights_scheduled` thirds)** as a **line chart by day of week**. Add it to the figures script and save it in output/figures as both PNG and PDF, 6.5 inches wide, numbered to match the sub-question.

Constraints: Use my finding sentence as the title. Take axis labels and units from the codebook. Add a caption with the source and the number of rows. Load the project style. Draw from the processed data only.

Verify: Print the summary table behind the figure so I can check the picture against the numbers. List which variable is mapped to each axis, color, size, shape and panel, and the type of each variable.

*Note:* Sent once with the blanks empty; you then chose "Do 5, 6, 7, 10" and "Keep the titles". One filled copy per figure. The titles were changed later at the figure review (documentation/figure_review.md).

## 29. Figure prompt · figure 7

Prompt log entry 80, 2026-12-02.

Context: Sub-question **7**: **How do the two outcomes differ by month, and is the same month alike in different years?**. The finding, in my words: **June was the latest month and September the least late, in both periods (23.5%, 6,660 airport-days, against 13.4%, 4,435)**. The comparison the reader should see first is **June against September**.

Ask: Make a figure that shows **mean share late by month, one line per period (`month`, `year`, `share_late`)** as a **line chart over the months**. Add it to the figures script and save it in output/figures as both PNG and PDF, 6.5 inches wide, numbered to match the sub-question.

Constraints: Use my finding sentence as the title. Take axis labels and units from the codebook. Add a caption with the source and the number of rows. Load the project style. Draw from the processed data only.

Verify: Print the summary table behind the figure so I can check the picture against the numbers. List which variable is mapped to each axis, color, size, shape and panel, and the type of each variable.

*Note:* Sent once with the blanks empty; you then chose "Do 5, 6, 7, 10" and "Keep the titles". One filled copy per figure. The titles were changed later at the figure review (documentation/figure_review.md).

## 30. Figure prompt · figure 10

Prompt log entry 80, 2026-12-02.

Context: Sub-question **10**: **Do the same airports rank highest in 2019 and in June 2021 through July 2022?**. The finding, in my words: **54 of 74 airports had more late departures after June 2021 than in 2019 (correlation of the two periods 0.57)**. The comparison the reader should see first is **each airport's 2019 share late against its June 2021-July 2022 share late (above or below the equal line)**.

Ask: Make a figure that shows **each airport's mean share late in 2019 and in June 2021-July 2022, dot size = scheduled departures per day (`origin`, `year`, `share_late`, `flights_scheduled`)** as a **scatter plot, one dot per airport**. Add it to the figures script and save it in output/figures as both PNG and PDF, 6.5 inches wide, numbered to match the sub-question.

Constraints: Use my finding sentence as the title. Take axis labels and units from the codebook. Add a caption with the source and the number of rows. Load the project style. Draw from the processed data only.

Verify: Print the summary table behind the figure so I can check the picture against the numbers. List which variable is mapped to each axis, color, size, shape and panel, and the type of each variable.

*Note:* Sent once with the blanks empty; you then chose "Do 5, 6, 7, 10" and "Keep the titles". One filled copy per figure. The titles were changed later at the figure review (documentation/figure_review.md).

## 31. Figure review

Prompt log entry 92, 2026-12-17.

Context: Figure **4, 5, 6, 7, 10 and 12 (each reviewed in turn)** is saved in output/figures. My course's standards for figures, and the four questions it asks of every figure, are: 

*Minimum requirements:*
- Prototyped visualizations (LaTeX report and slides, made by a script): six report-quality figures, using at least four different chart forms. At least two must show three or more variables at once, through color, shape, size or panels. The correlation heat map from Part 6 counts as one of the six.
- The same visualizations in HTML: every figure in the report appears in the page, rebuilt there and not pasted in as an image. At least three use interaction for a reason: details on hover, zooming into a dense region, switching groups on and off, or stepping through time.
- Explorer: one view in which at least two controls change a chart and a summary number or table. It may be one of the three interactive figures.

*Standards every figure must meet:*
1. The title states the finding, not the variable names.
2. Both axes are labeled in plain words with units. Categories are in a meaningful order.
3. Color carries meaning, is readable by people with color-vision deficiency, and is the same for the same category in every figure, static or interactive.
4. One style throughout. No default gray background, no 3-D effects, no decoration that carries no data.
5. A caption gives the data source and the number of rows shown.
6. Text is legible at the size it will appear in the report and on a slide.

*Questions to ask of every figure:*
1. Did you map variables to the axes appropriately? The outcome usually belongs on the vertical axis and the variable you think is related to it on the horizontal axis; time runs left to right. Two numeric variables make a scatter plot. A categorical variable on an axis calls for bars, boxes or points per category, placed in a meaningful order.
2. Did you use color, size and shape appropriately to build a more complex figure? Color suits categories and numeric scales. Shape suits only a handful of categories. Size suits numeric variables. If a figure that uses all three cannot be read at a glance, take one away.
3. Does the comparison call for facet wrapping or for visual overlay? Overlay when the reader must compare groups directly on the same scale and they do not hide one another. Use panels when they overlap, when there are many, or when each group has a pattern of its own worth seeing.
4. What type is each variable you mapped, and does the mapping respect it? A category stored as a number should not be drawn as a continuous scale. An ordered category should keep its order. A numeric variable should not be chopped into a few colors unless the cut points mean something.

.

Ask: Look at the saved image and review it as a critical reader. First answer the four questions for this figure: the mapping to the axes; the use of color, size and shape; panels against overlay; and whether each mapping suits the type of its variable. Then list up to five problems, most serious first, and for each say what the reader would misread or miss.

Constraints: Change nothing yet. Say whether a different chart form would make my intended comparison easier, and why.

Verify: After I choose which problems to fix, show the old and new versions side by side.

## 32. Interaction trial

Prompt log entry 94, 2026-12-17.

Context: Figure **10** shows **each airport's share of departures arriving late in 2019 against June 2021-July 2022, one dot per airport**. I think a reader exploring it would want to **see which point is which**. I want to find out whether that interaction is worth building before I build it into my HTML report.

Ask: Make a quick trial version with whatever interactive plotting library is fastest in **Python**, and open it for me.

Constraints: This is a trial, not a deliverable: save it in the scratch folder that Git ignores, and do not polish it. Tell me in two sentences what the interaction lets a reader learn that the static figure does not.

Verify: Name one question from my exploration plan that the interaction answers faster than the static figure. If you cannot, say so.

## 33. Interactive plan

Prompt log entry 96, 2026-12-17.

Context: My HTML report must show the same visualizations as my LaTeX report, each rebuilt in the page's own CSS and JavaScript. At least three must be interactive, and the page needs one explorer in which at least two controls change a chart and a summary number or table. My decision-maker is **an airline's operations control manager**. The interactions I found worth building are **hover on figure 10 to see which airport each dot is (tried and kept)**.

Ask: Write a plan as a table in documentation/interactive_plan.md with one row for every figure in the report, plus the explorer: the sub-question it serves, whether it will be static or interactive in the page, what the reader can do, what changes on screen, and exactly which rows or summary tables of the processed data it needs. For the explorer, name the two controls, their starting values, and the summary that updates.

Constraints: Plan only; build nothing. Each view may need at most about 5,000 data points; where the data are larger, propose a summary or a sample and say what is lost.

Verify: For each interactive view, state the reason for the interaction in one sentence. Flag any view where the same thing could be shown as well without it. Confirm that no report figure is missing from the plan.

## 34. Part 7 checkpoint

Prompt log entry 98, 2026-12-17.

Checkpoint

* Six prototyped visualizations are saved by a script, each tied to a sub-question in your plan.
* Every figure meets the standards, and you have checked each one against its summary table.
* For every figure you can answer the four mapping questions and defend each choice.
* The plan lists every report figure with its HTML version, marks at least three as interactive with a reason for each, and describes the explorer.
* For each figure you can say in one sentence what the reader should take from it.

*Note:* A checklist; no blanks.

## 35. Prompt 8.1 · Plan the two models

Prompt log entry 100, 2026-12-17.

Context: My predictive problem statement is: **The day before each flight date, an airline's operations control manager wants to use the number of flights scheduled, the day of week, the month, and each large U.S. airport's delay history through two days before the flight date (7-day average percentage late, and the percentage late, average delay and cancellation percentage two days before) to forecast two outcomes for each airport on the following day: the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late (regression) and whether 30% or more of them will arrive 15 or more minutes late (bad day: yes or no; classification), so that reserve crews can be staged a day ahead. The analysis covers all reporting carriers' departures from large U.S. airports averaging 50 or more scheduled departures per day, in 2019 and June 2021 through July 2022.**. The prediction is made at this moment: **the afternoon of the day before the flight date, when outcomes are complete only through two days before**. My numeric target is **`share_late`**. My yes-or-no target is **`bad_day`**, with **30% or more of operated departures arriving 15+ minutes late (bad_day = 1)** counted as yes. The correlation matrix is in output/tables.

Ask: For each target, propose up to six candidate predictors from the processed data, with the correlation or the difference in group averages that supports each. Flag any candidate that would not be known at the moment of prediction, any that is another version of the target, and any two candidates correlated with each other above 0.8.

Constraints: Fit nothing yet. Include categorical candidates as well as numeric ones. The choice of predictors is mine.

Verify: Show the evidence for each candidate as a number, with the count of rows behind it.

Do this: Choose the predictors for each model.
For every predictor, write one sentence saying why you expect it to matter and in which direction. Do this before fitting anything.

## 36. Prompt 8.2 · Regression model

Prompt log entry 102, 2026-12-17.

Context: My numeric target is **`share_late`, a proportion (0.01 = 1 percentage point of operated departures arriving 15+ minutes late)**. The predictors I chose are **`share_late_7d_lag2` (7-day average share late, ending 2 days before), `share_late_lag2` (share late, 2 days before), `mean_delay_lag2` (average arrival delay, 2 days before, minutes), `flights_scheduled` (scheduled departures that day), `day_of_week` (7 categories, compared with Monday) and `month` (12 categories, compared with January)**. The processed data are in data/processed.

Ask: Add a modeling script that fits a linear regression of the target on those predictors, using all rows of the processed data. Save the table of estimates in output/tables. Write out the fitted equation with the estimated numbers. Report R-squared, the root mean squared error in the target's units, and the number of rows used. Save two figures in the project style: predicted against actual with a 45-degree line, and prediction errors against predicted values.

Constraints: Ordinary linear regression only. Do not split the data, add or drop predictors, or transform variables unless I ask. Say how many rows were left out for missing values and which variable caused it. For each categorical predictor, name the category the others are compared with. Do not interpret the results.

Verify: Pick three rows of the processed data. For each, show the predictor values, the prediction worked out step by step from the fitted equation, and the actual value.

## 37. Prompt 8.3 · Classification model

Prompt log entry 103, 2026-12-17.

Context: My yes-or-no target is **`bad_day`**, coded 1 for **30% or more of the airport's operated departures arriving 15+ minutes late (share_late 0.30 or more)** and 0 otherwise. The predictors I chose are **`share_late_7d_lag2` (7-day average share late, ending 2 days before), `share_late_lag2` (share late, 2 days before), `mean_delay_lag2` (average arrival delay, 2 days before, minutes), `flights_scheduled` (scheduled departures that day), `day_of_week` (7 categories, compared with Monday) and `month` (12 categories, compared with January)**.

Ask: In the modeling script, create the 0 and 1 target and record its coding in the codebook. Fit a linear regression of it on those predictors using all rows: a linear probability model. Save the table of estimates and write out the fitted equation. Report R-squared; the smallest and largest predicted probability; and the number and share of predictions below 0 or above 1. Then, calling a prediction of 0.5 or more a yes, give the two-by-two table of predicted against actual and the share classified correctly, next to the share that would be correct by always guessing the more common category. Save a figure of predicted probability for the actual yes rows and the actual no rows.

Constraints: Linear regression only; no other kind of model. Do not trim, round or cap the predicted probabilities. Keep the cutoff at 0.5. The rules on rows and predictors are the same as for the numeric model.

Verify: Show the share of yes rows in the data next to the average predicted probability. In a linear regression the two should be equal.

## 38. Prompt 8.4 · Scenario predictions

Prompt log entry 104, 2026-12-17.

Context: Both models are fitted. Three cases my decision-maker would ask about, each with a value for every predictor: **Busiest hub after a rough week: A hub the size of ORD (980 scheduled departures) on a Friday in June, after a week at about the 90th percentile of lateness; 7-day average share late 0.30, share late 2 days before 0.35, average delay 2 days before 22 minutes, 980 scheduled departures, Friday, June**, **Typical mid-size airport: An airport the size of BNA (236 scheduled departures) on a Wednesday in October, after an ordinary week (about the median); 7-day average share late 0.18, share late 2 days before 0.17, average delay 2 days before 3 minutes, 236 scheduled departures, Wednesday, October**, **Large airport two days after a storm: An airport the size of EWR (430 scheduled departures) on a Thursday in December, after a week near the 99th percentile; 7-day average share late 0.43, share late 2 days before 0.60, average delay 2 days before 56 minutes, 430 scheduled departures, Thursday, December**.

Ask: Give the prediction from each model for each case in one table: the numeric target in its units, and the yes-or-no target as a probability. Save the table in output/tables.

Constraints: Flag any case in which a predictor value lies outside the range seen in the data; that prediction reaches beyond the data. Do not adjust any prediction.

Verify: For one case, show the arithmetic from the fitted equation.

## 39. Prompt 8.5 · Check the interpretation

Prompt log entry 105, 2026-12-17.

Context: The estimates for both models are in output/tables. My interpretation is: **your sentences, given in full below**.

Ask: Check each of my sentences against the estimates. List every place where I state a slope in the wrong units, read a percentage-point change as a percent change, forget "holding the other predictors fixed," treat an association as a cause, or claim the model will predict new cases as well as it fits these.

Constraints: List problems only. Do not rewrite my sentences.

Verify: Quote the estimate each of my sentences depends on.

*Note:* When this card was first run the blank was filled with the assistant's 42 drafted sentences. You then rewrote them; your sentences (from documentation/model_interpretation.md) are the ones below, and they were checked against the same rules:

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


## 40. Part 8 checkpoint

Prompt log entry 106, 2026-12-17.

Checkpoint

* Both models are fitted by the modeling script, and their estimates, equations, fit measures and figures are saved.
* Before fitting, you wrote the direction you expected for each slope, and you can explain any that came out the other way.
* The predictions worked out from the equations match the script's.
* For the yes-or-no model you have reported the share of predictions outside 0 to 1, and the share classified correctly next to the always-guess-the-majority share.
* Three scenario predictions are saved, with any that reach beyond the data flagged.
* The interpretation is in your words, speaks of association, and says that fit was measured on the rows used to fit.

*Note:* A checklist; no blanks.

## 41. Prompt 9.1 · Master script and README

Prompt log entry 110, 2026-12-17.

Context: The analysis is complete. A reader who has never seen this project must be able to reproduce it.

Ask: Write a master script that runs every numbered script in order from a clean session and reports each step as it finishes. Then rewrite the README with: the project title and my name; my three problem statements; links to the static report, the interactive report and the recording; the data source, license and how to obtain the data; software needed and versions; how to run everything; a map of the folders; the script table; the expected run time; and my AI-use statement.

Constraints: The run instructions must fit in five steps and assume the reader has only **Python** installed. Build the script table by reading the scripts, not from memory.

Verify: Run the master script from a clean session and show me the time it took and the list of files it wrote.

## 42. Software versions

Prompt log entry 111, 2026-12-17.

Context: Package updates can change results. A reader needs the versions I used.

Ask: Record the version of **Python** and of every package the scripts load, in a form that can be used to reinstall the same versions, and save a plain-text copy in the documentation folder.

Constraints: Include only packages the project uses. Explain in two sentences how a reader would restore them.

Verify: List any package the scripts load that is missing from the record.

## 43. Fresh-copy reproducibility check

Prompt log entry 112, 2026-12-17.

Context: Everything is pushed to GitHub. I want proof that the repository reproduces my results by itself.

Ask: Download a fresh copy of my repository from GitHub into a new temporary folder outside this project. Following only the README, restore the packages and run the master script there. Then compare the processed data, every table and every figure with the ones in my project.

Constraints: Do not copy anything from my working folder into the fresh copy. If something fails, list every problem first; fix nothing until I have seen the list.

Verify: Give me a table: each output file, and whether the fresh copy matches. Delete the temporary folder when I say so.

## 44. Part 9 checkpoint

Prompt log entry 114, 2026-12-17.

Checkpoint

* The fresh copy runs from start to finish with no edits, and every output matches.
* A classmate can follow your README without asking you a question. Try it with one.
* The repository contains no passwords, keys or personal data, and no file GitHub will reject.

*Note:* A checklist; no blanks.

## 45. Prompt 10.1 · Typeset my draft

Prompt log entry 117, 2026-12-17.

Context: My draft of the report text is in **report/static/sections/ (one file per section: 00_summary.tex to 08_next_steps.tex)**, with a heading for each required section. The figures are in output/figures and the tables in output/tables.

Ask: Build a LaTeX project in report/static: a main file, one file per section, a bibliography file with the data citation, and copies of the figures it uses. Number and caption every figure and table and refer to each one in the text where I mention it. Build the tables directly from the files in output/tables. Put the codebook and wrangling log in the appendices.

Constraints: Use my sentences as written. Mark anything you think is unclear with a comment for me; do not rewrite it. Type no number by hand. Use only packages available on Overleaf. No code listings anywhere in the report.

Verify: List every figure and table with the place in the text that refers to it, and anything in my draft you could not place.

*Note:* No draft existed when the card was pasted, so the blank was left for you. The text was then drafted into report/static/sections/ (marked as the assistant's, in blue), which is what the blank now points to.

## 46. Number audit

Prompt log entry 120, 2026-12-18.

Context: The report text is in report/static. Every number in it should come from a file in output/tables or from the wrangling log.

Ask: Find every number in the report text. For each, give the sentence, the number, and the file and cell it comes from.

Constraints: Change nothing. Allow for rounding, and say where you did.

Verify: End with two lists: numbers that do not match their source, and numbers with no source.
