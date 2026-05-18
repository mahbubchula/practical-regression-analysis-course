"""Lab 5: Categorical predictors and interactions."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import statsmodels.formula.api as smf


def main() -> None:
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    data = pd.read_csv("datasets/transport_survey.csv")

    model = smf.ols("commute_time_min ~ distance_km * C(mode) + peak_period", data=data).fit()
    print(model.summary())

    distances = [8, 14, 20, 26]
    modes = sorted(data["mode"].unique())
    scenario_rows = []
    for mode in modes:
        for distance in distances:
            scenario_rows.append({"distance_km": distance, "mode": mode, "peak_period": 1})
    scenarios = pd.DataFrame(scenario_rows)
    scenarios["predicted_commute_time"] = model.predict(scenarios)
    print("\nPrediction scenarios:")
    print(scenarios)
    scenarios.to_csv(output_dir / "lab05_interaction_predictions.csv", index=False)

    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(8, 5))
    sns.lineplot(data=scenarios, x="distance_km", y="predicted_commute_time", hue="mode", marker="o")
    plt.title("Predicted commute time by distance and mode")
    plt.xlabel("Distance (km)")
    plt.ylabel("Predicted commute time")
    plt.tight_layout()
    plt.savefig(output_dir / "lab05_interaction_plot.png", dpi=160)


if __name__ == "__main__":
    main()
