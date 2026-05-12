# Kenya Environmental Data Pipeline

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c?style=flat&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-2E7D32?style=flat)
![License](https://img.shields.io/badge/License-MIT-gray?style=flat)

End-to-end data pipeline built during my internship at **EcoServants** (Nairobi, Kenya). The pipeline collects publicly available environmental and climate indicators for Kenya from the World Bank Open Data API, cleans and validates the data, and produces analysis-ready reports and visualisations.

---

## What It Does

```
World Bank Open Data API
         |
         v
   [1] scraper.py        <- Collects 7 environmental indicators for Kenya
         |
         v
   [2] analysis.py       <- Cleans, validates, and computes summary stats
         |
         v
   [3] /outputs/
       |-- reports/      <- kenya_env_clean.csv, indicator_summary.csv
       └-- charts/       <- Trend plots per indicator + correlation heatmap
```

---

## Indicators Tracked

| Code | Description |
|---|---|
| `AG.LND.FRST.ZS` | Forest area (% of land area) |
| `EG.ELC.ACCS.ZS` | Access to electricity (% of population) |
| `EN.ATM.CO2E.PC` | CO2 emissions (metric tons per capita) |
| `EG.FEC.RNEW.ZS` | Renewable energy consumption (% of total final energy) |
| `AG.LND.AGRI.ZS` | Agricultural land (% of land area) |
| `SP.URB.TOTL.IN.ZS` | Urban population (% of total population) |
| `SH.H2O.BASW.ZS` | Access to basic drinking water (% of population) |

> **Note:** `EN.ATM.CO2E.PC` (CO2 emissions) may return no data for recent years due to World Bank reporting gaps for Kenya. All other indicators collect 20+ years of data (2000–2024).

---

## Sample Outputs

The pipeline generates:
- **6 trend charts** — one per indicator with time-series plot and shaded fill
- **1 correlation heatmap** — showing relationships across all indicators
- **2 CSV reports** — cleaned dataset and per-indicator summary statistics

---

## Setup & Usage

```bash
# 1. Clone the repo
git clone https://github.com/muhinja2002-svg/kenya-environmental-pipeline.git
cd kenya-environmental-pipeline

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the full pipeline
python main.py
```

Outputs are saved to `outputs/reports/` and `outputs/charts/`.

> **Windows users:** If you see Unicode errors in the console, run:
> ```powershell
> $env:PYTHONIOENCODING = "utf-8"
> python main.py
> ```

---

## Project Structure

```
kenya-environmental-pipeline/
|-- src/
|   |-- __init__.py
|   |-- scraper.py       # Data collection (World Bank REST API)
|   └-- analysis.py      # Cleaning, summary stats, visualisation
|-- data/
|   └-- raw/             # Raw CSVs (auto-generated on first run)
|-- outputs/
|   |-- reports/         # Cleaned CSV + indicator summary stats
|   └-- charts/          # PNG trend plots + correlation heatmap
|-- logs/                # Scraper logs (auto-generated on first run)
|-- main.py              # Pipeline entry point
|-- requirements.txt
└-- README.md
```

---

## Data Pipeline Details

### Step 1 — Collection (`scraper.py`)
- Calls the World Bank REST API for 7 Kenya environmental indicators
- Handles timeouts and missing data gracefully with error logging
- Saves raw data to `data/raw/worldbank_kenya_env.csv`
- Respects rate limits with a 1.5s delay between requests

### Step 2 — Cleaning (`analysis.py`)
- Drops nulls in critical columns (`value`, `year`, `indicator_code`)
- Clips extreme outliers using the IQR method (3x IQR bounds) per indicator
- Sorts by indicator and year; rounds values to 4 decimal places
- Produces a 118–142 row clean dataset across 6–7 active indicators

### Step 3 — Visualisation (`analysis.py`)
- **Trend plots** — line chart with fill for each indicator over time
- **Correlation heatmap** — RdYlGn diverging colourmap across all indicators
- All charts saved as 150 DPI PNGs

---

## Skills Demonstrated

- **REST API integration** — World Bank Open Data API with pagination and error handling
- **Web scraping** — `requests` and `BeautifulSoup4` for HTML table extraction
- **Data cleaning** — Pandas (null handling, IQR outlier clipping, type casting)
- **Statistical analysis** — summary statistics and indicator correlation
- **Data visualisation** — Matplotlib (time-series trends, heatmaps)
- **Pipeline architecture** — modular, logged, reproducible design
- **Version control** — Git with conventional commit messages

---

## Requirements

```
requests
beautifulsoup4
pandas
numpy
matplotlib
lxml
```

Install all with: `pip install -r requirements.txt`

---

## Context

Built as part of my Data Analysis and Research Internship at **EcoServants**, an environmental nonprofit operating across Kenya. The pipeline supports the organisation's research into Kenya's environmental health trends and progress toward sustainability targets.

---

*Rawlings Muhinja · [muhinja2002@gmail.com](mailto:muhinja2002@gmail.com) · [datascienceportfol.io/muhinja2002](http://datascienceportfol.io/muhinja2002)*
