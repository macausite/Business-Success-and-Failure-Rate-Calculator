# open-viability v2.0 AI 🚀
> **Privacy-First Open-Source Pre-Startup DeepSeek Ideation Layer, Actuarial Survival Probability Calculator, and Financial Risk Engine.**

`open-viability v2.0 AI` is an open-source actuarial tool, DeepSeek AI prompt parser, and machine learning framework that enables entrepreneurs, venture analysts, and founders to parse business ideas, model failure risk, and generate DeepSeek-R1 strategic business model pivots.

---

## 🌟 Core Features & Modules

1. **Pre-Startup AI Ideation Layer (`deepseek_parser.py`)**:
   - Parses plain-text startup descriptions into structured NAICS codes, 12-month itemized launch budgets, estimated CAC/ARPU/burn, and top 3 historical failure patterns. Powered by DeepSeek API (`DEEPSEEK_API_KEY`).

2. **Greater Bay Area (GBA 粵港澳大灣區) & Regional Models (`gba_localization.py`)**:
   - Regional economic multipliers (1.08x GBA factor) for Hong Kong, Shenzhen, Guangzhou, Macao, Dongguan, and Zhuhai.
   - Specialized GBA tech sector benchmarks (Smart Hardware, Cross-Border E-Commerce, New Energy Vehicles, FinTech, BioTech, Web3).

3. **DeepSeek-R1 Strategic Turnaround Pivots (`deepseek_pivot.py`)**:
   - Auto-triggered when 36-month insolvency risk > 60%. Calls DeepSeek-R1 reasoning to generate 3 strategic business model pivots and a 10-question customer validation interview plan.

4. **Multi-Algorithm Machine Learning Suite (`ml_scorer.py`)**:
   - Cross-evaluates startup profiles across 4 classifiers: **XGBoost Classifier (88%)**, **Random Forest Classifier (85% paper accuracy benchmark)**, **Gradient Boosting Classifier (83%)**, and **Logistic Regression Classifier (76%)**.

5. **Macro Actuarial Survival Engine (`actuarial.py`)**:
   - Fits 2-parameter Weibull survival distributions $S(t) = e^{-(t/\lambda)^k}$ to model 1- to 10-year business survival decay against US BLS, OECD, and GBA data.

6. **Stochastic Financial Stress-Tester (`monte_carlo.py`)**:
   - Runs 10,000 Monte Carlo iterations introducing random variance ($\sigma$) to monthly growth and CAC payback. Outputs P10, P50, P90 cash envelopes.

7. **Bilingual Two-Tab Next.js UI & Docker Deployment**:
   - Tab 1: **Pre-Startup AI Ideation** | Tab 2: **Actuarial Risk Workbench**.
   - Dynamic English (EN) and Traditional Chinese (繁體中文) localization.

---

## 📋 Comprehensive Function List

| Module | Function ID | Description |
| :--- | :--- | :--- |
| **Pre-Startup AI Ideation** | `F0.1` | DeepSeek prompt parser (/ideation/parse) returning NAICS code, budget, and top 3 failure patterns |
| | `F0.2` | DeepSeek-R1 Pivot & Customer Validation plan generator (/pivot/generate) |
| **Regional & Sector Selector** | `F1.1` | Region selection (US, EU/OECD, Global Market, GBA 粵港澳大灣區) |
| | `F1.2` | GBA 6-city economic panel, regional multiplier (1.08x), and sector tags |
| | `F1.3` | NAICS & ISIC industrial classification standard toggle |
| | `F1.4` | Dynamic benchmark lookup & pre-population of margins, burn, and seed capital |
| **Financials & Unit Economics** | `F2.1` | Seed capital reserves ($) and fixed monthly burn ($) sliders |
| | `F2.2` | Unit economics controls: CAC ($), ARPU ($/mo), Churn Rate (%), MoM Growth (%) |
| | `F2.3` | Operational scale controls: Team size, Founder experience years, TAM ($M) |
| **Crunchbase & IP Network** | `F3.1` | Capital history: Total Funding Raised ($) and Funding Rounds Count |
| | `F3.2` | Velocity & Network: Milestones Count and Executive/Advisor Network Size |
| | `F3.3` | Investor Toggles: VC Backed, Angel Backed, Top 500 VC / Tier-1 Accelerator |
| | `F3.4` | Intellectual Property: Patents & IP Assets Count |
| | `F3.5` | Business Model Type: B2B SaaS, B2C, Marketplace, Smart Hardware |
| **Computation Engines** | `F4.1` | Actuarial Weibull 1-10 Year Survival Curve ($S(t) = e^{-(t/\lambda)^k}$) |
| | `F4.2` | 10,000-run Stochastic Monte Carlo Financial Stress Simulation & Cash Envelope |
| | `F4.3` | 4-Model ML Suite (XGBoost 88%, Random Forest 85%, Gradient Boosting 83%, LogReg 76%) |
| | `F4.4` | SHAP Feature Attribution Waterfall & Risk Driver Breakdown |
| | `F4.5` | Ranked Sensitivity Mitigation Levers Generator |
| **UI/UX & Localization** | `F5.1` | Two-tab navigation & i18n Language Switcher (EN <-> 繁體中文) |
| | `F5.2` | Executive PDF / JSON Report Export Button |
| | `F5.3` | Privacy-First In-Memory Computation & Client-side Engine Fallback |

---

## 📦 Python Library / CLI Usage (`pip install open-viability`)

```python
from backend.app.core.deepseek_parser import DeepSeekParser
from backend.app.core.deepseek_pivot import DeepSeekPivotEngine
from backend.app.core.actuarial import ActuarialEngine
from backend.app.core.ml_scorer import MLViabilityScorer

# 1. DeepSeek Pre-Startup Prompt Parser
parser = DeepSeekParser()
idea_res = parser.parse_idea("A smart home IoT hardware device brand in Shenzhen", lang="en")
print("Parsed NAICS Code:", idea_res["industry_code"])
print("12-Month Itemized Budget:", idea_res["itemized_budget_12m"])
print("Top 3 Failure Warnings:", idea_res["top_3_failure_patterns"])

# 2. Multi-Model ML Viability Scorer
scorer = MLViabilityScorer()
ml_res = scorer.predict(
    initial_capital=300000.0,
    monthly_revenue=15000.0,
    monthly_burn=28000.0,
    gross_margin=45.0,
    founder_experience_years=6.0,
    team_size=6,
    market_size_millions=500.0,
    competition_intensity=3,
    funding_total_usd=400000.0,
    funding_rounds=2,
    milestones_count=4,
    relationships_count=8,
    has_vc=True,
    has_top_tier_investor=True,
    patents_count=2,
    business_model="HARDWARE",
    lang="zh-TW"
)
print("Multi-Model Breakdown:", ml_res["model_breakdown"])

# 3. DeepSeek-R1 Pivot & Customer Validation Generator
pivot_engine = DeepSeekPivotEngine()
pivots = pivot_engine.generate_pivot_and_validation(
    business_profile={"business_model": "HARDWARE", "monthly_burn_fixed": 35000},
    insolvency_risk_pct=75.0,
    lang="zh-TW"
)
print("Strategic Pivots:", pivots["strategic_pivots"])
print("10-Question Validation Plan:", pivots["customer_validation_plan"])
```

---

## 🏗️ Directory Structure

```
open-viability/
├── backend/
│   ├── app/
│   │   ├── main.py                   # FastAPI application entrypoint
│   │   ├── api/                      # REST endpoints (/ideation/parse, /pivot/generate, /viability/calculate)
│   │   ├── core/
│   │   │   ├── deepseek_parser.py    # Pre-startup prompt parser using DeepSeek API
│   │   │   ├── gba_localization.py   # GBA 6-city economic benchmarks & 1.08x multiplier
│   │   │   ├── deepseek_pivot.py     # DeepSeek-R1 pivot & 10-question customer validation plan
│   │   │   ├── actuarial.py          # Actuarial Weibull survival curve generator
│   │   │   ├── monte_carlo.py        # 10,000-iteration cash flow simulator
│   │   │   ├── ml_scorer.py          # 4-algorithm ML suite (XGBoost, RF 85%, GB, LogReg)
│   │   │   └── sensitivity.py        # Variable sensitivity & lever optimization engine
│   │   └── data/                     # Datasets (BLS, OECD, Eurostat, ISIC, GBA)
│   ├── tests/                        # Pytest & Selenium automated QA test suite
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── app/                      # Next.js two-tab pages & layout
│   │   ├── components/               # PreStartupIdeation, DeepSeekPivotCard, CalculatorForm
│   │   └── lib/                      # API client, types, and i18n dictionary
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml
├── USER_GUIDE.md                     # Bilingual User Guide & Operational Manual
├── LICENSE (MIT)
└── README.md
```

---

## 🐳 Running with Docker (`docker compose up --build`)

Set your DeepSeek API Key in environment or `.env`:
```bash
export DEEPSEEK_API_KEY="your-deepseek-api-key"
docker compose up --build
```

- **Frontend Workbench**: `http://localhost:3000`
- **FastAPI Engine API**: `http://localhost:8000/docs`

---

## 🧪 Testing

Run PyTest unit tests and Selenium Automated E2E test suite:
```bash
# Backend unit tests
PYTHONPATH=. pytest backend/tests

# Selenium E2E automated QA test suite
python3 backend/tests/full_function_qa_test.py
```

---

## 📄 License
Distributed under the [MIT License](LICENSE).
