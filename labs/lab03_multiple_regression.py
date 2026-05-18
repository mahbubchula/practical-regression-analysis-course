"""Lab 3: Multiple linear regression."""

from pathlib import Path

import pandas as pd
import statsmodels.formula.api as smf


def main() -> None:
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    data = pd.read_csv("datasets/transport_survey.csv")

    simple = smf.ols("commute_time_min ~ distance_km", data=data).fit()
    adjusted = smf.ols(
        "commute_time_min ~ distance_km + income_k + age + car_access + peak_period",
        data=data,
    ).fit()

    comparison = pd.DataFrame(
        {
            "model": ["simple", "adjusted"],
            "distance_coef": [simple.params["distance_km"], adjusted.params["distance_km"]],
            "distance_pvalue": [simple.pvalues["distance_km"], adjusted.pvalues["distance_km"]],
            "r_squared": [simple.rsquared, adjusted.rsquared],
            "adj_r_squared": [simple.rsquared_adj, adjusted.rsquared_adj],
        }
    )

    print(adjusted.summary())
    print("\nModel comparison:")
    print(comparison)
    comparison.to_csv(output_dir / "lab03_model_comparison.csv", index=False)


if __name__ == "__main__":
    main()
