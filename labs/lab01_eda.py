"""Lab 1: Exploratory data analysis for regression."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main() -> None:
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    data = pd.read_csv("datasets/transport_survey.csv")
    print("Shape:", data.shape)
    print("\nData types:")
    print(data.dtypes)
    print("\nMissing values:")
    print(data.isna().sum())
    print("\nSummary:")
    print(data.describe())

    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(8, 5))
    sns.histplot(data["commute_time_min"], bins=10, kde=True, color="#1d4ed8")
    plt.title("Distribution of commute time")
    plt.xlabel("Commute time (minutes)")
    plt.tight_layout()
    plt.savefig(output_dir / "lab01_commute_time_hist.png", dpi=160)

    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=data, x="distance_km", y="commute_time_min", hue="mode", s=70)
    plt.title("Commute time by distance and mode")
    plt.xlabel("Distance (km)")
    plt.ylabel("Commute time (minutes)")
    plt.tight_layout()
    plt.savefig(output_dir / "lab01_distance_scatter.png", dpi=160)


if __name__ == "__main__":
    main()
