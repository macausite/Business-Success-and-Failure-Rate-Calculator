import pytest
from app.core.ml_scorer import MLViabilityScorer


def test_ml_viability_scorer():
    scorer = MLViabilityScorer()
    res = scorer.predict(
        initial_capital=200000.0,
        monthly_revenue=15000.0,
        monthly_burn=18000.0,
        gross_margin=70.0,
        founder_experience_years=5.0,
        team_size=4,
        market_size_millions=300.0,
        competition_intensity=2,
        fixed_cost_ratio=0.50,
        macro_survival_5yr_pct=46.5
    )
    assert "viability_score" in res
    assert 0.0 <= res["viability_score"] <= 100.0
    assert res["risk_tier"] in ["LOW_RISK", "MODERATE_RISK", "HIGH_RISK", "CRITICAL_RISK"]
    assert len(res["positive_drivers"]) > 0
