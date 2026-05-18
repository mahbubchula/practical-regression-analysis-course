"""Lab 6: Prediction and reporting."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import statsmodels.formula.api as smf


def main() -> None:
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    data = pd.read_csv("datasets/student_performance.csv")
    model = smf.ols(
        "exam_score ~ study_hours + attendance_pct + sleep_hours + part_time_job + C(program)",
        data=data,
    ).fit()

    print(model.summary())

    scenarios = pd.DataFrame(
        {
            "study_hours": [6, 10, 14],
            "attendance_pct": [75, 85, 95],
            "sleep_hours": [6.2, 7.0, 7.6],
            "part_time_job": [1, 0, 0],
            "program": ["C", "B", "A"],
        }
    )
    prediction = model.get_prediction(scenarios).summary_frame(alpha=0.05)
    results = pd.concat([scenarios, prediction], axis=1)
    print("\nPrediction scenarios with intervals:")
    print(results)
    results.to_csv(output_dir / "lab06_prediction_table.csv", index=False)

    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(8, 5))
    plt.errorbar(
        x=results["study_hours"],
        y=results["mean"],
        yerr=[
            results["mean"] - results["obs_ci_lower"],
            results["obs_ci_upper"] - results["mean"],
        ],
        fmt="o",
        capsize=5,
        color="#1d4ed8",
    )
    plt.title("Predicted exam score with prediction intervals")
    plt.xlabel("Study hours")
    plt.ylabel("Predicted exam score")
    plt.tight_layout()
    plt.savefig(output_dir / "lab06_prediction_intervals.png", dpi=160)


if __name__ == "__main__":
    main()
