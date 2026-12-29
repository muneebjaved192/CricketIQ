# CricketIQ — Random Forest Model Comparison

## Experiment 1: Basic Random Forest
- Input features: 6
- Training matches: 280
- Testing matches: 70
- Overall accuracy: 54.29%
- Known-team accuracy: 61.29%
- Weighted F1-score: 52%

## Experiment 2: Random Forest with Historical Features
- Input features: 12
- Training matches: 280
- Testing matches: 70
- Overall accuracy: 50.00%
- Known-team accuracy: 56.45%
- Weighted F1-score: 46%

## Comparison
Adding six historical team performance features reduced overall accuracy from 54.29% to 50.00%.

## Findings
Historical features did not improve the model's predictive performance in this experiment. Possible reasons include the small dataset, limited historical information, and unseen teams in the testing period.

## Conclusion
The basic Random Forest model performed better than the historical-feature version on the same chronological test set. The basic model is therefore the current preferred baseline, subject to further validation.


# Feature Importance Analysis

Feature importance analysis was performed using Permutation Importance on the known-team test matches (62 matches).

The results showed that **Toss_Winner (0.2790)** was the most influential feature in the Random Forest V1 model. Team1 (0.1379) and Team2 (0.1194) were the second and third most important features.

Venue (0.0234), Season (0.0194), and Toss_Decision (0.0153) had comparatively lower importance.

This analysis suggests that toss winner and team identity were more useful to the model than the other selected features. However, these findings are specific to this dataset and test sample and do not establish a causal relationship.

The analysis was conducted on only 62 known-team test matches, so the results should be interpreted cautiously.