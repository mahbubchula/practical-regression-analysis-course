# Module 4: Multiple Linear Regression

## Purpose

Multiple regression models an outcome using more than one predictor. It is used to adjust for confounding variables, improve prediction, and estimate associations while holding other variables constant.

## Learning Objectives

After this module, learners should be able to:

- Fit multiple linear regression.
- Interpret adjusted coefficients.
- Explain the role of control variables.
- Recognize multicollinearity.

## Model

```text
y_i = beta0 + beta1*x1_i + beta2*x2_i + beta3*x3_i + error_i
```

Each coefficient is interpreted while holding the other predictors constant.

## Adjusted Interpretation

If:

```text
commute_time = beta0 + beta1*distance + beta2*income + beta3*car_access + error
```

then `beta1` is the expected change in commute time for one additional kilometer, holding income and car access constant.

## Why Add Controls?

Controls are added when they are relevant to the research question, theory, or design.

Good reasons:

- Reduce confounding.
- Improve precision.
- Account for known predictors.
- Test robustness.

Weak reasons:

- Add every available variable.
- Search for significance.
- Maximize R-squared without theory.

## Multicollinearity

Multicollinearity occurs when predictors are highly related. It can make coefficients unstable and standard errors large.

Signs:

- High correlation between predictors.
- Large variance inflation factor.
- Coefficients change dramatically when predictors are added or removed.

## Practical Steps

1. Start with a theoretically meaningful model.
2. Add controls in blocks.
3. Compare coefficient changes.
4. Check diagnostics.
5. Interpret adjusted effects carefully.

## Practice

1. Fit a two-predictor model.
2. Add a third predictor.
3. Compare the main coefficient before and after adjustment.
4. Check predictor correlations.
5. Explain whether adjustment changed the conclusion.

## Lab

Complete [Lab 3: Multiple regression](../labs/lab03_multiple_regression.py).

## Next Module

Continue to [Module 5: Assumptions and Diagnostics](05-assumptions-diagnostics.md).
