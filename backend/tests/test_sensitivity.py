import pytest
from app.core.sensitivity import SensitivityEngine


def test_sensitivity_engine():
    engine = SensitivityEngine()
    res = engine.analyze_sensitivity(
        initial_capital=100000.0,
        monthly_burn_fixed=20000.0,
        cac=150.0,
        arpu=85.0,
        churn_rate=0.04,
        expected_growth_mom=0.05,
        customer_count=100
    )
    assert "baseline_survival_probability_36m_pct" in res
    assert "ranked_mitigation_levers" in res
    assert len(res["ranked_mitigation_levers"]) >= 4
    first_lever = res["ranked_mitigation_levers"][0]
    assert "survival_probability_gain_pct" in first_lever
