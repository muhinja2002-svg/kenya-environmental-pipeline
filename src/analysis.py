"""
Data Cleaning & Analysis Module
EcoServants Kenya Environmental Data Pipeline
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os
import glob
import logging

logger = logging.getLogger(__name__)
os.makedirs("outputs/charts", exist_ok=True)
os.makedirs("outputs/reports", exist_ok=True)

PALETTE = {
    "primary": "#2E7D32",
    "secondary": "#66BB6A",
    "accent": "#1B5E20",
    "warn": "#E65100",
    "neutral": "#455A64"
}


def load_latest_raw(pattern: str = "data/raw/worldbank_kenya_env.csv") -> pd.DataFrame:
    """Load the most recent raw CSV file matching the pattern."""
    files = sorted(glob.glob(pattern))
    if not files:
        raise FileNotFoundError(f"No raw data found matching: {pattern}")
    latest = files[-1]
    logger.info(f"Loading: {latest}")
    return pd.read_csv(latest)


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and standardise the raw environmental dataset.
    Steps:
      - Drop nulls in critical columns
      - Sort by indicator and year
      - Clip extreme outliers (IQR method per indicator)
      - Round values to 4 dp
    """
    df = df.dropna(subset=["value", "year", "indicator_code"]).copy()
    df["year"] = df["year"].astype(int)
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    df = df.dropna(subset=["value"])

    cleaned_parts = []
    for code, grp in df.groupby("indicator_code"):
        q1, q3 = grp["value"].quantile([0.25, 0.75])
        iqr = q3 - q1
        lower, upper = q1 - 3 * iqr, q3 + 3 * iqr
        grp = grp[grp["value"].between(lower, upper)]
        cleaned_parts.append(grp)

    df_clean = pd.concat(cleaned_parts, ignore_index=True)
    df_clean = df_clean.sort_values(["indicator_code", "year"]).round({"value": 4})
    logger.info(f"Cleaned dataset: {len(df_clean)} rows")
    return df_clean


def summarise(df: pd.DataFrame) -> pd.DataFrame:
    """Compute per-indicator summary statistics."""
    summary = (
        df.groupby(["indicator_code", "indicator_name"])["value"]
        .agg(
            count="count",
            mean="mean",
            std="std",
            min="min",
            max="max",
            latest=lambda x: x.iloc[-1]
        )
        .round(3)
        .reset_index()
    )
    return summary


def plot_trend(df: pd.DataFrame, indicator_code: str, save: bool = True) -> None:
    """Plot a time-series trend for a single indicator."""
    subset = df[df["indicator_code"] == indicator_code].sort_values("year")
    if subset.empty:
        logger.warning(f"No data for indicator {indicator_code}")
        return

    indicator_name = subset["indicator_name"].iloc[0]
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(subset["year"], subset["value"],
            color=PALETTE["primary"], linewidth=2.2, marker="o", markersize=4)
    ax.fill_between(subset["year"], subset["value"],
                    alpha=0.12, color=PALETTE["secondary"])

    ax.set_title(f"Kenya — {indicator_name}", fontsize=13, fontweight="bold", pad=14)
    ax.set_xlabel("Year", fontsize=11)
    ax.set_ylabel("Value", fontsize=11)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.2f}"))
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()

    if save:
        fname = f"outputs/charts/{indicator_code.replace('.', '_')}_trend.png"
        plt.savefig(fname, dpi=150, bbox_inches="tight")
        logger.info(f"Chart saved → {fname}")
    plt.close()


def plot_multi_indicator_heatmap(df: pd.DataFrame, save: bool = True) -> None:
    """Correlation heatmap across all indicators (pivoted by year)."""
    pivot = df.pivot_table(index="year", columns="indicator_code", values="value")
    pivot = pivot.dropna(how="all").interpolate()
    corr = pivot.corr()

    fig, ax = plt.subplots(figsize=(9, 7))
    im = ax.imshow(corr, cmap="RdYlGn", vmin=-1, vmax=1)
    plt.colorbar(im, ax=ax, shrink=0.8)

    ticks = range(len(corr.columns))
    ax.set_xticks(ticks)
    ax.set_yticks(ticks)
    ax.set_xticklabels(corr.columns, rotation=45, ha="right", fontsize=8)
    ax.set_yticklabels(corr.columns, fontsize=8)
    ax.set_title("Indicator Correlation — Kenya Environmental Data",
                 fontsize=12, fontweight="bold", pad=14)
    plt.tight_layout()

    if save:
        # Use a specific name for the heatmap file
        fname = os.path.join("outputs", "charts", "indicator_correlation_heatmap.png")
        plt.savefig(fname, dpi=150, bbox_inches="tight")
        logger.info(f"Heatmap saved → {fname}")
    plt.close()


def run_full_analysis() -> None:
    """Run the complete analysis pipeline and save all outputs."""
    logger.info("=== Starting EcoServants Analysis Pipeline ===")
    df_raw = load_latest_raw()
    df_clean = clean(df_raw)

    summary = summarise(df_clean)
    summary.to_csv("outputs/reports/indicator_summary.csv", index=False)
    logger.info("Summary report saved → outputs/reports/indicator_summary.csv")

    for code in df_clean["indicator_code"].unique():
        plot_trend(df_clean, code)

    plot_multi_indicator_heatmap(df_clean)

    df_clean.to_csv("outputs/reports/kenya_env_clean.csv", index=False)
    logger.info("=== Pipeline complete. All outputs saved to /outputs ===")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
    run_full_analysis()
