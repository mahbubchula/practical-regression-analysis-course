"""Lab 2: Simple linear regression."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import statsmodels.formula.api as smf


def main() -> None:
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    data = pd.read_csv("datasets/transport_survey.csv")
    model = smf.ols("commute_time_min ~ distance_km", data=data).fit()

    print(model.summary())
    print("\nInterpretation:")
    print(f"Each additional kilometer is associated with {model.params['distance_km']:.2f} additional commute minutes on average.")

    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(8, 5))
    sns.regplot(data=data, x="distance_km", y="commute_time_min", ci=95, scatter_kws={"s": 65})
    plt.title("Simple regression: commute time by distance")
    plt.xlabel("Distance (km)")
    plt.ylabel("Commute time (minutes)")
    plt.tight_layout()
    plt.savefig(output_dir / "lab02_simple_regression.png", dpi=160)


if __name__ == "__main__":
    main()
