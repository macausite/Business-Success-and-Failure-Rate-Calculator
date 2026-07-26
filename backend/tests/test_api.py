import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "online"


def test_get_industries():
    response = client.get("/api/v1/benchmarks/industries?system=NAICS")
    assert response.status_code == 200
    industries = response.json()
    assert isinstance(industries, list)
    assert len(industries) > 0


def test_full_viability_calculation():
    payload = {
        "region": "US",
        "industry_system": "NAICS",
        "industry_code": "5415",
        "initial_capital": 150000.0,
        "monthly_burn_fixed": 18000.0,
        "cac": 150.0,
        "arpu": 85.0,
        "churn_rate": 0.04,
        "expected_growth_mom": 0.05,
        "customer_count": 120,
        "gross_margin": 70.0,
        "founder_experience_years": 5.0,
        "team_size": 4,
        "market_size_millions": 250.0,
        "competition_intensity": 3,
        "simulation_months": 24,
        "simulation_iterations": 1000
    }
    response = client.post("/api/v1/viability/calculate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "actuarial" in data
    assert "monte_carlo" in data
    assert "ml_prediction" in data
    assert "sensitivity" in data
    assert "insolvency_probability_12m" in data["monte_carlo"]
