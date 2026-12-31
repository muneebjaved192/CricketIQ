# CricketIQ — Machine Learning Findings

## Model Overview

CricketIQ uses a Random Forest Classifier (300 trees, minimum 3 samples per leaf) to predict the winner of PSL matches.

Each match is used in both team orders during training, and both orders are averaged during prediction. The result therefore does not depend on which team is entered first.

## Dataset Description

The machine learning dataset is built from 357 PSL matches, of which 354 have a known winner.

| Dataset Information | Count |
|---|---:|
| Total PSL Matches | 357 |
| Matches with Known Winner | 354 |
| Training Matches (oldest 80%) | 283 |
| Testing Matches (newest 20%) | 71 |

The model is evaluated on the 71 test matches. The model saved for the application is then trained on all 354 matches.

## Input Features and Target Variable

The model uses the following input features:

- Team1
- Team2
- Venue
- Toss_Winner
- Toss_Decision
- Season

**Target Variable:** `Match_Winner`

The target variable represents the team that won the match.

## Model Evaluation Results

| Evaluation Metric | Result |
|---|---:|
| Overall Accuracy | 53.52% |
| Known-Team Accuracy | 58.73% |
| Weighted Precision | 60.63% |
| Weighted Recall | 53.52% |
| Weighted F1-score | 52.43% |
| Baseline: always pick the toss winner | 54.93% |

## Important Observations

1. The model achieved 53.52% accuracy on the test matches.
2. This is not better than the simple baseline of picking the toss winner (54.93%).
3. Hyderabad Kingsmen and Rawalpindiz do not appear in the training matches.
4. The model missed 7 of the 8 test matches won by these unseen teams.
5. Known-team accuracy was 58.73% across 63 matches.

## Limitations

- **Weak predictive signal:** Teams, venue, toss and season say little about who wins a T20 match.
- **Limited Historical Data:** 354 matches is a small dataset.
- **Unseen Teams:** Newly introduced teams have very little history.
- **No player information:** Squads and player form are not used.

## Conclusion

The model demonstrates a complete machine learning workflow, but its accuracy is close to chance. Its scores should not be treated as reliable winning probabilities.
