"""
Kenya Environmental Data Scraper
EcoServants Research Internship Project
Scrapes publicly available environmental and climate data for Kenya
from open government and NGO sources.
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import logging
import os
from datetime import datetime

# ✅ Create directories FIRST, before logging tries to open the file
os.makedirs("logs", exist_ok=True)
os.makedirs("data/raw", exist_ok=True)

# NOW it's safe to configure the FileHandler
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("logs/scraper.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

os.makedirs("logs", exist_ok=True)
os.makedirs("data/raw", exist_ok=True)


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (compatible; EcoServants Research Bot; "
        "contact: research@ecoservants.org)"
    )
}

DELAY = 1.5


def scrape_world_bank_indicators(indicator_codes: list, country: str = "KE") -> pd.DataFrame:
    """
    Fetch environmental and economic indicators from the World Bank Open Data API.
    No scraping required — public REST API.
    
    Args:
        indicator_codes: List of World Bank indicator codes (e.g. 'EN.ATM.CO2E.PC')
        country: ISO country code (default 'KE' for Kenya)
    
    Returns:
        pd.DataFrame with columns [indicator, year, value, country]
    """
    records = []
    base_url = "https://api.worldbank.org/v2/country/{country}/indicator/{indicator}"
    params = {
        "format": "json", 
        "per_page": 100, 
        "date": "2000:2024"  # Explicitly request historical data
    }

    for code in indicator_codes:
        url = base_url.format(country=country, indicator=code)
        logger.info(f"Fetching indicator: {code}")
        try:
            resp = requests.get(url, params=params, headers=HEADERS, timeout=15)
            resp.raise_for_status()
            data = resp.json()

            if len(data) < 2 or not data[1]:
                logger.warning(f"No data returned for indicator {code}")
                continue

            for entry in data[1]:
                if entry.get("value") is not None:
                    records.append({
                        "indicator_code": code,
                        "indicator_name": entry["indicator"]["value"],
                        "country": entry["country"]["value"],
                        "year": int(entry["date"]),
                        "value": float(entry["value"])
                    })
            time.sleep(DELAY)

        except requests.exceptions.RequestException as e:
            logger.error(f"Request failed for {code}: {e}")
            continue

    df = pd.DataFrame(records)
    logger.info(f"Collected {len(df)} data points across {len(indicator_codes)} indicators.")
    return df


def scrape_static_page(url: str, table_index: int = 0) -> pd.DataFrame:
    """
    Scrape an HTML table from a public environmental data page.
    
    Args:
        url: Target URL
        table_index: Index of table on page to extract
    
    Returns:
        pd.DataFrame of the scraped table
    """
    logger.info(f"Scraping: {url}")
    try:
        resp = requests.get(url, headers=HEADERS, timeout=20)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.content, "html.parser")
        tables = soup.find_all("table")

        if not tables:
            logger.warning("No tables found on page.")
            return pd.DataFrame()

        df = pd.read_html(str(tables[table_index]))[0]
        logger.info(f"Extracted table with shape {df.shape}")
        time.sleep(DELAY)
        return df

    except Exception as e:
        logger.error(f"Failed to scrape {url}: {e}")
        return pd.DataFrame()


def save_raw(df: pd.DataFrame, name: str) -> str:
    """Save a raw DataFrame to CSV without a timestamp for pipeline consistency."""
    # Remove or comment out the timestamp line
    # timestamp = datetime.now().strftime("%Y%m%d_%H%M%S") 
    
    # Use a fixed filename
    filename = f"data/raw/{name}.csv" 
    df.to_csv(filename, index=False)
    logger.info(f"Saved raw data → {filename}")
    return filename


if __name__ == "__main__":
    KENYA_ENV_INDICATORS = [
        "AG.LND.FRST.ZS",    # Forest area (% of land area)
        "EG.ELC.ACCS.ZS",    # Access to electricity (% of population)
        "EN.ATM.CO2E.PC",    # CO2 emissions (metric tons per capita)
        "EG.FEC.RNEW.ZS",    # Renewable energy consumption (%)
        "AG.LND.AGRI.ZS",    # Agricultural land (% of land area)
        "SP.URB.TOTL.IN.ZS", # Urban population (% of total population)
        "SH.H2O.BASW.ZS"     # Access to basic drinking water (%)
    ]

    logger.info("=== EcoServants Kenya Environmental Data Collection ===")
    df_wb = scrape_world_bank_indicators(KENYA_ENV_INDICATORS)

    if not df_wb.empty:
        save_raw(df_wb, "worldbank_kenya_env")
        logger.info(f"\nPreview:\n{df_wb.head(10).to_string(index=False)}")
    else:
        logger.error("No data collected. Check network and indicator codes.")
