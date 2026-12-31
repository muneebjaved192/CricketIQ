1. Top 10 Run Scorers (2016–2026)
Babar Azam is the leading run scorer with 4,380 runs.

- Babar Azam: 4,380 runs
- Fakhar Zaman: 3,365 runs
- Mohammad Rizwan: 2,974 runs
- RR Rossouw: 2,604 runs
- Shoaib Malik: 2,342 runs
- Kamran Akmal: 1,942 runs
- Shan Masood: 1,870 runs
- Mohammad Hafeez: 1,672 runs
- C Munro: 1,633 runs
- Shadab Khan: 1,586 runs

2. Top 10 Wicket Takers (2016–2026)
Hasan Ali is the leading wicket taker with 140 wickets.

- Hasan Ali: 140 wickets
- Shaheen Shah Afridi: 138 wickets
- Shadab Khan: 122 wickets
- Wahab Riaz: 111 wickets
- Faheem Ashraf: 104 wickets
- Mohammad Amir: 97 wickets
- Haris Rauf: 95 wickets
- Imad Wasim: 89 wickets
- Mohammad Nawaz: 80 wickets
- Abbas Afridi: 68 wickets

3. Top Six Hitters (2016–2026)
- Fakhar Zaman: 140 sixes
- RR Rossouw: 106 sixes
- Asif Ali: 98 sixes

4. Best Bowling Figures (2016–2026)
- RS Bopara: 6/16
- Faheem Ashraf: 6/19
- Umar Gul: 6/24

5. Highest Team Totals (2016–2026)
- Quetta Gladiators: 263/3
- Multan Sultans: 262/3
- Peshawar Zalmi: 255/3

6. Lowest All-Out Team Totals (2016–2026)
- Lahore Qalandars: 59 runs
- Quetta Gladiators: 73 runs
- Lahore Qalandars: 76 runs

7. PSL Team Wins Comparison (2016–2026)
Peshawar Zalmi has the most wins with 69.

- Peshawar Zalmi: 69 wins from 124 matches
- Islamabad United: 68 wins from 123 matches
- Quetta Gladiators: 55 wins from 114 matches
- Lahore Qalandars: 54 wins from 117 matches
- Multan Sultans: 52 wins from 99 matches
- Karachi Kings: 48 wins from 114 matches
- Hyderabad Kingsmen: 7 wins from 13 matches
- Rawalpindiz: 1 win from 10 matches

8. Highest Batting Averages, at least 10 innings (2016–2026)
- BKG Mendis: 49.50
- Babar Azam: 47.10
- RR Hendricks: 46.91

9. Best Bowling Economy, at least 50 overs (2016–2026)
- Rashid Khan: 6.14
- SP Narine: 6.23
- Mohammad Hafeez: 6.88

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
