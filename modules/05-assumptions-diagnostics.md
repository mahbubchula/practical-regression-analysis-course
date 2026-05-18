# Module 5: Assumptions and Diagnostics

## Purpose

Regression assumptions should be checked, not memorized and forgotten. This module teaches practical diagnostics.

## Learning Objectives

After this module, learners should be able to:

- Check linearity, residual spread, normality, and influential observations.
- Use residual plots and leverage diagnostics.
- Explain what to do when assumptions are violated.
- Avoid blind trust in regression output.

## Core Assumptions for Linear Regression

| Assumption | Practical Question |
|---|---|
| Linearity | Is the relationship approximately linear? |
| Independent errors | Are observations independent? |
| Constant variance | Are residuals similarly spread across fitted values? |
| Normal residuals | Are residuals roughly normal for inference? |
| No extreme influence | Are a few cases controlling the result? |
| No severe multicollinearity | Are predictors too redundant? |

## Diagnostic Plots

Use:

- Residuals vs fitted values
- Q-Q plot
- Scale-location plot
- Residuals vs each predictor
- Influence plot

## Influential Observations

An influential observation has unusual predictor values and strongly affects the model.

Common tools:

- Leverage
- Studentized residuals
- Cook's distance

Do not remove influential observations automatically. Investigate them.

## Remedies

Possible responses to diagnostic problems:

- Transform the outcome.
- Transform a predictor.
- Add nonlinear terms.
- Add interaction terms.
- Use robust standard errors.
- Use a different model family.
- Improve data quality.

## Practice

1. Plot residuals vs fitted values.
2. Create a Q-Q plot.
3. Calculate Cook's distance.
4. Identify the most influential observation.
5. Explain whether the model is acceptable.

## Lab

Complete [Lab 4: Diagnostics](../labs/lab04_diagnostics.py).

## Assignment

Start [Assignment 3: Multiple Regression and Diagnostics](../assignments/assignment03-multiple-diagnostics.md).

## Next Module

Continue to [Module 6: Categorical Predictors](06-categorical-predictors.md).
