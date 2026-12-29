# CricketIQ — Final Project Report
## PSL Cricket Performance & Match Intelligence

---

## 1. Introduction

CricketIQ is a PSL Cricket Performance and Match Intelligence platform developed to analyze Pakistan Super League (PSL) data and provide useful cricket insights.

The project combines data analysis, machine learning, data visualization, and a Retrieval-Augmented Generation (RAG) chatbot into one application.

The main purpose of CricketIQ is to help users explore PSL statistics, understand team and player performance, and make data-driven match predictions.

### 1.1 Project Objectives

- Analyze historical PSL cricket data.
- Identify top-performing players and teams.
- Present cricket statistics through interactive dashboards.
- Develop a machine learning model for match winner prediction.
- Implement a RAG-based chatbot for cricket-related questions.
- Integrate the frontend and backend into one application.

### 1.2 Technology Stack

| Component | Technology |
|---|---|
| Frontend | React |
| Backend | FastAPI |
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn, Recharts |
| Machine Learning | Scikit-learn |
| Prediction Model | Random Forest Classifier |
| RAG | TF-IDF and Cosine Similarity |
| LLM API | Groq |
| Database / Storage | CSV files and local vector-store files |
| Containerization | Docker |
| Version Control | Git and GitHub |

---

## 2. Exploratory Data Analysis (EDA)

### 2.1 Dataset Overview

The CricketIQ project uses historical PSL match data and 12 curated CSV leaderboard files.

The dataset inspection identified:

- Total CSV files: 12
- Combined rows across CSV files: 1,378
- Total columns counted across the individual CSV files: 133
- Missing values found: 0
- Duplicate rows found: 0

The row and column totals represent the combined contents of the individual CSV files, not a single unified dataset schema.

No changes were made to the original dataset during this inspection.

### 2.2 Data Types and Consistency

Some numeric-looking columns were stored as strings rather than numeric data types.

Examples included:

- Runs
- Score
- Mins
- Several bowling and fielding statistics

The Match Date column was also stored as a string.

Some cricket statistics used special formats, such as:

- `100*` for an unbeaten century.
- `6/16` for bowling figures.
- `262/3` for a team's score.

These formats require appropriate handling before performing numerical calculations.

### 2.3 Key EDA Findings

#### A. Top Run Scorers

| Player | Total Runs |
|---|---:|
| Babar Azam | 3,504 |
| Fakhar Zaman | 2,525 |
| Mohammad Rizwan | 2,403 |

Babar Azam was the leading run scorer in the analyzed PSL dataset.

#### B. Top Wicket Takers

| Player | Wickets |
|---|---:|
| Wahab Riaz | 113 |
| Hasan Ali | 108 |
| Shaheen Shah Afridi | 103 |

Wahab Riaz recorded the highest number of wickets among the listed players.

#### C. Most Sixes

| Player | Sixes |
|---|---:|
| Fakhar Zaman | 104 |
| Asif Ali | 90 |
| Kamran Akmal | 89 |

Fakhar Zaman had the highest number of sixes in the analyzed data.

#### D. Best Bowling Figures

| Player | Bowling Figures |
|---|---:|
| RS Bopara | 6/16 |
| Faheem Ashraf | 6/19 |
| Umar Gul | 6/24 |

RS Bopara recorded the best bowling figures among the listed performances.

#### E. Highest Team Totals

| Team | Score |
|---|---:|
| Multan Sultans | 262/3 |
| Quetta Gladiators | 253/8 |
| Islamabad United | 247/2 |

Multan Sultans recorded the highest team total in the analyzed dataset.

#### F. Lowest Team Totals

The lowest team totals included:

- Lahore Qalandars: 59
- Quetta Gladiators: 73

Lahore Qalandars appeared multiple times among the lowest team totals.

#### G. PSL Team Wins Comparison

The team wins comparison reported the following results:

| Team | Wins |
|---|---:|
| Islamabad United | 55 |
| Peshawar Zalmi | 55 |
| Multan Sultans | 45 |
| Quetta Gladiators | 44 |
| Karachi Kings | 36 |

Islamabad United and Peshawar Zalmi were reported with equal wins in this comparison.

#### H. Highest Batting Averages

| Player | Batting Average |
|---|---:|
| AB de Villiers | 54.50 |
| Usman Khan | 53.35 |
| Harry Brook | 52.80 |

AB de Villiers had the highest batting average among the listed players.

#### I. Best Bowling Economy

| Player | Economy Rate |
|---|---:|
| Rashid Khan | 6.13 |
| Sunil Narine | 6.22 |
| Mohammad Hafeez | 6.87 |

Rashid Khan recorded the lowest economy rate among the listed players. Minimum-overs eligibility for this comparison has not been confirmed.

#### J. Cumulative Wins Timeline

The cumulative wins timeline reported:

| Team | Wins |
|---|---:|
| Peshawar Zalmi | 56 |
| Islamabad United | 56 |
| Multan Sultans | 45 |
| Lahore Qalandars | 41 |

**Data verification note:** The team wins comparison reports 55 wins for Islamabad United and Peshawar Zalmi, while the cumulative wins timeline reports 56 for each. This discrepancy should be checked against the underlying match data before publishing final verified team-win totals.

### 2.4 Overall EDA Insights

The exploratory data analysis provided useful insights into player performance, team achievements, batting records, and bowling performance.

The analysis identified leading run scorers, wicket takers, six hitters, highest team totals, lowest team totals, batting averages, and bowling economy rates.

It also highlighted data consistency issues and a team-win discrepancy that should be verified before final reporting.

---

## 3. Machine Learning Analysis

### 3.1 Model Overview

CricketIQ uses a Random Forest Classifier to predict the winner of PSL matches.

The model uses historical match information and pre-match features to estimate which team is more likely to win.

### 3.2 Dataset Description

The machine learning dataset contains 357 PSL matches.

Out of these, 350 matches had a known winner and were considered for model development.

| Dataset Information | Count |
|---|---:|
| Total PSL Matches | 357 |
| Matches with Known Winner | 350 |
| Training Matches | 280 |
| Testing Matches | 70 |

### 3.3 Input Features and Target Variable

The model uses the following input features:

- Team1
- Team2
- Venue
- Toss_Winner
- Toss_Decision
- Season

**Target Variable:** `Match_Winner`

The target variable represents the team that won the match.

### 3.4 Model Evaluation Results

The Random Forest Classifier achieved the following results:

| Evaluation Metric | Result |
|---|---:|
| Overall Accuracy | 54.29% |
| Known-Team Accuracy | 61.29% |
| Weighted Precision | 56% |
| Weighted Recall | 54% |
| Weighted F1-score | 52% |

The model achieved 54.29% accuracy on the complete testing dataset. Its accuracy was higher on matches involving teams that were already represented in the training data.

### 3.5 Important Observations

1. The model achieved 54.29% accuracy across the complete testing dataset.
2. For matches involving previously observed teams, accuracy increased to 61.29%.
3. Hyderabad Kingsmen and Rawalpindiz were not represented in the training data.
4. The model did not correctly predict any of the 8 matches involving these unseen teams.
5. The relatively small dataset of 350 matches with known winners limits the model's learning ability.

### 3.6 Limitations

- **Limited Historical Data:** The available dataset contains a relatively small number of matches.
- **Unseen Teams:** Newly introduced teams were not represented in the training data.
- **Seasonal Variations:** Model performance may change across different PSL seasons.
- **Limited Features:** Predictions rely on a limited set of pre-match information.

### 3.7 Conclusion

The initial Random Forest Classifier demonstrates moderate predictive performance. It performs better on matches involving previously observed teams than on matches involving unseen teams.

Further feature engineering, additional historical data, and more extensive evaluation are required to improve prediction reliability.

---

## 4. Random Forest Model Comparison

### 4.1 Experimental Setup

Two Random Forest experiments were conducted to evaluate whether adding historical team performance features could improve PSL match predictions.

- **Experiment 1:** Basic Random Forest using 6 input features.
- **Experiment 2:** Random Forest using 12 input features, including 6 additional historical team performance features.

Both experiments used the same training and testing split of 280 training matches and 70 testing matches.

### 4.2 Performance Comparison

| Evaluation Metric | Experiment 1: Basic RF | Experiment 2: Historical Features |
|---|---:|---:|
| Input Features | 6 | 12 |
| Training Matches | 280 | 280 |
| Testing Matches | 70 | 70 |
| Overall Accuracy | 54.29% | 50.00% |
| Known-Team Accuracy | 61.29% | 56.45% |
| Weighted F1-score | 52% | 46% |

### 4.3 Comparison and Observations

Adding six historical team performance features did not improve the model's predictive performance.

Instead:

- Overall accuracy decreased from 54.29% to 50.00%.
- Known-team accuracy decreased from 61.29% to 56.45%.
- Weighted F1-score decreased from 52% to 46%.

Possible reasons include:

- The relatively small historical dataset.
- Limited historical performance information.
- Unseen teams in the testing period.
- Additional features that may not have provided useful predictive information.

Therefore, the basic Random Forest model performed better than the historical-feature version in this experiment.

### 4.4 Feature Importance Analysis

Permutation Importance was used to examine the contribution of different input features in the basic Random Forest V1 model.

The analysis was performed on 62 known-team test matches.

| Feature | Permutation Importance |
|---|---:|
| Toss_Winner | 0.2790 |
| Team1 | 0.1379 |
| Team2 | 0.1194 |
| Venue | 0.0234 |
| Season | 0.0194 |
| Toss_Decision | 0.0153 |

The results indicate that `Toss_Winner` was the most influential feature, followed by `Team1` and `Team2`.

Venue, Season, and Toss_Decision had comparatively lower importance values.

These findings suggest that toss winner and team identity were more useful to the model than the other selected features. However, feature importance does not establish a causal relationship.

The analysis was based on only 62 known-team test matches, so the results should be interpreted cautiously.

### 4.5 Final Model Selection

Based on the experimental results, the basic Random Forest model (Experiment 1) was selected as the preferred baseline.

It achieved better overall accuracy, known-team accuracy, and weighted F1-score than the historical-feature version.

Further validation using more historical data and additional testing is required before considering the model reliable for practical match predictions.

---

## 5. Overall Project Conclusion

CricketIQ combines PSL data analysis, interactive visualization, machine learning, and a RAG-based chatbot into one cricket intelligence platform.

The exploratory data analysis identified important player and team performance records. The machine learning component demonstrated how historical pre-match information can be used to predict match winners.

Two Random Forest experiments were compared. The basic model performed better than the version with additional historical features on the same test set.

The project also provides a chatbot that uses cricket-related information to answer user questions.

Overall, CricketIQ demonstrates the practical use of data science techniques in sports analytics. However, the model's moderate accuracy, limited dataset size, unseen teams, and data verification issues highlight areas for future improvement.

---

## 6. Future Improvements

The following improvements can be considered in future versions:

1. Add more historical PSL match data.
2. Improve data cleaning and validation.
3. Investigate the team-win discrepancy in the EDA results.
4. Explore additional pre-match features.
5. Evaluate more machine learning algorithms.
6. Improve model performance for newly introduced teams.
7. Perform more extensive model validation.
8. Improve chatbot responses and information retrieval.
9. Add more interactive dashboard features.
10. Deploy the complete application for public access.

---

## 7. Project Repository

**GitHub Repository:**  
https://github.com/muneebjaved192/CricketIQ

**Project Name:** CricketIQ — PSL Cricket Performance & Match Intelligence

