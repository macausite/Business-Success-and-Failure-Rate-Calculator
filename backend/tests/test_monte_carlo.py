import pytest
from app.core.monte_carlo import MonteCarloEngine


def test_monte_carlo_simulation():
    engine = MonteCarloEngine(seed=42)
    res = engine.simulate(
        initial_capital=100000.0,
        monthly_burn_fixed=15000.0,
        cac=150.0,
        arpu=85.0,
        churn_rate=0.04,
        expected_growth_mom=0.05,
        customer_count=100,
        months=24,
        iterations=1000
    )
    assert "insolvency_probability_12m" in res
    assert "insolvency_probability_24m" in res
    assert "median_runway_months" in res
    assert "cash_zero_distribution" in res
    assert 0.0 <= res["insolvency_probability_12m"] <= 100.0
    assert 0.0 <= res["insolvency_probability_24m"] <= 100.0
    assert len(res["monthly_timepoints"]) == 25
