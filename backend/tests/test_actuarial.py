import pytest
from app.core.actuarial import ActuarialEngine, load_benchmarks


def test_load_benchmarks():
    naics_data = load_benchmarks("NAICS")
    assert "5415" in naics_data
    assert "name" in naics_data["5415"]

    isic_data = load_benchmarks("ISIC")
    assert "J620" in isic_data


def test_actuarial_curve_generation():
    engine = ActuarialEngine(system="NAICS")
    result = engine.generate_survival_curve(
        code="5415",
        initial_capital=150000,
        monthly_burn=25000,
        monthly_revenue=10000,
        gross_margin=70.0,
        founder_experience_years=5.0,
        years=10
    )
    assert result["industry_code"] == "5415"
    assert len(result["curve_points"]) == 20
    assert len(result["yearly_comparison"]) == 10
    assert result["curve_points"][0]["macro_baseline"] > 0
    assert result["curve_points"][-1]["macro_baseline"] < result["curve_points"][0]["macro_baseline"]
