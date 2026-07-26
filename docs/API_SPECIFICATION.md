# REST API Specification

The **Business-Success-and-Failure-Rate-Calculator** backend exposes RESTful OpenAPI-compliant endpoints served via FastAPI.

## Endpoints Summary

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Service health status |
| `GET` | `/api/v1/benchmarks/industries` | List available NAICS & ISIC sectors |
| `GET` | `/api/v1/benchmarks/survival/{code}` | Retrieve baseline Weibull survival curve |
| `POST` | `/api/v1/simulate` | Execute 10,000 Monte Carlo simulation runs |
| `POST` | `/api/v1/predict` | Predict ML viability score & risk tier |
| `POST` | `/api/v1/sensitivity` | Compute ranked sensitivity mitigation levers |
| `POST` | `/api/v1/viability/calculate` | Execute full pipeline (Actuarial + Monte Carlo + ML + Sensitivity) |
| `POST` | `/api/v1/export/report` | Export report summary JSON payload |

---

## Example Request & Response

### `POST /api/v1/viability/calculate`

#### Request Body
```json
{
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
  "simulation_months": 36,
  "simulation_iterations": 10000
}
```

#### Response Body
```json
{
  "actuarial": {
    "weibull_parameters": {
      "shape_k": 1.45,
      "baseline_lambda": 9.2,
      "adjusted_lambda": 10.35,
      "runway_months": 15.6
    },
    "curve_points": [...]
  },
  "monte_carlo": {
    "insolvency_probability_12m": 12.4,
    "insolvency_probability_24m": 28.6,
    "overall_insolvency_probability_36m": 35.2,
    "median_runway_months": 28.4
  },
  "ml_prediction": {
    "viability_score": 78.5,
    "risk_tier": "LOW_RISK"
  },
  "sensitivity": {
    "ranked_mitigation_levers": [...]
  }
}
```
