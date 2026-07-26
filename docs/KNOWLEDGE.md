# Knowledge Base: Open Viability (AI Startup Actuarial Risk Engine)

---
# Entity Overview

name: Open Viability
type: Software System / Actuarial Risk Framework / AI Engine
version: 2.0.0
license: MIT
repository: https://github.com/macausite/Business-Success-and-Failure-Rate-Calculator
primary_domain: Startup Actuarial Science & Venture Risk Quantification
core_technologies:
  - Python 3.9+
  - FastAPI
  - DeepSeek API (deepseek-v4-flash / DeepSeek-R1)
  - Next.js 14 (React / Tailwind CSS)
  - NumPy / SciPy / XGBoost / Scikit-Learn

description: >
  Open Viability is an open-source, privacy-first startup financial risk engine and AI ideation parser.
  It combines DeepSeek LLM natural language processing, 2-parameter Weibull actuarial survival distributions,
  stochastic Monte Carlo simulations, and a 4-algorithm machine learning classification suite to quantify 1-10 year
  business survival probabilities and auto-generate strategic turnaround pivots.

---
# Section 1: System Architecture & Mathematical Foundations

## 1.1 Pre-Startup AI Ideation Layer (`deepseek_parser.py`)
The AI ideation layer translates plain-text user business concept prompts into structured actuarial parameter sets.

- **System Auto-Detection**: Detects geographical references to determine the regional baseline and default classification standard:
  - `Macau / 澳門` $\rightarrow$ Region: `GBA`, System: `CAME`
  - `Hong Kong / 香港` $\rightarrow$ Region: `GBA`, System: `HSIC`
  - `Shenzhen / Guangzhou / China` $\rightarrow$ Region: `GBA`, System: `GB_T4754`
  - `Europe / UK` $\rightarrow$ Region: `EU`, System: `ISIC`
  - Default / Global $\rightarrow$ Region: `US`, System: `NAICS`

- **Two-Pass DeepSeek Semantic Industry Verifier**:
  1. *Pass 1 (Missing Code)*: If the initial parsed code is not in the benchmark database, DeepSeek maps the prompt against all available benchmark codes in that system.
  2. *Pass 2 (Semantic Validation)*: Even if the code exists in the database, DeepSeek verifies whether the classification is semantically accurate for the given description. If incorrect (e.g., matching a second-hand exchange platform to Education `8500`), DeepSeek remaps it to the proper sector (e.g., E-Commerce `4791`).
  3. *Fallback*: Uses intelligent keyword matching if API connection fails or key is unconfigured.

- **Financial Consistency Reconciliation**:
  - Ensures initial capital reserves ($C_0$) $\ge$ total 12-month itemised launch budget $\sum B_i$.
  - Adjusts agency/non-tech business models by suppressing excessive engineering payroll ($80k+) in favor of operational staff.

## 1.2 Actuarial Weibull Survival Engine (`actuarial.py`)
Models baseline survival curves using a cumulative hazard function derived from two-parameter Weibull distributions calibrated against BLS, OECD, Eurostat, and regional Census data.

$$\text{Survival Probability } S(t) = e^{-\left(\frac{t}{\lambda}\right)^k}$$

- **Shape Parameter ($k$)**: Represents failure rate acceleration ($k > 1$ denotes infant mortality and increasing hazard rate over time).
- **Scale Parameter ($\lambda$)**: Characteristic lifespan metric (months/years to 36.8% survival probability).
- **Regional Multiplier ($M_{GBA}$)**:
  For Greater Bay Area businesses, survival probabilities undergo regional scaling:
  $$S_{GBA}(t) = \min(1.0, S(t) \cdot 1.08)$$

## 1.3 Stochastic Monte Carlo Financial Stress Tester (`monte_carlo.py`)
Executes $N = 10,000$ independent simulations over a $T = 36$-month horizon to model cash balance trajectories under stochastic volatility.

$$\Delta \text{Revenue}_t = \text{Revenue}_{t-1} \cdot (1 + \mu_{\text{MoM}} + \epsilon_{\text{rev}}), \quad \epsilon_{\text{rev}} \sim \mathcal{N}(0, \sigma_{\text{rev}}^2)$$
$$\text{Cash}_t = \text{Cash}_{t-1} + \text{Revenue}_t \cdot \text{Gross Margin} - \text{Burn}_t$$

- **Outputs**:
  - Cash Envelopes: P10 (Pessimistic), P50 (Median), P90 (Optimistic).
  - 36-Month Insolvency Probability ($P(\text{Cash}_t \le 0)$).
  - Month of Maximum Capital Depletion (Runway Limit).

## 1.4 Multi-Algorithm Machine Learning Suite (`ml_scorer.py`)
Evaluates startup profiles across four trained classifiers to output an integrated Viability Score (0–100):

| Model Name | Weight | Primary Feature Inputs |
| :--- | :--- | :--- |
| **XGBoost Classifier** | 40% | Unit economics, CAC payback, Runway ratio, Founder experience |
| **Random Forest** | 30% | Capital reserves, Team size, Market size (TAM), Fixed cost ratio |
| **Gradient Boosting** | 20% | Milestones count, Investor tier, Patent count, Macro survival baseline |
| **Logistic Regression** | 10% | Linear baseline ratios, Business model dummy variables |

## 1.5 DeepSeek-R1 Strategic Turnaround Engine (`deepseek_pivot.py`)
Triggered automatically when the 36-month insolvency risk exceeds 60% or overall ML Viability Score falls below 45/100.
- Generates 3 strategic business model pivots (e.g., B2C to B2B SaaS, Managed Marketplace, Productised Service).
- Generates a 10-question Customer PMF Validation Interview Script tailored to the startup concept.

---
# Section 2: Industry Benchmark Datasets

The system contains five localized JSON benchmark registries under `backend/app/data/`:

| System Code | Name & Region | Key Code Ranges Covered |
| :--- | :--- | :--- |
| **CAME** | Macau Classification of Economic Activities | 8500 (Education), 4791 (E-Commerce/Retail), 6200 (IT/Software), 5610 (Tourism/Hospitality), 6410 (FinTech), 8600 (Healthcare/TCM), 7410 (Professional Services) |
| **HSIC** | Hong Kong Standard Industrial Classification | 8549 (Education), 6200 (Software), 5610 (Dining/Retail), 6410 (Finance), 4791 (E-Commerce) |
| **GB_T4754** | National Economy Industry Classification (China/GBA) | 8299 (Education Support), 6510 (Software), 5310 (Catering), 6910 (Financial Tech) |
| **NAICS** | North American Industry Classification System | 6117 (Educational Support), 5415 (Computer Systems Design), 4541 (E-Commerce), 7225 (Restaurants) |
| **ISIC** | International Standard Industrial Classification | P854 (Education), J620 (Computer Programming), G479 (Non-store Retail), I561 (Restaurants) |

---
# Section 3: REST API Interface Specifications

## Endpoint Matrix

### `POST /api/v1/ideation/parse`
- **Request Body**: `{"idea_prompt": "string", "lang": "en" | "zh-TW"}`
- **Response**: Full structured parsing object (`industry_code`, `industry_name`, `estimated_initial_capital`, `itemized_budget_12m`, `budget_details_breakdown`, `competitive_moat_matrix`, `gtm_strategy_mix`, `top_3_failure_patterns`, `engine_status`).

### `POST /api/v1/ideation/map-industry`
- **Query Params**: `idea_prompt` (string), `system` (string, e.g., "CAME", "NAICS")
- **Response**: `{"industry_system": "CAME", "industry_code": "4791", "industry_name": "Macau CAME 4791: E-Commerce..."}`

### `POST /api/v1/viability/calculate`
- **Request Body**: `BusinessProfileRequest` JSON schema
- **Response**: Full actuarial curve, Monte Carlo distribution percentiles, 4-model ML prediction, sensitivity levers ranking, and optional DeepSeek pivot payload.

### `GET /api/v1/benchmarks/industries`
- **Query Params**: `system` (default: "NAICS")
- **Response**: Array of industry objects with default margins, monthly burn, seed capital, and risk factors.

---
# Section 4: Operational & Environment Configuration

## 4.1 Environment File Contract (`.env`)
Secrets and environment variables are maintained in `.env` (gitignored). Template provided in `.env.example`:

```bash
# DeepSeek API Key (Required for live AI parsing & pivots)
DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Backend Server Configuration
PORT=8080

# Frontend Next.js Endpoint Mapping
NEXT_PUBLIC_API_URL=http://localhost:8080/api/v1

# Model Selection Override (Optional)
DEEPSEEK_MODEL=deepseek-v4-flash
```

## 4.2 Single-Command Process Management
Service lifecycle is controlled via `start.sh`:
- Automatic stale process termination on ports `8080` (FastAPI) and `3005` (Next.js).
- Health check verification loop before launching frontend UI.
- Unified signal handling for graceful shutdown (`SIGINT` / `SIGTERM`).

---
# Section 5: Verification & Testing Suite

## Test Protocols
- **Backend Unit Tests**: `pytest backend/tests`
- **Live DeepSeek API Verification**: `pytest backend/tests/test_deepseek_live.py`
- **Full-System Automated QA Suite**: `python3 backend/tests/full_function_qa_test.py`
- **Frontend Verification**: `npm run build` inside `frontend/`
