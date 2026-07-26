# Open Viability — AI Startup Risk Engine

> **Privacy-first, open-source actuarial risk calculator powered by DeepSeek AI.**  
> Parse a business idea in plain text → get survival curves, Monte Carlo stress tests, ML viability scores, and strategic pivot recommendations.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue)](https://python.org)
[![Next.js 14](https://img.shields.io/badge/Next.js-14-black)](https://nextjs.org)
[![DeepSeek AI](https://img.shields.io/badge/DeepSeek-AI%20Powered-6C63FF)](https://platform.deepseek.com)

---

## What it does

Open Viability turns a plain-English (or Traditional Chinese) business idea into a full actuarial risk report in under 30 seconds:

| Input | Output |
|---|---|
| `"a second hand exchange platform in macau"` | CAME 4791 industry code, $100k seed estimate, 10-year survival curve, 10,000-run Monte Carlo, 4-model ML score, strategic pivots |

---

## Key Features

### 🧠 Pre-Startup AI Ideation (DeepSeek)
- Parses plain-text startup descriptions into structured financial profiles
- Detects region (Macau / Hong Kong / GBA / US / EU) and selects the correct industry classification system (CAME / HSIC / GB_T4754 / NAICS / ISIC) automatically
- DeepSeek **semantic industry verifier** — validates and corrects industry codes even when an existing code is wrong for the business type
- Outputs: 12-month itemised budget, CAC / ARPU / burn, team size, market size, competitive moat matrix, GTM channel mix, top 3 historical failure patterns

### 📊 Actuarial Survival Engine
- 2-parameter Weibull survival distribution: $S(t) = e^{-(t/\lambda)^k}$
- 1–10 year survival probability curves calibrated to BLS, OECD, and GBA regional data
- Greater Bay Area (GBA 粵港澳大灣區) 1.08× regional multiplier for Macau, Hong Kong, Shenzhen, Guangzhou, Dongguan, and Zhuhai

### 🎲 Monte Carlo Financial Stress Tester
- 10,000 stochastic iterations with randomised burn, growth, and CAC variance
- P10 / P50 / P90 cash envelope outputs
- 36-month insolvency probability scoring

### 🤖 4-Algorithm ML Viability Suite
| Model | Benchmark Accuracy |
|---|---|
| XGBoost Classifier | 88% |
| Random Forest | 85% |
| Gradient Boosting | 83% |
| Logistic Regression | 76% |

### 🔄 DeepSeek-R1 Strategic Pivot Engine
- Auto-triggered when 36-month insolvency risk > 60% or ML score < 45
- Generates 3 strategic business model pivots
- Produces a 10-question customer validation interview plan

### 🌏 Industry Benchmark Coverage

| System | Region | Example Sectors |
|---|---|---|
| CAME | Macau | E-Commerce, Education, Gaming, FinTech, Tourism |
| HSIC | Hong Kong | Retail, Finance, Logistics, Healthcare |
| GB/T 4754 | Greater China / GBA | Manufacturing, Tech, Consumer |
| NAICS | United States | SaaS, Hardware, Food & Beverage |
| ISIC | Europe / Global | All major sectors |

---

## Quick Start

### Prerequisites
- Python 3.9+
- Node.js 18+
- A [DeepSeek API key](https://platform.deepseek.com)

### 1. Clone the repository
```bash
git clone https://github.com/macausite/Business-Success-and-Failure-Rate-Calculator.git
cd Business-Success-and-Failure-Rate-Calculator
```

### 2. Set up your API key
```bash
cp .env.example .env
# Edit .env and set your DEEPSEEK_API_KEY
```

### 3. Start both services (one command)
```bash
./start.sh
```

| Service | URL |
|---|---|
| Frontend (Next.js) | http://localhost:3005 |
| Backend API (FastAPI) | http://localhost:8080 |
| Swagger API Docs | http://localhost:8080/docs |

### 4. Stop all services
```bash
./stop.sh
```
Gracefully sends `SIGTERM` to both services, then `SIGKILL` if they don't exit within 1 second.

### Docker alternative
```bash
export DEEPSEEK_API_KEY="your-api-key"
docker compose up --build
```

---

## How to Use

### Tab 1 — Pre-Startup AI Ideation

1. Type your business idea in plain English or Traditional Chinese
2. Click **Analyse with DeepSeek**
3. Review the generated industry classification, budget, moat matrix, and failure patterns
4. Click **Use These Results** to pass everything to the Actuarial Risk Workbench

> If the industry code looks wrong, use the ✨ AI remap button in the industry search bar to trigger DeepSeek semantic re-mapping.

### Tab 2 — Actuarial Risk Workbench

1. Adjust financial inputs (capital, burn, CAC, ARPU, churn, growth)
2. Select your region and industry
3. Click **Calculate** to run all four engines simultaneously
4. Review survival curve, Monte Carlo envelope, ML scores, and sensitivity levers

---

## API Reference

### POST `/api/v1/ideation/parse`
Parse a plain-text business idea into a full financial profile.

```bash
curl -X POST http://localhost:8080/api/v1/ideation/parse \
  -H "Content-Type: application/json" \
  -d '{"idea_prompt": "a second hand exchange platform in macau", "lang": "en"}'
```

### POST `/api/v1/ideation/map-industry`
DeepSeek AI industry code mapper — maps any business description to the closest official benchmark code.

```bash
curl -X POST "http://localhost:8080/api/v1/ideation/map-industry?idea_prompt=a+second+hand+exchange+platform+in+macau&system=CAME"
```

### POST `/api/v1/viability/calculate`
Full actuarial + Monte Carlo + ML pipeline in one call.

### POST `/api/v1/pivot/generate`
Generate DeepSeek-R1 strategic pivots and customer validation plan.

### GET `/api/v1/benchmarks/industries?system=CAME`
List all benchmark codes for a given classification system.

Full API specification: [`docs/API_SPECIFICATION.md`](docs/API_SPECIFICATION.md)

---

## Python SDK Usage

```python
from backend.app.core.deepseek_parser import DeepSeekParser
from backend.app.core.actuarial import ActuarialEngine
from backend.app.core.ml_scorer import MLViabilityScorer

# 1. Parse a business idea
parser = DeepSeekParser()
profile = parser.parse_idea("a second hand exchange platform in macau", lang="en")
print(profile["industry_code"])      # 4791
print(profile["industry_name"])      # Macau CAME 4791: E-Commerce, Second-Hand Exchange & Retail Marketplace
print(profile["itemized_budget_12m"]) # {'payroll': ..., 'marketing': ..., 'overhead': ...}

# 2. Run the actuarial survival engine
engine = ActuarialEngine(system="CAME", region="GBA")
curve = engine.generate_survival_curve(
    code="4791",
    initial_capital=100000,
    monthly_burn=18000,
    monthly_revenue=8000,
    gross_margin=48.0,
    founder_experience_years=4.0
)
print(curve["survival_1yr_pct"])  # e.g. 78.0

# 3. ML viability score
scorer = MLViabilityScorer()
result = scorer.predict(
    initial_capital=100000,
    monthly_revenue=8000,
    monthly_burn=18000,
    gross_margin=48.0,
    founder_experience_years=4.0,
    team_size=3,
    market_size_millions=200.0,
    competition_intensity=3,
    business_model="MARKETPLACE"
)
print(result["viability_score"])        # 0–100
print(result["viability_verdict"])      # MODERATE / HIGH / CRITICAL
```

---

## Project Structure

```
Business-Success-and-Failure-Rate-Calculator/
├── backend/
│   ├── app/
│   │   ├── main.py                     # FastAPI application entrypoint
│   │   ├── api/
│   │   │   ├── endpoints.py            # REST API routes
│   │   │   └── schemas.py              # Pydantic request/response models
│   │   ├── core/
│   │   │   ├── deepseek_parser.py      # AI ideation parser + semantic industry verifier
│   │   │   ├── deepseek_pivot.py       # DeepSeek-R1 strategic pivot engine
│   │   │   ├── actuarial.py            # Weibull survival curve engine
│   │   │   ├── monte_carlo.py          # 10,000-run stochastic stress tester
│   │   │   ├── ml_scorer.py            # 4-model ML viability suite
│   │   │   ├── sensitivity.py          # Sensitivity lever ranking engine
│   │   │   └── gba_localization.py     # GBA regional multiplier & city benchmarks
│   │   └── data/
│   │       ├── came_benchmarks.json    # Macau CAME industry benchmarks
│   │       ├── hsic_benchmarks.json    # Hong Kong HSIC industry benchmarks
│   │       ├── gb_benchmarks.json      # China GB/T 4754 benchmarks
│   │       ├── naics_benchmarks.json   # US NAICS benchmarks
│   │       └── isic_benchmarks.json    # International ISIC benchmarks
│   ├── tests/                          # Pytest unit + Selenium E2E test suite
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── app/                        # Next.js pages & layout
│   │   └── components/                 # PreStartupIdeation, CalculatorForm, Charts
│   ├── package.json
│   └── Dockerfile
├── docs/
│   ├── API_SPECIFICATION.md
│   └── KNOWLEDGE.md                    # Google Knowledge Format documentation
├── .env.example                        # Environment variable template (no secrets)
├── .gitignore
├── docker-compose.yml
├── start.sh                            # One-command startup script
├── stop.sh                             # Graceful shutdown script
└── README.md
```

---

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `DEEPSEEK_API_KEY` | ✅ Yes | Your DeepSeek platform API key |
| `PORT` | No | Backend port (default: `8080`) |
| `NEXT_PUBLIC_API_URL` | No | Frontend API base URL (default: `http://localhost:8080/api/v1`) |
| `DEEPSEEK_MODEL` | No | Model override (default: `deepseek-v4-flash`) |

> ⚠️ **Never commit `.env`** — it is protected by `.gitignore`. Use `.env.example` as the template.

---

## Testing

```bash
# Backend unit tests
cd backend
PYTHONPATH=. pytest tests/ -v

# Live DeepSeek integration test
PYTHONPATH=. pytest tests/test_deepseek_live.py -v

# Full E2E QA suite
python3 tests/full_function_qa_test.py
```

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines. All contributions are welcome — bug fixes, new benchmark data, UI improvements, and new regional classification systems.

---

## Security

API keys are loaded from `.env` and never logged or transmitted beyond the DeepSeek API endpoint. See [SECURITY.md](SECURITY.md) to report vulnerabilities.

---

## License

Distributed under the [MIT License](LICENSE). © 2026 Open Viability Contributors.
