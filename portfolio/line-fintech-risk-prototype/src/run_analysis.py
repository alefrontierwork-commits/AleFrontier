"""Reproducible offline analysis for the LINE-style fintech risk case study.

The source data is public and simulated. This script intentionally excludes
identifiers and label-generation metadata from model inputs.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

# The sandbox does not permit worker-process creation. Fixing the analysis to
# one thread makes the result reproducible in this constrained environment.
os.environ.setdefault("LOKY_MAX_CPU_COUNT", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np
import pandas as pd
from sklearn.calibration import calibration_curve
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss, precision_score, recall_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "sources" / "simulated-data-transformed" / "data"
OUTPUT_DIR = PROJECT_ROOT / "outputs"

TARGET = "TX_FRAUD"
FORBIDDEN_FEATURES = {
    "TRANSACTION_ID",
    "TX_DATETIME",
    "TX_TIME_SECONDS",
    "TX_TIME_DAYS",
    "CUSTOMER_ID",
    "TERMINAL_ID",
    "TX_FRAUD",
    "TX_FRAUD_SCENARIO",
}

DEV_TRAIN_START = pd.Timestamp("2018-06-11")
DEV_TRAIN_END = pd.Timestamp("2018-08-06")
DEV_VALID_START = pd.Timestamp("2018-08-13")
DEV_VALID_END = pd.Timestamp("2018-08-20")
FINAL_TRAIN_START = pd.Timestamp("2018-06-11")
FINAL_TRAIN_END = pd.Timestamp("2018-08-20")
FINAL_TEST_START = pd.Timestamp("2018-08-27")
FINAL_TEST_END = pd.Timestamp("2018-09-03")


def feature_columns(frame: pd.DataFrame) -> list[str]:
    """Return only non-identifier, non-label model inputs."""
    features = [column for column in frame.columns if column not in FORBIDDEN_FEATURES]
    if TARGET in features or "TX_FRAUD_SCENARIO" in features:
        raise ValueError("Target or scenario metadata leaked into model features.")
    return features


def load_data() -> pd.DataFrame:
    if not DATA_DIR.exists():
        raise FileNotFoundError(
            f"Source data is missing: {DATA_DIR}. Clone the documented public source locally first."
        )
    frames = [pd.read_pickle(file) for file in sorted(DATA_DIR.glob("*.pkl"))]
    if not frames:
        raise FileNotFoundError(f"No pickle files found in {DATA_DIR}")
    return pd.concat(frames, ignore_index=True).sort_values("TX_DATETIME").reset_index(drop=True)


def between(frame: pd.DataFrame, start: pd.Timestamp, end: pd.Timestamp) -> pd.DataFrame:
    return frame.loc[(frame["TX_DATETIME"] >= start) & (frame["TX_DATETIME"] < end)].copy()


def split_plan(frame: pd.DataFrame) -> dict[str, pd.DataFrame]:
    return {
        "dev_train": between(frame, DEV_TRAIN_START, DEV_TRAIN_END),
        "dev_valid": between(frame, DEV_VALID_START, DEV_VALID_END),
        "final_train": between(frame, FINAL_TRAIN_START, FINAL_TRAIN_END),
        "final_test": between(frame, FINAL_TEST_START, FINAL_TEST_END),
    }


def class_weights(target: pd.Series) -> np.ndarray:
    positives = int(target.sum())
    negatives = len(target) - positives
    if positives == 0 or negatives == 0:
        raise ValueError("Training data must contain both classes.")
    return np.where(target.to_numpy() == 1, negatives / positives, 1.0)


def review_budget_metrics(frame: pd.DataFrame, probabilities: np.ndarray, budget_per_day: int = 100) -> dict[str, float | int]:
    scored = frame[["TX_DATETIME", TARGET]].copy()
    scored["score"] = probabilities
    scored["date"] = scored["TX_DATETIME"].dt.normalize()
    selected = (
        scored.sort_values(["date", "score"], ascending=[True, False])
        .groupby("date", group_keys=False)
        .head(budget_per_day)
    )
    positives = int(scored[TARGET].sum())
    selected_positives = int(selected[TARGET].sum())
    return {
        "review_budget_per_day": budget_per_day,
        "reviewed_transactions": int(len(selected)),
        "frauds_in_review_queue": selected_positives,
        "precision_at_100": float(selected_positives / len(selected)) if len(selected) else 0.0,
        "recall_at_100": float(selected_positives / positives) if positives else 0.0,
    }


def evaluate(frame: pd.DataFrame, probabilities: np.ndarray) -> dict[str, object]:
    target = frame[TARGET].to_numpy()
    calibration_true, calibration_pred = calibration_curve(target, probabilities, n_bins=10, strategy="quantile")
    threshold = 0.5
    prediction = (probabilities >= threshold).astype(int)
    return {
        "rows": int(len(frame)),
        "fraud_rate": float(target.mean()),
        "pr_auc": float(average_precision_score(target, probabilities)),
        "brier_score": float(brier_score_loss(target, probabilities)),
        "precision_at_0_5": float(precision_score(target, prediction, zero_division=0)),
        "recall_at_0_5": float(recall_score(target, prediction, zero_division=0)),
        "review_budget": review_budget_metrics(frame, probabilities),
        "calibration": [
            {"mean_predicted_probability": float(pred), "observed_fraud_rate": float(observed)}
            for pred, observed in zip(calibration_pred, calibration_true)
        ],
    }


def fit_and_score(train: pd.DataFrame, assessment: pd.DataFrame, features: list[str]) -> dict[str, object]:
    x_train, y_train = train[features], train[TARGET]
    x_assessment = assessment[features]
    weights = class_weights(y_train)

    logistic = Pipeline(
        [
            ("scale", StandardScaler()),
            ("model", LogisticRegression(max_iter=500, random_state=42)),
        ]
    )
    logistic.fit(x_train, y_train, model__sample_weight=weights)

    tree = HistGradientBoostingClassifier(
        learning_rate=0.08,
        max_iter=150,
        max_leaf_nodes=31,
        l2_regularization=1.0,
        random_state=42,
    )
    tree.fit(x_train, y_train, sample_weight=weights)

    return {
        "logistic_regression": evaluate(assessment, logistic.predict_proba(x_assessment)[:, 1]),
        "hist_gradient_boosting": evaluate(assessment, tree.predict_proba(x_assessment)[:, 1]),
    }


def profile(frame: pd.DataFrame, features: list[str]) -> dict[str, object]:
    numeric = frame[features].select_dtypes(include="number")
    correlations = numeric.corr().abs()
    pairs: list[dict[str, object]] = []
    for index, left in enumerate(correlations.columns):
        for right in correlations.columns[index + 1 :]:
            value = float(correlations.loc[left, right])
            if value >= 0.8:
                pairs.append({"left": left, "right": right, "absolute_correlation": value})
    amount = frame["TX_AMOUNT"]
    return {
        "rows": int(len(frame)),
        "columns": int(len(frame.columns)),
        "date_range": {"start": frame["TX_DATETIME"].min().isoformat(), "end": frame["TX_DATETIME"].max().isoformat()},
        "grain": "One row is one simulated payment-card transaction.",
        "null_counts": {column: int(count) for column, count in frame.isna().sum().items()},
        "full_row_duplicates": int(frame.duplicated().sum()),
        "transaction_id_duplicates": int(frame["TRANSACTION_ID"].duplicated().sum()),
        "fraud_rate": float(frame[TARGET].mean()),
        "amount_summary": {"min": float(amount.min()), "p50": float(amount.quantile(0.5)), "p95": float(amount.quantile(0.95)), "max": float(amount.max()), "skew": float(amount.skew())},
        "strong_feature_correlations": pairs,
    }


def render_model_card(features: list[str], splits: dict[str, pd.DataFrame], development: dict[str, object], final: dict[str, object]) -> str:
    lines = [
        "# Model and validation note",
        "",
        "## Scope",
        "",
        "This is an offline prototype using public simulated transactions. It does not represent a production fraud system or financial decision policy.",
        "",
        "## Inputs excluded to prevent direct leakage",
        "",
        "- Identifiers: TRANSACTION_ID, CUSTOMER_ID, TERMINAL_ID",
        "- Label and simulator metadata: TX_FRAUD, TX_FRAUD_SCENARIO",
        "",
        "## Model inputs",
        "",
        *[f"- {feature}" for feature in features],
        "",
        "## Time-based splits",
        "",
        *[f"- {name}: {len(part):,} transactions, {int(part[TARGET].sum()):,} simulated frauds" for name, part in splits.items()],
        "",
        "## Results",
        "",
        "| Stage | Model | PR-AUC | Brier score | Precision@100 | Recall@100 |",
        "| --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for stage, results in (("Development validation", development), ("Final out-of-time test", final)):
        for model, metrics in results.items():
            budget = metrics["review_budget"]
            lines.append(
                f"| {stage} | {model} | {metrics['pr_auc']:.4f} | {metrics['brier_score']:.4f} | {budget['precision_at_100']:.4f} | {budget['recall_at_100']:.4f} |"
            )
    lines.extend(
        [
            "",
            "## Interpretation boundary",
            "",
            "Precision@100 and Recall@100 assume a portfolio-only review capacity of 100 transactions per day. They do not prove prevented losses, customer impact, fairness, regulatory compliance, or online performance.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    frame = load_data()
    features = feature_columns(frame)
    splits = split_plan(frame)
    development = fit_and_score(splits["dev_train"], splits["dev_valid"], features)
    final = fit_and_score(splits["final_train"], splits["final_test"], features)

    (OUTPUT_DIR / "data_profile.json").write_text(json.dumps(profile(frame, features), indent=2), encoding="utf-8")
    (OUTPUT_DIR / "metrics.json").write_text(json.dumps({"development_validation": development, "final_out_of_time_test": final}, indent=2), encoding="utf-8")
    (OUTPUT_DIR / "model_card.md").write_text(render_model_card(features, splits, development, final), encoding="utf-8")
    print(f"Wrote outputs to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
