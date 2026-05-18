# Module 1: Regression Thinking

## Purpose

Regression analysis is a method for studying how an outcome changes with one or more predictors. It can be used for explanation, adjustment, prediction, and communication of patterns in data.

## Learning Objectives

After this module, learners should be able to:

- Explain what regression analysis does.
- Distinguish outcome variables from predictor variables.
- Separate association, prediction, and causation.
- Write a regression-ready research question.

## Core Idea

Regression models the expected value of an outcome as a function of predictors.

Simple form:

```text
outcome = systematic pattern + unexplained variation
```

Linear regression form:

```text
y = beta0 + beta1*x + error
```

where:

- `y` is the outcome.
- `x` is the predictor.
- `beta0` is the intercept.
- `beta1` is the slope.
- `error` is unexplained variation.

## Research Question Examples

Good regression questions:

- How is commute distance associated with commute time?
- After controlling for income and charger access, is commute distance associated with EV adoption?
- Which housing characteristics predict house price?
- How much do attendance and study time explain exam score variation?

Weak regression questions:

- Is my model good?
- Can I put all variables into regression?
- Which variable is significant?

The model should serve the question, not the opposite.

## Association, Prediction, and Causation

| Goal | Main Question | Warning |
|---|---|---|
| Association | How are variables related? | Association is not causation |
| Prediction | How accurately can we predict new cases? | Interpretability may be weaker |
| Causal inference | What would happen if we changed X? | Requires design assumptions |

Regression can support causal analysis only when the research design is credible.

## Practical Workflow

1. Define the research question.
2. Identify the outcome variable.
3. Identify predictors and controls.
4. Inspect the data.
5. Fit the model.
6. Check diagnostics.
7. Interpret results.
8. Report limitations.

## Practice

1. Write one regression question from your field.
2. Identify the outcome.
3. Identify one main predictor.
4. Identify two possible control variables.
5. State whether your goal is association, prediction, or causation.

## Next Module

Continue to [Module 2: Data Preparation and EDA](02-data-preparation-eda.md).
