"""Offline regression tests for the portfolio calculations."""
import unittest

from portfolio import portfolio_performance


class PortfolioTests(unittest.TestCase):
    def test_weighted_return(self):
        result = portfolio_performance(
            {"A": 75, "B": 25}, {"A": 100, "B": 100}, {"A": 120, "B": 80}
        )
        self.assertAlmostEqual(result["portfolio_return"], 0.10)
        self.assertAlmostEqual(result["final_value"], 110)
        self.assertAlmostEqual(sum(result["contributions"].values()), 0.10)
        self.assertAlmostEqual(sum(result["weights"].values()), 1.0)

    def test_missing_price(self):
        with self.assertRaises(ValueError):
            portfolio_performance({"A": 100}, {"A": 10}, {})

    def test_invalid_inputs(self):
        for allocations, start, end in [
            ({}, {}, {}),
            ({"A": 0}, {"A": 10}, {"A": 20}),
            ({"A": -1}, {"A": 10}, {"A": 20}),
            ({"A": 100}, {"A": 0}, {"A": 20}),
            ({"A": 100}, {"A": 10}, {"A": float("nan")}),
        ]:
            with self.subTest(allocations=allocations, start=start, end=end):
                with self.assertRaises(ValueError):
                    portfolio_performance(allocations, start, end)


if __name__ == "__main__":
    unittest.main()
