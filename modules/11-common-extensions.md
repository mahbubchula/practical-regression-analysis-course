# Module 11: Common Extensions

## Purpose

Linear regression is not always appropriate. This module introduces common extensions so learners know what to use next.

## Learning Objectives

After this module, learners should be able to:

- Recognize when linear regression is not appropriate.
- Explain logistic regression for binary outcomes.
- Explain Poisson regression for count outcomes.
- Understand panel and mixed-effects extensions at a high level.

## Logistic Regression

Use logistic regression when the outcome is binary.

Example:

```text
adopted_ev = yes/no
```

Model:

```text
logit(P(adopted_ev = 1)) = beta0 + beta1*income + beta2*charger_access
```

Coefficients are often interpreted using odds ratios or predicted probabilities.

## Poisson Regression

Use Poisson regression for counts.

Example:

```text
number of crashes per road segment
```

Model:

```text
log(expected_count) = beta0 + beta1*traffic_volume + beta2*road_type
```

If counts are overdispersed, negative binomial regression may be better.

## Mixed-Effects Models

Use mixed-effects models when observations are grouped.

Examples:

- Students within schools
- Trips within people
- Roads within cities
- Repeated observations over time

These models estimate both fixed effects and group-level variation.

## Panel Models

Panel data contain repeated observations over units and time.

Common approaches:

- Fixed effects
- Random effects
- Difference-in-differences
- Dynamic panel models

## Choosing the Next Model

| Problem | Possible Model |
|---|---|
| Binary outcome | Logistic regression |
| Count outcome | Poisson or negative binomial regression |
| Grouped data | Mixed-effects model |
| Repeated time observations | Panel or time-series model |
| Nonlinear relationship | Splines or generalized additive model |

## Practice

1. Give an example where linear regression is inappropriate.
2. Write a logistic regression question.
3. Write a Poisson regression question.
4. Explain why grouped data may require a mixed model.

## Next Module

Continue to [Module 12: Capstone Workflow](12-capstone-workflow.md).
