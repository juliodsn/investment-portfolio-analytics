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
- `portfolio.py` — reusable, dependency-free validated return calculation.
- `test_portfolio.py` — offline regression tests.

## 🚀 Run locally

```bash
python -m pip install pandas yfinance jupyter
python -m jupyter notebook codigo.ipynb
```

Run the cells in order. Internet access is required for market data. Yahoo Finance availability and price conventions can change.

## 🧪 Offline calculation and tests

```python
from portfolio import portfolio_performance

result = portfolio_performance(
    {"A": 75, "B": 25}, {"A": 100, "B": 100}, {"A": 120, "B": 80}
)
print(result["portfolio_return"])  # approximately 0.10
```

Run `python -m unittest -v` without network access or market data. The original notebook is preserved; integration with the new module is a future step.

## 🛣️ Roadmap

- [x] Extract a reusable calculation module.
- [ ] Extract a reusable market-data ingestion module and integrate the notebook.
- [ ] Validate tickers, allocations and missing observations.
- [x] Add offline unit-test cases for portfolio calculations.
- [ ] Add configurable periods and benchmark selection.
- [ ] Persist prices and derived metrics in a local analytical store.
- [ ] Build a dashboard for portfolio performance and risk.

Educational analysis only; not investment advice or a trading system.
