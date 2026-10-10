"""Prepare and visualize the collected Garak cabbage API records."""

from __future__ import annotations

import argparse
import csv
import io
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "garak_cabbage_2015_2024.csv"
OUTPUT = HERE / "analysis_output"
SEASON_BY_MONTH = {
    1: "겨울", 2: "겨울", 3: "봄", 4: "봄", 5: "봄",
    6: "여름", 7: "여름", 8: "여름", 9: "가을",
    10: "가을", 11: "가을", 12: "겨울",
}
SEASON_ORDER = ["봄", "여름", "가을", "겨울"]


def export_json_records(source: Path, destination: Path) -> list[dict[str, str]]:
    """Serialize the previously collected CSV rows to JSON without inventing an API response."""
    with source.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise ValueError("Collected CSV has no records")
    destination.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    return rows


def prepare(json_path: Path) -> pd.DataFrame:
    records = json.loads(json_path.read_text(encoding="utf-8"))
    df = pd.DataFrame(records)
    required = {"exmn_ymd", "exmn_dd_prc", "unit", "unit_sz", "vrty_cd"}
    if not required.issubset(df.columns):
        raise ValueError(f"Missing columns: {sorted(required - set(df.columns))}")
    df["date"] = pd.to_datetime(df["exmn_ymd"], format="%Y%m%d", errors="raise")
    df["price"] = pd.to_numeric(df["exmn_dd_prc"], errors="raise")
    df["year"] = df["date"].dt.year
    df["season"] = df["date"].dt.month.map(SEASON_BY_MONTH)
    if df["season"].isna().any() or df["price"].isna().any():
        raise ValueError("Missing season or price after preprocessing")
    if not ((df["year"] >= 2015) & (df["year"] <= 2024)).all():
        raise ValueError("Date outside the assignment period")
    if len(df[["unit", "unit_sz"]].drop_duplicates()) != 1:
        raise ValueError("Mixed package units cannot be averaged directly")
    if df.duplicated(["exmn_ymd", "vrty_cd"]).any():
        raise ValueError("Duplicate date/variety records")
    if len(df.groupby(["year", "vrty_cd"])) != 40:
        raise ValueError("One or more year/variety windows are missing")
    return df


def configure_plot() -> None:
    plt.rcParams.update({
        "font.family": "Malgun Gothic",
        "axes.unicode_minus": False,
        "figure.dpi": 150,
        "savefig.dpi": 150,
    })


def plot_annual(df: pd.DataFrame, output: Path) -> pd.Series:
    means = df.groupby("year")["price"].mean().reindex(range(2015, 2025))
    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.plot(means.index, means.values, color="#1b6c84", marker="o", linewidth=2.3)
    for year, price in means.items():
        ax.annotate(f"{price:,.0f}", (year, price), xytext=(0, 8),
                    textcoords="offset points", ha="center", fontsize=8)
    ax.set(title="연도별 배추 평균 가격 변화 (2015–2024)", xlabel="연도", ylabel="평균 가격 (원 / 10kg 포장)")
    ax.set_xticks(list(range(2015, 2025)))
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)
    return means


def plot_seasonal(df: pd.DataFrame, output: Path) -> pd.Series:
    means = df.groupby("season")["price"].mean().reindex(SEASON_ORDER)
    fig, ax = plt.subplots(figsize=(8, 5.5))
    bars = ax.bar(means.index, means.values, color=["#79b89a", "#5fa6bb", "#d08d5b", "#8196b6"])
    ax.bar_label(bars, labels=[f"{value:,.0f}원" for value in means], padding=4)
    ax.set(title="계절별 배추 평균 가격 (2015–2024)", xlabel="조사일 기준 계절", ylabel="평균 가격 (원 / 10kg 포장)")
    ax.set_ylim(0, means.max() * 1.18)
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)
    return means


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output-dir", type=Path, default=OUTPUT)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    json_path = args.output_dir / "collected_records_from_csv.json"
    export_json_records(args.source, json_path)
    df = prepare(json_path)
    print("JSON_TO_DATAFRAME_SUCCESS source=collected CSV serialized as JSON records")
    print(f"shape={df.shape}; dates={df['date'].min().date()}..{df['date'].max().date()}")
    print("columns=" + ", ".join(df.columns))
    info = io.StringIO()
    df.info(buf=info)
    print(info.getvalue())
    print("first 5 rows:")
    print(df[["exmn_ymd", "vrty_cd", "exmn_dd_prc", "year", "season"]].head().to_string(index=False))
    print("missing prices=" + str(df["price"].isna().sum()))
    print("year/season counts:")
    print(df.groupby(["year", "season"]).size().unstack(fill_value=0).reindex(columns=SEASON_ORDER).to_string())
    configure_plot()
    annual = plot_annual(df, args.output_dir / "annual_mean_price.png")
    seasonal = plot_seasonal(df, args.output_dir / "seasonal_mean_price.png")
    print("annual means (KRW per 10kg package):")
    print(annual.round(1).to_string())
    print("seasonal means (KRW per 10kg package):")
    print(seasonal.round(1).to_string())
    print(f"ANALYSIS_COMPLETE rows={len(df)} plots=2")


if __name__ == "__main__":
    main()
