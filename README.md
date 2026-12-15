# 📈 Investment Portfolio Analytics

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)

A Python notebook exploring the historical performance of a Brazilian equity portfolio against the Ibovespa benchmark.

## 🎯 Objective

Connect financial market data with quantitative analysis to understand portfolio performance, asset allocation and each asset's contribution to total return.

## 🏗️ Data flow

```mermaid
flowchart LR
    A[Portfolio text file] --> C[Python and pandas]
    B[Yahoo Finance prices] --> C
    C --> D[Asset returns]
    D --> E[Portfolio and benchmark comparison]
    D --> F[Weighted contributions]
```

## ⚙️ Implemented capabilities

- Read initial asset allocations from a text file.
- Retrieve historical closing prices using yfinance.
- Compute asset and portfolio period returns.
- Compare the portfolio with the Ibovespa index.
- Calculate weighted asset contributions.

The original notebook uses a fixed historical interval (2024-01-01 to 2025-01-02 as download bounds). It assumes a buy-and-hold allocation; fees, taxes, cash flows, missing-price handling and corporate-action conventions require further review.

## 📂 Files

- `codigo.ipynb` — original exploratory analysis.
- `carteira.txt` — input portfolio; use example or synthetic allocations.

## 🚀 Run locally

```bash
python -m pip install pandas yfinance jupyter
python -m jupyter notebook codigo.ipynb
```

Run the cells in order. Internet access is required for market data. Yahoo Finance availability and price conventions can change.

## 🛣️ Roadmap

- [ ] Extract reusable ingestion and calculation modules.
- [ ] Validate tickers, allocations and missing observations.
- [ ] Add reproducible tests, configurable periods and benchmark selection.
- [ ] Persist prices and derived metrics in a local analytical store.
- [ ] Build a dashboard for portfolio performance and risk.

Educational analysis only; not investment advice or a trading system.
