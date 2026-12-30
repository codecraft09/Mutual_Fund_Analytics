# Bluestock Mutual Fund Analytics Capstone

An end-to-end analysis of Indian mutual fund data: ETL into SQLite, exploratory analysis, performance and risk metrics, a fund recommender and a Power BI dashboard.

## Project structure

```
bluestock_mf_capstone/
├── data/
│   ├── raw/          original downloaded files
│   ├── processed/    cleaned, merged CSVs
│   └── db/           bluestock_mf.db (SQLite)
├── notebooks/
│   ├── 01_data_ingestion.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda_analysis.ipynb
│   ├── 04_performance_analytics.ipynb
│   └── 05_advanced_analytics.ipynb
├── scripts/
│   ├── etl_pipeline.py
│   ├── live_nav_fetch.py
│   ├── compute_metrics.py
│   └── recommender.py
├── sql/
│   ├── schema.sql
│   └── queries.sql
├── dashboard/
│   └── bluestock_mf.pbix
├── reports/
│   ├── Final_Report.pdf
│   └── Presentation.pptx
└── README.md
```

## Setup

Requires Python 3.

```bash
pip install pandas numpy scipy matplotlib seaborn plotly sqlalchemy requests jupyter
```

Place the source CSV files in `data/raw/`.

## How to run

From the project root:

```bash
python scripts/etl_pipeline.py       # clean data and load SQLite
python scripts/compute_metrics.py    # performance and risk metrics
python scripts/recommender.py Low    # Low, Moderate or High
python scripts/live_nav_fetch.py     # optional: latest NAV from mfapi.in
```

Then run the notebooks in number order from inside the `notebooks/` folder. Run the two scripts above first, because the notebooks use their outputs.

## Method

- **NAV gaps:** NAV is forward-filled across weekends and holidays. Return metrics use trading days only.
- **CAGR:** annualised using 252 trading days. A period without enough history is left blank.
- **Risk-free rate:** 6.5% per year, used for Sharpe and Sortino ratios.
- **Benchmark:** Nifty 100, used for alpha and beta.
- **VaR and CVaR:** historical, at 95% confidence, on daily returns.
- **Fund score:** 3-year CAGR (40), Sortino ratio (30), alpha (20) and maximum drawdown (10).
- **Recommender:** top 3 funds by Sharpe ratio within the chosen risk grade.

## Dashboard

Open `dashboard/bluestock_mf.pbix` in Power BI Desktop.

| Page | Contents |
|---|---|
| Industry Overview | KPI cards, AUM trend, AUM by fund house |
| Fund Performance | Return vs risk, fund scorecard, NAV and benchmark trends |
| Investor Analytics | State, age group and transaction type analysis |
| SIP & Market Trends | SIP inflows, Nifty 50, category inflows |

Right-click a fund in the scorecard and choose **Drill through → NAV Detail**.

## Units

AUM columns ending in `_crore` are in ₹ crore. Columns ending in `_lakh_crore` are in ₹ lakh crore.

## Notes

Database files (`*.db`) are excluded from Git. The schema is shared in `sql/schema.sql`.
