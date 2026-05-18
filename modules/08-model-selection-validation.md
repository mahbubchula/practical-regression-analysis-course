# Module 8: Model Selection and Validation

## Purpose

Model selection should be guided by research purpose, theory, diagnostics, and predictive performance. This module teaches practical model comparison.

## Learning Objectives

After this module, learners should be able to:

- Compare nested and non-nested regression models.
- Use adjusted R-squared, AIC, BIC, and validation error.
- Understand overfitting.
- Choose a model for explanation or prediction.

## Explanation vs Prediction

Explanatory modeling asks:

```text
What is the estimated relationship between X and Y after adjustment?
```

Predictive modeling asks:

```text
How well does the model predict new observations?
```

The best model for explanation is not always the best model for prediction.

## Common Metrics

| Metric | Use |
|---|---|
| R-squared | Proportion of variation explained |
| Adjusted R-squared | R-squared adjusted for number of predictors |
| AIC | Relative model comparison with penalty |
| BIC | Stronger penalty for complexity |
| RMSE | Prediction error in outcome units |
| MAE | Average absolute prediction error |

## Overfitting

Overfitting occurs when a model captures noise rather than generalizable pattern.

Signs:

- Many predictors with small sample size.
- Excellent training performance but poor test performance.
- Unstable coefficients.
- Model chosen through repeated significance searching.

## Validation Workflow

1. Split data into training and test sets.
2. Fit model on training data.
3. Predict test data.
4. Compare RMSE or MAE.
5. Prefer simpler models when performance is similar.

## Practice

1. Fit three candidate models.
2. Compare adjusted R-squared, AIC, and test RMSE.
3. Identify the simplest defensible model.
4. Explain whether your choice is for explanation or prediction.

## Next Module

Continue to [Module 9: Prediction and Uncertainty](09-prediction-uncertainty.md).
