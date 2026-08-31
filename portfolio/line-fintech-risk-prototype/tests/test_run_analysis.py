import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from run_analysis import FORBIDDEN_FEATURES, feature_columns, review_budget_metrics, split_plan
from build_portfolio_evidence import select_review_queue


def test_feature_columns_exclude_identifiers_and_label_metadata():
    frame = pd.DataFrame({"TX_AMOUNT": [10.0], "TX_FRAUD": [0], "TX_FRAUD_SCENARIO": [0], "CUSTOMER_ID": [1]})
    assert feature_columns(frame) == ["TX_AMOUNT"]
    assert FORBIDDEN_FEATURES.isdisjoint(feature_columns(frame))


def test_split_plan_keeps_development_and_final_test_disjoint():
    frame = pd.DataFrame(
        {
            "TX_DATETIME": pd.to_datetime(["2018-06-11", "2018-08-13", "2018-08-27"]),
            "TX_FRAUD": [0, 1, 0],
        }
    )
    splits = split_plan(frame)
    development_dates = set(splits["dev_train"]["TX_DATETIME"]) | set(splits["dev_valid"]["TX_DATETIME"])
    final_test_dates = set(splits["final_test"]["TX_DATETIME"])
    assert development_dates.isdisjoint(final_test_dates)


def test_review_budget_is_applied_per_day():
    frame = pd.DataFrame(
        {
            "TX_DATETIME": pd.to_datetime(["2018-08-27", "2018-08-27", "2018-08-28", "2018-08-28"]),
            "TX_FRAUD": [1, 0, 1, 0],
        }
    )
    metrics = review_budget_metrics(frame, probabilities=[0.9, 0.1, 0.8, 0.2], budget_per_day=1)
    assert metrics["reviewed_transactions"] == 2
    assert metrics["frauds_in_review_queue"] == 2
    assert metrics["recall_at_100"] == 1.0


def test_review_queue_selects_only_the_daily_budget():
    frame = pd.DataFrame(
        {
            "TX_DATETIME": pd.to_datetime(["2018-08-27", "2018-08-27", "2018-08-28", "2018-08-28"]),
            "TX_FRAUD": [0, 1, 0, 1],
            "TX_AMOUNT": [10.0, 20.0, 30.0, 40.0],
            "TX_DURING_WEEKEND": [0, 0, 0, 0],
            "TX_DURING_NIGHT": [0, 0, 0, 0],
        }
    )
    queue = select_review_queue(frame, probabilities=[0.1, 0.9, 0.8, 0.2], budget_per_day=1)
    assert int(queue["in_review_queue"].sum()) == 2
    assert int(queue.loc[queue["in_review_queue"], "TX_FRAUD"].sum()) == 1
