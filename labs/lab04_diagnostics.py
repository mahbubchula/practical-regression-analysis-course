"""Lab 4: Regression diagnostics."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import statsmodels.api as sm
import statsmodels.formula.api as smf


def main() -> None:
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    data = pd.read_csv("datasets/housing_sample.csv")
    model = smf.ols(
        "price_k ~ size_sqm + bedrooms + age_years + distance_center_km + near_transit",
        data=data,
    ).fit()

    print(model.summary())

    influence = model.get_influence()
    data["fitted"] = model.fittedvalues
    data["residual"] = model.resid
    data["cooks_d"] = influence.cooks_distance[0]

    print("\nMost influential observations:")
    print(data.sort_values("cooks_d", ascending=False).head(5)[["house_id", "price_k", "cooks_d"]])

    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=data, x="fitted", y="residual", s=70)
    plt.axhline(0, color="black", linestyle="--", linewidth=1)
    plt.title("Residuals vs fitted values")
    plt.xlabel("Fitted price")
    plt.ylabel("Residual")
    plt.tight_layout()
    plt.savefig(output_dir / "lab04_residuals_fitted.png", dpi=160)

    fig = sm.qqplot(model.resid, line="45", fit=True)
    fig.set_size_inches(8, 5)
    plt.title("Q-Q plot of residuals")
    plt.tight_layout()
    plt.savefig(output_dir / "lab04_qqplot.png", dpi=160)


if __name__ == "__main__":
    main()
