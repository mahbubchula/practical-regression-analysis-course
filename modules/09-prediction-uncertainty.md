# Module 9: Prediction and Uncertainty

## Purpose

Regression can predict outcomes for new observations. Good prediction requires uncertainty, not just point estimates.

## Learning Objectives

After this module, learners should be able to:

- Generate fitted values and predictions.
- Distinguish confidence intervals from prediction intervals.
- Evaluate prediction error.
- Communicate prediction uncertainty.

## Fitted Values and Predictions

A fitted value is the model prediction for an observation used to estimate the model.

A prediction is the estimated outcome for a new observation.

## Confidence Interval vs Prediction Interval

| Interval | Meaning |
|---|---|
| Confidence interval for mean | Uncertainty about average outcome at predictor values |
| Prediction interval | Uncertainty about one future observation |

Prediction intervals are wider because individual outcomes include residual variation.

## Example

For a household with:

- Distance: 12 km
- Transit mode
- Peak travel

The model may predict:

```text
Expected commute time: 36 minutes
95% prediction interval: 24 to 48 minutes
```

The interval communicates that individual travel times vary.

## Prediction Workflow

1. Define realistic scenarios.
2. Generate predicted values.
3. Add confidence or prediction intervals.
4. Plot predictions.
5. Explain uncertainty and limitations.

## Practice

1. Define three prediction scenarios.
2. Generate predicted outcomes.
3. Create a prediction table.
4. Plot predicted values with intervals.
5. Explain which prediction is most uncertain and why.

## Lab

Complete [Lab 6: Prediction and reporting](../labs/lab06_prediction_reporting.py).

## Next Module

Continue to [Module 10: Reporting Regression Results](10-reporting-results.md).
