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

The figures below are calculated from the match files and cover PSL 2016–2026. Super overs are not included.

#### A. Top Run Scorers

| Player | Total Runs |
|---|---:|
| Babar Azam | 4,380 |
| Fakhar Zaman | 3,365 |
| Mohammad Rizwan | 2,974 |

Babar Azam is the leading run scorer in the PSL dataset.

#### B. Top Wicket Takers

| Player | Wickets |
|---|---:|
| Hasan Ali | 140 |
| Shaheen Shah Afridi | 138 |
| Shadab Khan | 122 |

Hasan Ali has the most wickets.

#### C. Most Sixes

| Player | Sixes |
|---|---:|
| Fakhar Zaman | 140 |
| RR Rossouw | 106 |
| Asif Ali | 98 |

Fakhar Zaman has hit the most sixes.

#### D. Best Bowling Figures

| Player | Bowling Figures |
|---|---:|
| RS Bopara | 6/16 |
| Faheem Ashraf | 6/19 |
| Umar Gul | 6/24 |

RS Bopara has the best bowling figures.

#### E. Highest Team Totals

| Team | Score |
|---|---:|
| Quetta Gladiators | 263/3 |
| Multan Sultans | 262/3 |
| Peshawar Zalmi | 255/3 |

Quetta Gladiators recorded the highest team total.

#### F. Lowest Team Totals

These are the lowest totals when a team was bowled out.

| Team | Score |
|---|---:|
| Lahore Qalandars | 59 |
| Quetta Gladiators | 73 |
| Lahore Qalandars | 76 |

Lahore Qalandars appear twice among the lowest totals.

#### G. PSL Team Wins Comparison

| Team | Wins |
|---|---:|
| Peshawar Zalmi | 69 |
| Islamabad United | 68 |
| Quetta Gladiators | 55 |
| Lahore Qalandars | 54 |
| Multan Sultans | 52 |
| Karachi Kings | 48 |
| Hyderabad Kingsmen | 7 |
| Rawalpindiz | 1 |

Peshawar Zalmi has the most wins. Super over wins are included.

#### H. Highest Batting Averages

Players with at least 10 innings.

| Player | Batting Average |
|---|---:|
| BKG Mendis | 49.50 |
| Babar Azam | 47.10 |
| RR Hendricks | 46.91 |

BKG Mendis has the highest batting average.

#### I. Best Bowling Economy

Players who have bowled at least 50 overs.

| Player | Economy Rate |
|---|---:|
| Rashid Khan | 6.14 |
| SP Narine | 6.23 |
| Mohammad Hafeez | 6.88 |

Rashid Khan has the lowest economy rate.

### 2.4 Overall EDA Insights

The exploratory data analysis provided useful insights into player performance, team achievements, batting records, and bowling performance.

The analysis identified leading run scorers, wicket takers, six hitters, highest team totals, lowest team totals, batting averages, and bowling economy rates.

It also highlighted data consistency issues that need care during analysis.

---

## 3. Machine Learning Analysis

### 3.1 Model Overview

CricketIQ uses a Random Forest Classifier (300 trees, minimum 3 samples per leaf) to predict the winner of PSL matches.

Each match is used in both team orders during training, and both orders are averaged during prediction. The result therefore does not depend on which team is entered first.

### 3.2 Dataset Description

The machine learning dataset is built from 357 PSL matches, of which 354 have a known winner.

| Dataset Information | Count |
|---|---:|
| Total PSL Matches | 357 |
| Matches with Known Winner | 354 |
| Training Matches (oldest 80%) | 283 |
| Testing Matches (newest 20%) | 71 |

The model is evaluated on the 71 test matches. The model saved for the application is then trained on all 354 matches.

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

| Evaluation Metric | Result |
|---|---:|
| Overall Accuracy | 53.52% |
| Known-Team Accuracy | 58.73% |
| Weighted Precision | 60.63% |
| Weighted Recall | 53.52% |
| Weighted F1-score | 52.43% |
| Baseline: always pick the toss winner | 54.93% |

### 3.5 Important Observations

1. The model achieved 53.52% accuracy on the test matches.
2. This is not better than the simple baseline of picking the toss winner (54.93%).
3. Hyderabad Kingsmen and Rawalpindiz do not appear in the training matches.
4. The model missed 7 of the 8 test matches won by these unseen teams.
5. Known-team accuracy was 58.73% across 63 matches.

### 3.6 Limitations

- **Weak predictive signal:** Teams, venue, toss and season say little about who wins a T20 match.
- **Limited Historical Data:** 354 matches is a small dataset.
- **Unseen Teams:** Newly introduced teams have very little history.
- **No player information:** Squads and player form are not used.

### 3.7 Conclusion

The model demonstrates a complete machine learning workflow, but its accuracy is close to chance. Its scores should not be treated as reliable winning probabilities.

---

## 4. Random Forest Model Comparison

### 4.1 Experimental Setup

Two Random Forest experiments were conducted to evaluate whether adding historical team performance features could improve PSL match predictions.

- **Experiment 1:** Basic Random Forest using 6 input features.
- **Experiment 2:** Random Forest using 12 input features, including 6 additional historical team performance features.

Both experiments used the same split of 283 training matches and 71 testing matches.

### 4.2 Performance Comparison

| Evaluation Metric | Experiment 1: Basic RF | Experiment 2: Historical Features |
|---|---:|---:|
| Input Features | 6 | 12 |
| Training Matches | 283 | 283 |
| Testing Matches | 71 | 71 |
| Overall Accuracy | 52.11% | 52.11% |
| Known-Team Accuracy | 58.73% | 58.73% |
| Weighted F1-score | 49% | 49% |

### 4.3 Comparison and Observations

Adding six historical team performance features did not change accuracy. The simpler model with 6 features was therefore kept.

### 4.4 Feature Importance Analysis

Permutation Importance was used to examine the contribution of each input feature in Experiment 1, using the 63 known-team test matches.

| Feature | Permutation Importance |
|---|---:|
| Toss_Winner | 0.2079 |
| Team1 | 0.1222 |
| Team2 | 0.0992 |
| Toss_Decision | 0.0143 |
| Season | 0.0024 |
| Venue | -0.0087 |

Toss winner and team identity mattered more to the model than the other features. This does not establish a causal relationship, and the sample is small.

### 4.5 Final Model Selection

The saved model is Experiment 1 with two changes: both team orders are used, and each leaf needs at least 3 matches. This setting was chosen by time-ordered cross-validation on the training matches only, so the test matches did not influence the choice.

---

## 5. Overall Project Conclusion

CricketIQ combines PSL data analysis, interactive visualization, machine learning, and a RAG-based chatbot into one cricket intelligence platform.

The exploratory data analysis identified important player and team performance records. The machine learning component demonstrated how historical pre-match information can be used to predict match winners.

Two Random Forest experiments were compared. Additional historical features did not improve accuracy, so the basic feature set was kept.

The project also provides a chatbot that uses cricket-related information to answer user questions.

Overall, CricketIQ demonstrates the practical use of data science techniques in sports analytics. However, the model's low accuracy, limited dataset size, unseen teams, and data verification issues highlight areas for future improvement.

---

## 6. Future Improvements

The following improvements can be considered in future versions:

1. Add more historical PSL match data.
2. Improve data cleaning and validation.
3. Explore additional pre-match features.
4. Evaluate more machine learning algorithms.
5. Improve model performance for newly introduced teams.
6. Perform more extensive model validation.
7. Improve chatbot responses and information retrieval.
8. Add more interactive dashboard features.
9. Deploy the complete application for public access.

---

## 7. Project Repository

**GitHub Repository:**  
https://github.com/muneebjaved192/CricketIQ

**Project Name:** CricketIQ — PSL Cricket Performance & Match Intelligence

