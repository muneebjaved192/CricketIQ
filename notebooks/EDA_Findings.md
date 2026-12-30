1. Top 10 Run Scorers
Babar Azam is the leading run scorer with 3,504 runs.

Fakhar Zaman is second with 2,525 runs.

Mohammad Rizwan is third with 2,403 runs.

Babar Azam has a clear lead over the other players.

2. Top 10 Wicket Takers
Wahab Riaz leads with 113 wickets.

Hasan Ali is second with 108 wickets.

Shaheen Shah Afridi is third with 103 wickets.

These figures show the strong wicket-taking records of these bowlers.

3. Top 10 Six Hitters
Fakhar Zaman leads with 104 sixes.

Asif Ali has hit 90 sixes.

Kamran Akmal is third with 89 sixes.

Fakhar Zaman is the leading six hitter in this dataset.

4. Best Bowling Figures
RS Bopara recorded the best bowling figures of 6 wickets for 16 runs.

Faheem Ashraf recorded 6 wickets for 19 runs.

Umar Gul recorded 6 wickets for 24 runs.

These performances demonstrate the impact of individual bowling performances.

5. Highest Team Totals
Multan Sultans recorded the highest total of 262/3.

Quetta Gladiators scored 253/8.

Islamabad United scored 247/2.

High team totals indicate strong batting performances.

6. Lowest Team Totals
Lahore Qalandars recorded the lowest total of 59 runs.

Quetta Gladiators recorded 73 runs.

Lahore Qalandars also appear multiple times among the lowest totals.

This highlights some difficult batting performances.

7. PSL Team Wins Comparison
Islamabad United and Peshawar Zalmi lead with 55 wins each.

Multan Sultans have 45 wins.

Quetta Gladiators have 44 wins.

Karachi Kings have 36 wins.

8. Top 10 Batting Averages
AB de Villiers has the highest batting average of 54.50.

Usman Khan is second with 53.35.

Harry Brook is third with 52.80.

These players have strong batting averages in the available records.

9. Top 10 Bowling Economy
Rashid Khan has the lowest economy rate of 6.13.

Sunil Narine is second with 6.22.

Mohammad Hafeez is third with 6.87.

A lower economy rate indicates fewer runs conceded per over.

Note: These rankings are based on the available leaderboard dataset; minimum-overs eligibility is not confirmed.

10. Cumulative Wins Timeline
Peshawar Zalmi finished with 56 wins.

Islamabad United also finished with 56 wins.

Multan Sultans finished with 45 wins.

Lahore Qalandars finished with 41 wins.

The timeline shows how team wins accumulated across the recorded matches.



## Data Quality Analysis

The CricketIQ dataset contains 12 CSV files with a total of 1,378 rows and 133 columns.

The data quality analysis produced the following results:

- Total CSV files: 12
- Total rows: 1,378
- Total columns (summed across files): 133
- Missing values: 0
- Duplicate rows: 0

All 12 CSV files were successfully loaded and analyzed using Python Pandas.

The dataset contains no missing values or duplicate rows. However, data types and naming consistency still require further inspection.





## Data Types and Consistency Analysis

The dataset contains both numeric and string data types.

The analysis identified some numeric-looking columns stored as strings, including Runs, Score, Mins, and several bowling and fielding statistics.

The Match Date columns are also stored as strings and may require datetime conversion for time-based analysis.

Some fields contain special formats, such as:
- 100* (not-out batting score)
- 6/16 (bowling figures)
- 262/3 (team score)

These values require careful handling to preserve their original meaning.

No changes were made to the original dataset during this inspection.
