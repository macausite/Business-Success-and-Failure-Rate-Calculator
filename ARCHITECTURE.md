# Business-Success-and-Failure-Rate-Calculator Architecture & Mathematical Foundations

## 📐 System Architecture Overview

`Business-Success-and-Failure-Rate-Calculator` follows a decoupled full-stack architecture designed for privacy-first, zero-telemetry calculation:

```
                  +-----------------------------------+
                  |     Next.js 14 Web Workbench      |
                  |  (TypeScript, Tailwind, Recharts) |
                  +-----------------+-----------------+
                                    |
                                    v  REST API / Client Fallback
                  +-----------------+-----------------+
                  |      FastAPI Backend Engine       |
                  +-------+---------+---------+-------+
                          |         |         |
         +----------------+         |         +----------------+
         v                          v                          v
+------------------+      +-------------------+      +-------------------+
|  actuarial.py    |      |  monte_carlo.py   |      |  sensitivity.py   |
| Weibull Fitting  |      | 10,000 Stochastic |      |  Mitigation &     |
| BLS / OECD Curves|      | Cash Simulation   |      |  Lever Ranking    |
+------------------+      +-------------------+      +-------------------+
```

---

## 🧮 Mathematical Foundations

### 1. Macro Survival Engine (`actuarial.py`)

Macro actuarial survival rates are modeled using a 2-parameter Weibull distribution:

$$S(t) = \exp\left( -\left(\frac{t}{\lambda}\right)^k \right)$$

Where:
- $t$: Time horizon in years ($1 \le t \le 10$).
- $k$: Weibull shape parameter (determines hazard rate behavior: $k > 1$ represents increasing mortality rate over time).
- $\lambda$: Weibull scale parameter (characteristic lifespan).

#### Micro-Financial Modifier
The scale parameter $\lambda$ is dynamically adjusted by micro-financial parameters:

$$\lambda_{\text{adj}} = \lambda_{\text{baseline}} \cdot \text{RunwayModifier} \cdot \text{MarginModifier} \cdot \text{RegionModifier}$$

Where:
- $\text{RunwayModifier} = \min\left(1.35, \max\left(0.65, \frac{\text{RunwayMonths}}{18}\right)\right)$
- $\text{MarginModifier} = 1.0 + 0.8 \cdot (\text{GrossMargin} - \text{IndustryMargin})$

---

### 2. Financial Monte Carlo Stress Tester (`monte_carlo.py`)

Simulates $N = 10,000$ stochastic iterations over $M = 36$ months.

#### Stochastic Equations:
Monthly customer growth with normal distribution noise:

$$G_m \sim \mathcal{N}(\mu_{\text{growth}}, \sigma_{\text{growth}})$$

$$\text{Churn}_m \sim \mathcal{N}(\mu_{\text{churn}}, 0.25 \cdot \mu_{\text{churn}})$$

$$\text{Customers}_m = \text{Customers}_{m-1} \cdot (1 - \text{Churn}_m + G_m)$$

$$\text{Revenue}_m = \text{Customers}_m \cdot \text{ARPU}$$

$$\text{Cash}_m = \text{Cash}_{m-1} + \text{Revenue}_m - (\text{FixedBurn} + \text{NewCustomers}_m \cdot \text{CAC}_m)$$

#### Insolvency Probability:

$$P(\text{Insolvency}_M) = \frac{1}{N} \sum_{i=1}^{N} \mathbb{I}\left( \min_{m \in [1, M]} \text{Cash}_{i, m} \le 0 \right)$$

---

### 3. Sensitivity & Mitigation Engine (`sensitivity.py`)

Evaluates the survival probability gain $\Delta S_{36\text{M}}$ for candidate levers $L$:

$$\Delta S_{36\text{M}}(L) = S_{36\text{M}}(L) - S_{36\text{M}}(\text{Baseline})$$

Levers are ranked in descending order of $\Delta S_{36\text{M}}(L)$.
