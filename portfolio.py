"""Pure, dependency-free buy-and-hold portfolio return calculations."""
from math import isfinite
from typing import Mapping


def portfolio_performance(
    allocations: Mapping[str, float],
    initial_prices: Mapping[str, float],
    final_prices: Mapping[str, float],
) -> dict:
    """Return weighted simple returns; prices must use a consistent convention."""
    if not allocations:
        raise ValueError("Portfolio cannot be empty")
    amounts = {ticker: float(amount) for ticker, amount in allocations.items()}
    if any(not isfinite(amount) or amount < 0 for amount in amounts.values()):
        raise ValueError("Allocations must be finite and non-negative")
    total = sum(amounts.values())
    if not isfinite(total) or total <= 0:
        raise ValueError("Total initial allocation must be positive and finite")
    weights, returns, contributions = {}, {}, {}
    for ticker, amount in amounts.items():
        if ticker not in initial_prices or ticker not in final_prices:
            raise ValueError(f"Missing price for {ticker}")
        start, end = float(initial_prices[ticker]), float(final_prices[ticker])
        if not (isfinite(start) and isfinite(end) and start > 0 and end >= 0):
            raise ValueError(f"Invalid prices for {ticker}")
        weights[ticker] = amount / total
        returns[ticker] = end / start - 1
        contributions[ticker] = weights[ticker] * returns[ticker]
        if not isfinite(returns[ticker]):
            raise ValueError(f"Non-finite return for {ticker}")
    period_return = sum(contributions.values())
    final_value = total * (1 + period_return)
    if not isfinite(final_value):
        raise ValueError("Non-finite final value")
    return {
        "initial_value": total,
        "final_value": final_value,
        "portfolio_return": period_return,
        "weights": weights,
        "asset_returns": returns,
        "contributions": contributions,
    }
