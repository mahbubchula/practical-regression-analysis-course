# Module 2: Data Preparation and Exploratory Data Analysis

## Purpose

Regression quality depends on data quality. This module teaches the preparation and exploratory analysis needed before fitting models.

## Learning Objectives

After this module, learners should be able to:

- Inspect variables and missing values.
- Identify outcome and predictor types.
- Create basic plots for regression analysis.
- Detect obvious data issues before modeling.

## Data Preparation Checklist

Before regression, check:

- Variable names are clear.
- Outcome variable is measured correctly.
- Predictors are in usable units.
- Missing values are documented.
- Categorical variables are coded consistently.
- Outliers are inspected.
- Duplicates are removed or justified.

## Variable Types

| Type | Example | Regression Treatment |
|---|---|---|
| Continuous | commute time, income | Numeric predictor or outcome |
| Binary | yes/no, adopted/not adopted | Dummy variable or logistic outcome |
| Nominal | mode choice, region | Dummy variables |
| Ordinal | satisfaction scale | Careful numeric or ordinal model |
| Count | number of crashes | Count model or transformed outcome |

## Exploratory Plots

Use:

- Histogram for outcome distribution.
- Scatter plot for continuous predictor and outcome.
- Box plot for categorical predictor and outcome.
- Correlation heatmap for numeric predictors.
- Pair plot for several variables.

## Missing Values

Do not ignore missing data automatically. Ask:

- How many values are missing?
- Which variables have missingness?
- Is missingness related to the outcome?
- Is complete-case analysis defensible?
- Is imputation needed?

## Outliers

Outliers can be:

- Data errors
- Rare but valid observations
- Important cases
- Signs of model misspecification

Never delete outliers only because they make the model look cleaner.

## Practice

1. Load a dataset.
2. Print shape, columns, and data types.
3. Count missing values.
4. Plot the outcome.
5. Plot the main predictor against the outcome.
6. Write three observations before fitting any model.

## Lab

Complete [Lab 1: EDA for regression](../labs/lab01_eda.py).

## Assignment

Start [Assignment 1: Data Preparation and EDA](../assignments/assignment01-eda.md).

## Next Module

Continue to [Module 3: Simple Linear Regression](03-simple-linear-regression.md).
