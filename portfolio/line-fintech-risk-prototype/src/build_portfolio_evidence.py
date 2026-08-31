"""Build chart assets and error-analysis evidence for the portfolio case study."""

from __future__ import annotations

import json
import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", str(Path(__file__).resolve().parents[1] / "outputs" / ".mplconfig"))
os.environ.setdefault("LOKY_MAX_CPU_COUNT", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

from run_analysis import OUTPUT_DIR, TARGET, class_weights, feature_columns, load_data, split_plan


def select_review_queue(frame: pd.DataFrame, probabilities: np.ndarray, budget_per_day: int = 100) -> pd.DataFrame:
    scored = frame[["TX_DATETIME", TARGET, "TX_AMOUNT", "TX_DURING_WEEKEND", "TX_DURING_NIGHT"]].copy()
    scored["score"] = probabilities
    scored["date"] = scored["TX_DATETIME"].dt.normalize()
    scored["in_review_queue"] = False
    selected_index = (
        scored.sort_values(["date", "score"], ascending=[True, False])
        .groupby("date", group_keys=False)
        .head(budget_per_day)
        .index
    )
    scored.loc[selected_index, "in_review_queue"] = True
    return scored


def segment_table(scored: pd.DataFrame, column: str) -> list[dict[str, object]]:
    rows = []
    for segment, part in scored.groupby(column, observed=False):
        frauds = int(part[TARGET].sum())
        found = int(part.loc[part["in_review_queue"], TARGET].sum())
        rows.append(
            {
                "segment": str(segment),
                "transactions": int(len(part)),
                "frauds": frauds,
                "fraud_rate": float(part[TARGET].mean()),
                "reviewed": int(part["in_review_queue"].sum()),
                "frauds_found": found,
                "frauds_missed": frauds - found,
                "recall_in_segment": float(found / frauds) if frauds else None,
            }
        )
    return rows


def build_error_report(scored: pd.DataFrame) -> dict[str, object]:
    report = scored.copy()
    report["week_part"] = report["TX_DURING_WEEKEND"].map({0: "weekday", 1: "weekend"})
    report["time_part"] = report["TX_DURING_NIGHT"].map({0: "daytime", 1: "night"})
    report["amount_band"] = pd.cut(
        report["TX_AMOUNT"],
        bins=[-0.01, 20, 50, 100, float("inf")],
        labels=["under_20", "20_to_49", "50_to_99", "100_plus"],
        right=False,
    )
    return {
        "definition": "Missed fraud means a simulated fraud that was outside the portfolio-only top-100-per-day review queue.",
        "segments": {
            "week_part": segment_table(report, "week_part"),
            "time_part": segment_table(report, "time_part"),
            "amount_band": segment_table(report, "amount_band"),
        },
    }


def chart_model_comparison(metrics: dict[str, object], destination: Path) -> None:
    final = metrics["final_out_of_time_test"]
    models = ["Logistic", "HGB"]
    keys = ["logistic_regression", "hist_gradient_boosting"]
    values = {
        "PR-AUC": [final[key]["pr_auc"] for key in keys],
        "Precision@100": [final[key]["review_budget"]["precision_at_100"] for key in keys],
        "Recall@100": [final[key]["review_budget"]["recall_at_100"] for key in keys],
    }
    figure, axes = plt.subplots(1, 3, figsize=(11, 3.8), constrained_layout=True)
    colors = ["#7D8AA8", "#0F766E"]
    for axis, (label, series) in zip(axes, values.items()):
        bars = axis.bar(models, series, color=colors)
        axis.set_ylim(0, 0.85)
        axis.set_title(label)
        axis.set_ylabel("score")
        axis.tick_params(axis="x", labelrotation=16)
        for bar, value in zip(bars, series):
            axis.text(bar.get_x() + bar.get_width() / 2, value + 0.02, f"{value:.3f}", ha="center", va="bottom")
    figure.suptitle("Final out-of-time test: model comparison", fontsize=14)
    figure.savefig(destination, dpi=180, bbox_inches="tight")
    plt.close(figure)


def chart_missed_fraud(error_report: dict[str, object], destination: Path) -> None:
    table = error_report["segments"]["amount_band"]
    labels = [row["segment"] for row in table]
    found = [row["frauds_found"] for row in table]
    missed = [row["frauds_missed"] for row in table]
    figure, axis = plt.subplots(figsize=(7.4, 4.2), constrained_layout=True)
    axis.bar(labels, found, label="Frauds in review queue", color="#0F766E")
    axis.bar(labels, missed, bottom=found, label="Frauds missed", color="#D97706")
    axis.set_title("Final test frauds found vs missed by amount band")
    axis.set_ylabel("simulated fraud transactions")
    axis.legend(frameon=False)
    figure.savefig(destination, dpi=180, bbox_inches="tight")
    plt.close(figure)


def chart_time_split(destination: Path) -> None:
    phases = [
        ("Dev train", "2018-06-11", "2018-08-06", "#4C6A92"),
        ("Label delay", "2018-08-06", "2018-08-13", "#A8B2BF"),
        ("Dev validation", "2018-08-13", "2018-08-20", "#0F766E"),
        ("Final train", "2018-06-11", "2018-08-20", "#4C6A92"),
        ("Label delay", "2018-08-20", "2018-08-27", "#A8B2BF"),
        ("Final test", "2018-08-27", "2018-09-03", "#D97706"),
    ]
    figure, axis = plt.subplots(figsize=(10, 3.8), constrained_layout=True)
    legend_handles = {}
    for lane, phase_group in enumerate((phases[:3], phases[3:])):
        for label, start, end, color in phase_group:
            start_num = pd.Timestamp(start).toordinal()
            width = pd.Timestamp(end).toordinal() - start_num
            bar = axis.barh(lane, width, left=start_num, color=color, height=0.48, label=label)
            legend_handles.setdefault(label, bar[0])
            if width >= 14:
                axis.text(start_num + width / 2, lane, label, ha="center", va="center", fontsize=9, color="white")
    axis.set_yticks([0, 1], ["Development", "Final evaluation"])
    axis.set_xlabel("calendar date")
    ticks = [pd.Timestamp(value) for value in ["2018-06-11", "2018-07-02", "2018-07-23", "2018-08-13", "2018-09-03"]]
    axis.set_xticks([tick.toordinal() for tick in ticks], [tick.strftime("%b %d") for tick in ticks])
    axis.set_title("Time-based split with 7-day label delay")
    axis.legend(legend_handles.values(), legend_handles.keys(), frameon=False, loc="upper center", ncols=4, bbox_to_anchor=(0.5, -0.18))
    figure.savefig(destination, dpi=180, bbox_inches="tight")
    plt.close(figure)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    metrics = json.loads((OUTPUT_DIR / "metrics.json").read_text(encoding="utf-8"))
    frame = load_data()
    splits = split_plan(frame)
    features = feature_columns(frame)
    train, test = splits["final_train"], splits["final_test"]
    model = HistGradientBoostingClassifier(
        learning_rate=0.08,
        max_iter=150,
        max_leaf_nodes=31,
        l2_regularization=1.0,
        random_state=42,
    )
    model.fit(train[features], train[TARGET], sample_weight=class_weights(train[TARGET]))
    scored = select_review_queue(test, model.predict_proba(test[features])[:, 1])
    report = build_error_report(scored)
    (OUTPUT_DIR / "error_analysis.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    chart_model_comparison(metrics, OUTPUT_DIR / "model_comparison.png")
    chart_missed_fraud(report, OUTPUT_DIR / "missed_fraud_by_amount.png")
    chart_time_split(OUTPUT_DIR / "time_split.png")
    print(f"Wrote error analysis and chart assets to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
