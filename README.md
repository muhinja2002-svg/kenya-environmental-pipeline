# Kenya Environmental Data Pipeline

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-2E7D32?style=flat)
![License](https://img.shields.io/badge/License-MIT-gray?style=flat)

End-to-end data pipeline built during my internship at **EcoServants** (Nairobi, Kenya). The pipeline collects publicly available environmental and climate indicators for Kenya, cleans and validates the data, and produces analysis-ready reports and visualisations.

---

## What It Does

```
World Bank Open Data API
         │
         ▼
   [1] scraper.py        ← Collects 7 environmental indicators for Kenya
         │
         ▼
   [2] analysis.py       ← Cleans, validates, and computes summary stats
         │
         ▼
   [3] /outputs/
       ├── reports/      ← kenya_env_clean.csv, indicator_summary.csv
       └── charts/       ← Trend plots per indicator + correlation heatmap
```

---

## Indicators Tracked

| Code | Description |
|---|---|
| `EN.ATM.CO2E.PC` | CO₂ emissions per capita (metric tons) |
| `EN.ATM.METH.KT.CE` | Methane emissions (kt of CO₂ equivalent) |
| `AG.LND.FRST.ZS` | Forest area as % of land area |
| `ER.H2O.FWTL.ZS` | Annual freshwater withdrawals |
| `SP.URB.TOTL.IN.ZS` | Urban population as % of total |
| `EN.CLC.MDAT.ZS` | Dryland ecosystem area |
| `SH.H2O.BASW.ZS` | Access to basic drinking water (% of population) |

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

---

## Project Structure

```
kenya-environmental-pipeline/
├── src/
│   ├── scraper.py       # Data collection (World Bank API + HTML scraping)
│   └── analysis.py      # Cleaning, summary stats, visualisation
├── data/
│   └── raw/             # Raw CSVs (auto-generated, gitignored)
├── outputs/
│   ├── reports/         # Cleaned CSV + summary stats
│   └── charts/          # PNG trend plots + heatmap
├── notebooks/           # EDA notebooks
├── main.py              # Entry point
├── requirements.txt
└── README.md
```

---

## Skills Demonstrated

- **Web scraping** with `requests` and `BeautifulSoup4`
- **REST API integration** (World Bank Open Data API)
- **Data cleaning** with Pandas (null handling, outlier clipping, type casting)
- **Exploratory analysis** (summary stats, correlation)
- **Data visualisation** with Matplotlib (time-series trends, correlation heatmaps)
- **Pipeline architecture** (modular, logged, reproducible)

---

## Context

Built as part of my Data Analysis and Research Internship at **EcoServants**, an environmental nonprofit operating across Kenya. The pipeline is designed to support the organisation's research into Kenya's environmental health and sustainability targets.

---

*Rawlings Muhinja · [muhinja2002@gmail.com](mailto:muhinja2002@gmail.com) · [datascienceportfol.io/muhinja2002](http://datascienceportfol.io/muhinja2002)*
