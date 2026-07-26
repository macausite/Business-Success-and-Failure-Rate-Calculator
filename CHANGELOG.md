# Changelog

All notable changes to **Business-Success-and-Failure-Rate-Calculator** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - 2026-07-26

### Added
- **Actuarial Weibull Engine (`actuarial.py`)**: 2-parameter Weibull curve fitting $S(t) = e^{-(t/\lambda)^k}$ for US NAICS and International ISIC codes.
- **Monte Carlo Stress Tester (`monte_carlo.py`)**: 10,000-iteration cash flow simulation with Geometric Brownian Motion growth variance, CAC payback shocks, 12M/24M risk outputs, and cash zero depletion frequency distribution.
- **Sensitivity & Mitigation Engine (`sensitivity.py`)**: Ranked mitigation levers sorted by exact % survival probability gain.
- **FastAPI REST API**: Endpoints for `/benchmarks/industries`, `/simulate`, `/predict`, `/sensitivity`, and `/viability/calculate`.
- **Next.js 14 Web Workbench**: Responsive dark-mode UI with Recharts area graphs, radar score dial, and 1-click JSON/PDF report export.
- **Google Open Knowledge & Open Source Documentation Suite**: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `GOVERNANCE.md`, `SECURITY.md`, `ARCHITECTURE.md`, `DATA_SOURCES.md`, and `API_SPECIFICATION.md`.
