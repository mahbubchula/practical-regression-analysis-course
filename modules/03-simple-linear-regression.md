# Module 3: Simple Linear Regression

## Purpose

Simple linear regression models one continuous outcome using one predictor. It is the foundation for understanding more complex regression models.

## Learning Objectives

After this module, learners should be able to:

- Fit a simple linear regression model.
- Interpret intercept, slope, standard error, confidence interval, p-value, and R-squared.
- Plot fitted values and residuals.
- Explain practical meaning in words.

## Model

```text
y_i = beta0 + beta1*x_i + error_i
```

where:

- `beta0` is the expected outcome when `x = 0`.
- `beta1` is the expected change in outcome for a one-unit increase in `x`.
- `error_i` is the difference between observed and fitted value.

## Example

Question:

```text
How is commute distance associated with commute time?
```

Model:

```text
commute_time = beta0 + beta1*distance_km + error
```

If `beta1 = 1.8`, then each additional kilometer is associated with 1.8 additional minutes of commute time on average.

## Interpreting Output

| Output | Meaning |
|---|---|
| Coefficient | Estimated association |
| Standard error | Uncertainty in coefficient estimate |
| Confidence interval | Plausible range of coefficient values under assumptions |
| p-value | Compatibility with a zero-effect null model |
| R-squared | Proportion of outcome variation explained by model |
| Residual standard error | Typical size of residuals |

## Common Mistakes

- Saying "X causes Y" from a simple regression without design support.
- Interpreting the intercept when `x = 0` is impossible or meaningless.
- Judging the model only by p-values.
- Ignoring plots and residuals.

## Practice

1. Fit a simple regression with one predictor.
2. Write the fitted equation.
3. Interpret the slope in one sentence.
4. Interpret R-squared in one sentence.
5. Plot observed data and fitted line.

## Lab

Complete [Lab 2: Simple linear regression](../labs/lab02_simple_regression.py).

## Assignment

Start [Assignment 2: Simple Regression Interpretation](../assignments/assignment02-simple-regression.md).

## Next Module

Continue to [Module 4: Multiple Linear Regression](04-multiple-linear-regression.md).
