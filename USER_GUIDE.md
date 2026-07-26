# Business-Success-and-Failure-Rate-Calculator v2.0 AI | User Guide & Operational Manual 📖
*(企業生存率計算器、DeepSeek AI 創業分析與財務風險精算引擎 - 使用者手冊)*

Welcome to **Business-Success-and-Failure-Rate-Calculator v2.0 AI**, a privacy-first actuarial survival probability, pre-startup AI ideation, and financial risk modeling suite powered by DeepSeek AI.

---

## 📋 Table of Contents
1. [Platform Overview & New v2.0 AI Architecture](#-platform-overview--new-v20-ai-architecture)
2. [Tab 1: Pre-Startup AI Ideation Layer (`deepseek_parser.py`)](#tab-1-pre-startup-ai-ideation-layer-deepseek_parserpy)
3. [Tab 2: Actuarial Calculator Workbench (`actuarial.py` & `gba_localization.py`)](#tab-2-actuarial-calculator-workbench-actuarialpy--gba_localizationpy)
4. [DeepSeek-R1 Strategic Turnaround Pivots (`deepseek_pivot.py`)](#deepseek-r1-strategic-turnaround-pivots-deepseek_pivotpy)
5. [Multi-Algorithm Machine Learning Suite (`ml_scorer.py`)](#multi-algorithm-machine-learning-suite-ml_scorerpy)
6. [Language Switcher & Privacy Guarantee](#-language-switcher--privacy-guarantee)
7. [One-Click Report Export](#-one-click-report-export)

---

## 🌐 Platform Overview & New v2.0 AI Architecture

**Business-Success-and-Failure-Rate-Calculator v2.0 AI** bridges plain-text business descriptions with macro actuarial survival statistics (BLS, OECD, and Greater Bay Area economic data) and machine learning models trained on 50,000+ Crunchbase startups.

### Core Engines & Modules:
1. **`deepseek_parser.py` (Pre-Startup Ideation Layer)**: Converts free-text business ideas into structured NAICS codes, 12-month itemized launch budgets, estimated CAC/ARPU/burn, and top 3 historical failure patterns.
2. **`gba_localization.py` (GBA Economic Regional Engine)**: Applies 1.08x regional multipliers and specialized tech cluster factors across Hong Kong, Shenzhen, Guangzhou, Macao, Dongguan, and Zhuhai.
3. **`deepseek_pivot.py` (Pivot & PMF Validation Engine)**: Auto-triggered when 36-month insolvency risk exceeds 60%. Calls DeepSeek-R1 reasoning to generate 3 strategic business model pivots and a 10-question customer validation plan.
4. **`ml_scorer.py` (Crunchbase ML Suite)**: Benchmarks startup profiles across 4 classifiers: **XGBoost (88%)**, **Random Forest (85% paper benchmark)**, **Gradient Boosting (83%)**, and **Logistic Regression (76%)**.

---

## 💡 Tab 1: Pre-Startup AI Ideation Layer (`deepseek_parser.py`)

1. Navigate to **Tab 1: Pre-Startup AI Ideation (AI 創業前置分析)**.
2. Type or paste your startup idea in plain text into the input prompt box (e.g., *"A smart home IoT hardware device brand based in Shenzhen targeting cross-border e-commerce..."*), or click one of the **Sample Prompt Templates**.
3. Click **"Parse Business Idea with DeepSeek AI"**.
4. Review the generated pre-startup analysis:
   - **NAICS Code & Sector Name**: Automatic classification.
   - **Financial Estimates**: Initial Launch Capital, CAC, ARPU, Fixed Monthly Burn.
   - **12-Month Itemized Launch Budget**: R&D, Moulding/Inventory, Marketing, Payroll, and Legal overhead.
   - **Top 3 Historical Failure Patterns**: Common failure pitfalls and historical frequency warnings.
5. Click **"Auto-Fill & Launch Actuarial Risk Workbench"** to seamlessly transfer parsed metrics into Tab 2.

---

## 🧮 Tab 2: Actuarial Calculator Workbench (`actuarial.py` & `gba_localization.py`)

1. **Step 1: Region & Industry Benchmark Selection**:
   - Choose between **United States (US)**, **EU / OECD**, **Global Market**, or **Greater Bay Area (粵港澳大灣區 - GBA)**.
   - *GBA Regional Mode*: Displays 6-city economic cluster metrics (HK, SZ, GZ, MO, DG, ZH) with 1.08x regional survival multipliers.
   - Select Industry Classification Standard (**NAICS** or **ISIC**).
2. **Step 2: Financial Projections & Crunchbase Capital Features**:
   - Adjust Seed Capital, Fixed Monthly Operating Burn, CAC, ARPU, Churn Rate %, and MoM Growth %.
   - Input Crunchbase Capital features: Total Funding Raised ($), Funding Rounds, Milestones, Executive Network Size, Patents & IP, Business Model (B2B, B2C, Marketplace, Hardware), and Investor Toggles (VC, Angel, Top 500 VC).
3. Click **"Run Monte Carlo & Actuarial Engine"**.

---

## 🔄 DeepSeek-R1 Strategic Turnaround Pivots (`deepseek_pivot.py`)

When your profile's 36-month insolvency risk exceeds 60% (or viability score falls below 45), the **DeepSeek-R1 Pivot & Customer Validation Card** automatically renders:

1. **3 Strategic Business Model Pivots**:
   - Pivot Title & Target Business Model (e.g., *Shift from B2C Hardware to B2B Enterprise Licensing*).
   - Strategic Rationale & Expected Percentage Point Boost in Survival Probability.
2. **10-Question PMF Customer Validation Plan**:
   - Structured interview questions across Problem Validation, Willingness-to-Pay, Channel Discovery, Product-Market Fit, and Churn Prevention.

---

## 📊 Multi-Algorithm Machine Learning Suite (`ml_scorer.py`)

Visualizes side-by-side performance across 4 machine learning algorithms:
- 🔵 **XGBoost Classifier (88% Accuracy)**: High-dimensional non-linear feature interaction scoring.
- 🟢 **Random Forest Classifier (85% Paper Benchmark)**: Baseline model from top Crunchbase research literature.
- 🟣 **Gradient Boosting Classifier (83% Accuracy)**: Sequential error-correction scoring.
- ⚪ **Logistic Regression Classifier (76% Accuracy)**: Linear probability baseline.

---

## 🌐 Language Switcher & Privacy Guarantee

- **Bilingual Support**: Click **EN** or **繁體中文** in the header to switch the entire application interface and backend text dynamically.
- **Privacy Guarantee**: All computations run securely in-memory. Zero financial data or business idea prompts are persisted.

---

## 📥 One-Click Report Export

Click **"Export Report"** in the top right header to download a complete formatted JSON/PDF summary of your ideation budget, Weibull survival curve, Monte Carlo cash envelopes, and DeepSeek-R1 pivot action plan.
