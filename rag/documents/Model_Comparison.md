# CricketIQ — Random Forest Model Comparison

## Experimental Setup

Two Random Forest experiments were conducted to evaluate whether adding historical team performance features could improve PSL match predictions.

- **Experiment 1:** Basic Random Forest using 6 input features.
- **Experiment 2:** Random Forest using 12 input features, including 6 additional historical team performance features.

Both experiments used the same split of 283 training matches and 71 testing matches.

## Performance Comparison

| Evaluation Metric | Experiment 1: Basic RF | Experiment 2: Historical Features |
|---|---:|---:|
| Input Features | 6 | 12 |
| Training Matches | 283 | 283 |
| Testing Matches | 71 | 71 |
| Overall Accuracy | 52.11% | 52.11% |
| Known-Team Accuracy | 58.73% | 58.73% |
| Weighted F1-score | 49% | 49% |

## Comparison and Observations

Adding six historical team performance features did not change accuracy. The simpler model with 6 features was therefore kept.

## Feature Importance Analysis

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

## Final Model Selection

The saved model is Experiment 1 with two changes: both team orders are used, and each leaf needs at least 3 matches. This setting was chosen by time-ordered cross-validation on the training matches only, so the test matches did not influence the choice.
