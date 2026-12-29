# CricketIQ — Machine Learning Findings

## Model
Random Forest Classifier

## Dataset
- Total PSL matches: 357
- Matches with known winner: 350
- Training matches: 280
- Testing matches: 70

## Input Features
- Team1
- Team2
- Venue
- Toss_Winner
- Toss_Decision
- Season

## Target Variable
Match_Winner

## Evaluation Results

| Metric | Result |
|---|---:|
| Overall Accuracy | 54.29% |
| Known-Team Accuracy | 61.29% |
| Weighted Precision | 56% |
| Weighted Recall | 54% |
| Weighted F1-score | 52% |

## Important Observations
1. The model achieved 54.29% accuracy on the complete testing dataset.
2. Accuracy on matches involving previously observed teams was 61.29%.
3. Hyderabad Kingsmen and Rawalpindiz were unseen during training.
4. The model did not correctly predict any of the 8 unseen-team matches.
5. The dataset is relatively small, containing 350 matches with known winners.

## Limitations
- Limited historical match data.
- New teams were not represented in training data.
- Model performance may vary across seasons.
- Predictions are based on limited pre-match information.

## Conclusion
The initial Random Forest model demonstrates moderate predictive performance. Further feature engineering and evaluation are required before using it for practical match predictions.