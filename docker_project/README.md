# Assignment 11 — Docker confusion matrix

## Classifier

The classifier is a Decision Tree (`max_depth=3`, `min_samples_leaf=3`, `random_state=42`). The target is `Grade_pct >= 78.25`, where 78.25 is the median grade from the training students only. Class 0 means below the training median and class 1 means equal to or above it.

The three input features are `eda_mean`, `hr_mean` and `temp_mean`.

## Test data

The test set contains 12 rows from students S7–S10. Students S1–S6 were used for training, so the split is by student. The test set is a held-out subset of the project's existing data, used here to check that the saved model can be run.

## Confusion matrix

Rows are actual classes and columns are predicted classes.

```text
          Predicted 0  Predicted 1
Actual 0            7            0
Actual 1            4            1
```

## Run

```bash
docker build -t semester-project .
docker run --rm semester-project
```
