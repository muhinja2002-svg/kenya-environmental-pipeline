"""
EcoServants Kenya Environmental Data Pipeline
Main entry point — runs scrape → clean → analyse in sequence.

Usage:
    python main.py
"""

import logging
from src.scraper import scrape_world_bank_indicators, save_raw
from src.analysis import clean, summarise, plot_trend, plot_multi_indicator_heatmap

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

KENYA_ENV_INDICATORS = [
    "AG.LND.FRST.ZS",    # Forest area (% of land area)
    "EG.ELC.ACCS.ZS",    # Access to electricity (% of population)
    "EN.ATM.CO2E.PC",    # CO2 emissions (metric tons per capita)
    "EG.FEC.RNEW.ZS",    # Renewable energy consumption (%)
    "AG.LND.AGRI.ZS",    # Agricultural land (% of land area)
    "SP.URB.TOTL.IN.ZS", # Urban population (% of total population)
    "SH.H2O.BASW.ZS"     # Access to basic drinking water (%)
]


def main():
    logger.info("=== EcoServants Kenya Environmental Data Pipeline ===")

    logger.info("STEP 1/3 — Collecting data from World Bank API...")
    df_raw = scrape_world_bank_indicators(KENYA_ENV_INDICATORS, country="KE")
    if df_raw.empty:
        logger.error("No data collected. Exiting.")
        return
    save_raw(df_raw, "worldbank_kenya_env")

    logger.info("STEP 2/3 — Cleaning and validating data...")
    df_clean = clean(df_raw)
    summary = summarise(df_clean)
    logger.info(f"\n{summary[['indicator_name','count','mean','latest']].to_string(index=False)}\n")

    logger.info("STEP 3/3 — Generating charts and reports...")
    for code in df_clean["indicator_code"].unique():
        plot_trend(df_clean, code)
    plot_multi_indicator_heatmap(df_clean)
    df_clean.to_csv("outputs/reports/kenya_env_clean.csv", index=False)
    summary.to_csv("outputs/reports/indicator_summary.csv", index=False)

    logger.info("=== Pipeline complete. Check /outputs for results. ===")


if __name__ == "__main__":
    main()
