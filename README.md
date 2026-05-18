# Practical Regression Analysis: From Research Question to Report

Complete practical course on regression analysis for students, researchers, and applied analysts. The course focuses on how to use regression responsibly in real research workflows, not only how to run software commands.

Created by Mahbub Hassan for classroom teaching, self-study, and research-lab training.

## What This Course Teaches

Regression analysis is used to study relationships between an outcome and one or more predictors. This course teaches the complete applied workflow:

- Turn a research question into a regression model.
- Prepare and explore data before modeling.
- Fit simple and multiple linear regression.
- Interpret coefficients correctly.
- Check assumptions and diagnose model problems.
- Work with categorical predictors and interactions.
- Compare models without overclaiming.
- Use regression for prediction and explanation.
- Write a professional regression results section.

## Who This Course Is For

- Undergraduate and graduate students
- Thesis and dissertation researchers
- Transportation, social science, public health, business, and policy students
- Researchers who need practical statistical analysis skills
- Beginners who know basic statistics and want a complete applied workflow

## Course Structure

| Week | Module | Main Outcome |
|---|---|---|
| 1 | [Regression Thinking](modules/01-regression-thinking.md) | Understand what regression can and cannot answer |
| 2 | [Data Preparation and EDA](modules/02-data-preparation-eda.md) | Prepare clean data and inspect relationships |
| 3 | [Simple Linear Regression](modules/03-simple-linear-regression.md) | Fit and interpret one-predictor models |
| 4 | [Multiple Linear Regression](modules/04-multiple-linear-regression.md) | Control for multiple predictors |
| 5 | [Assumptions and Diagnostics](modules/05-assumptions-diagnostics.md) | Check residuals, leverage, outliers, and fit |
| 6 | [Categorical Predictors](modules/06-categorical-predictors.md) | Use dummy variables and interpret group differences |
| 7 | [Interactions and Nonlinearity](modules/07-interactions-nonlinearity.md) | Model conditional effects and curves |
| 8 | [Model Selection and Validation](modules/08-model-selection-validation.md) | Compare models and avoid overfitting |
| 9 | [Prediction and Uncertainty](modules/09-prediction-uncertainty.md) | Produce predictions with intervals |
| 10 | [Reporting Regression Results](modules/10-reporting-results.md) | Write tables, figures, and interpretation |
| 11 | [Common Extensions](modules/11-common-extensions.md) | Understand logistic, count, and panel extensions |
| 12 | [Capstone Workflow](modules/12-capstone-workflow.md) | Complete a practical regression analysis project |

## Practical Labs

| Lab | Topic | File |
|---|---|---|
| 1 | EDA for regression | [lab01_eda.py](labs/lab01_eda.py) |
| 2 | Simple linear regression | [lab02_simple_regression.py](labs/lab02_simple_regression.py) |
| 3 | Multiple regression | [lab03_multiple_regression.py](labs/lab03_multiple_regression.py) |
| 4 | Diagnostics | [lab04_diagnostics.py](labs/lab04_diagnostics.py) |
| 5 | Categorical variables and interactions | [lab05_categorical_interactions.py](labs/lab05_categorical_interactions.py) |
| 6 | Prediction and reporting | [lab06_prediction_reporting.py](labs/lab06_prediction_reporting.py) |

## Assignments

- [Assignment 1: Data Preparation and EDA](assignments/assignment01-eda.md)
- [Assignment 2: Simple Regression Interpretation](assignments/assignment02-simple-regression.md)
- [Assignment 3: Multiple Regression and Diagnostics](assignments/assignment03-multiple-diagnostics.md)
- [Assignment 4: Interactions and Prediction](assignments/assignment04-interactions-prediction.md)
- [Capstone Project](assignments/capstone-project.md)

## Quick Start

Clone the repository:

```bash
git clone https://github.com/mahbubchula/practical-regression-analysis-course.git
cd practical-regression-analysis-course
```

Install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Run a lab:

```bash
python labs/lab01_eda.py
```

## Datasets

Synthetic teaching datasets are included:

- `transport_survey.csv`: travel behavior and commute-time data
- `housing_sample.csv`: housing price predictors
- `student_performance.csv`: study time, attendance, and exam scores

These are synthetic datasets for teaching. They should not be interpreted as real-world measurements.

## Software

The course uses:

- Python
- pandas
- NumPy
- Matplotlib
- Seaborn
- statsmodels
- scikit-learn

## Repository Map

```text
practical-regression-analysis-course/
  README.md
  syllabus.md
  index.html
  modules/
  labs/
  assignments/
  datasets/
  templates/
  slides/
  assets/
```

## License

Course materials are intended for open teaching and learning with attribution. Code examples are released under the MIT License.
