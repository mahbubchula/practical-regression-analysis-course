# Module 7: Interactions and Nonlinearity

## Purpose

Regression does not require every relationship to be simple and constant. Interactions and nonlinear terms help model more realistic patterns.

## Learning Objectives

After this module, learners should be able to:

- Explain interaction effects.
- Fit and interpret interaction terms.
- Add polynomial terms for curved relationships.
- Plot predicted values for interpretation.

## Interaction

An interaction means the effect of one predictor depends on another predictor.

Model:

```text
y = beta0 + beta1*x + beta2*z + beta3*x*z + error
```

Here `beta3` is the interaction coefficient.

## Example

Question:

```text
Is the relationship between commute distance and commute time different for car and transit users?
```

Model:

```text
commute_time = beta0 + beta1*distance + beta2*car + beta3*distance*car + error
```

The distance slope for transit users is `beta1`. The distance slope for car users is `beta1 + beta3`.

## Nonlinearity

A relationship is nonlinear when the slope changes across the range of a predictor.

Common options:

- Add squared term: `x + x^2`
- Log-transform outcome or predictor
- Use splines
- Use categorical bins carefully

## Interpretation Rule

When a model includes interactions or nonlinear terms, do not interpret coefficients alone. Plot predicted values.

## Practice

1. Fit a model with an interaction.
2. Write the predicted slope for each group.
3. Create a prediction plot.
4. Fit a model with a squared term.
5. Decide whether the additional complexity improves interpretation.

## Lab

Complete [Lab 5: Categorical variables and interactions](../labs/lab05_categorical_interactions.py).

## Assignment

Start [Assignment 4: Interactions and Prediction](../assignments/assignment04-interactions-prediction.md).

## Next Module

Continue to [Module 8: Model Selection and Validation](08-model-selection-validation.md).
