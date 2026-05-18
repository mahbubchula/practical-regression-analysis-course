# Module 6: Categorical Predictors

## Purpose

Many research variables are categories: mode choice, region, gender, treatment group, road type, or education level. Regression handles categories using indicator variables.

## Learning Objectives

After this module, learners should be able to:

- Use dummy variables for categorical predictors.
- Interpret reference groups.
- Avoid the dummy-variable trap.
- Report group differences clearly.

## Binary Predictor

For a binary predictor:

```text
y = beta0 + beta1*car_access + error
```

If `car_access = 1` for people with car access and `0` otherwise, then `beta1` is the expected difference between those two groups.

## Multi-Category Predictor

For travel mode with categories:

- bus
- car
- rail

Choose one reference category, such as bus. The model includes:

```text
car_mode
rail_mode
```

The omitted group is bus.

## Interpretation

If `car_mode = -5.2`, then car users have 5.2 minutes lower expected commute time than bus users, holding other variables constant.

## Reference Group

The reference group should be:

- Meaningful
- Common in the data
- Useful for interpretation

Changing the reference group changes coefficient wording, but not model predictions.

## Common Mistakes

- Including all categories plus an intercept.
- Forgetting the reference group.
- Treating category codes like real numeric distances.
- Reporting coefficients without explaining comparison groups.

## Practice

1. Choose a categorical predictor.
2. Identify the reference group.
3. Fit a model with dummy variables.
4. Interpret each category coefficient.
5. Create a plot of adjusted group means.

## Lab

Complete [Lab 5: Categorical variables and interactions](../labs/lab05_categorical_interactions.py).

## Next Module

Continue to [Module 7: Interactions and Nonlinearity](07-interactions-nonlinearity.md).
