# Benchmark Data Sources & Methodology

## 📊 Dataset Provenance

The actuarial survival curves embedded in `Business-Success-and-Failure-Rate-Calculator` (`data/naics_benchmarks.json` and `data/isic_benchmarks.json`) are compiled from official statistical agencies:

1. **U.S. Bureau of Labor Statistics (BLS)**
   - *Dataset*: Business Employment Dynamics (BED) Establishment Survival Statistics.
   - *Coverage*: NAICS 2-digit to 4-digit sectors across 1- to 10-year tracking cohorts.
   - *Source Link*: [https://www.bls.gov/bdm/bdmsubs.htm](https://www.bls.gov/bdm/bdmsubs.htm)

2. **Organisation for Economic Co-operation and Development (OECD)**
   - *Dataset*: Structural and Demographic Business Statistics (SDBS) Business Demography Indicators.
   - *Coverage*: ISIC Rev. 4 sector codes across member countries (US, EU, UK, Canada, Japan).
   - *Source Link*: [https://stats.oecd.org/Index.aspx?DataSetCode=SDBS_BDS](https://stats.oecd.org/Index.aspx?DataSetCode=SDBS_BDS)

3. **Eurostat**
   - *Dataset*: Business Demography Statistics by Size Class and NACE Rev. 2 Activity.
   - *Coverage*: 1- to 5-year survival rates across European Union member states.
   - *Source Link*: [https://ec.europa.eu/eurostat/web/structural-business-statistics](https://ec.europa.eu/eurostat/web/structural-business-statistics)

---

## 🔬 Benchmark Weibull Parameters

| Industry Code | Sector Name | Classification | Weibull Shape ($k$) | Weibull Scale ($\lambda$) | 5-Year Survival (%) |
|---|---|---|---|---|---|
| `5415` | Computer Systems Design (SaaS) | NAICS | 1.45 | 9.20 | 46.5% |
| `5416` | Management Consulting | NAICS | 1.35 | 10.50 | 51.0% |
| `4451` | Grocery & Food Retail | NAICS | 1.25 | 7.80 | 37.2% |
| `7225` | Restaurants & Hospitality | NAICS | 1.15 | 6.20 | 27.5% |
| `2362` | Nonresidential Construction | NAICS | 1.30 | 8.50 | 41.6% |
| `6211` | Healthcare Services | NAICS | 1.55 | 12.80 | 60.3% |
| `J620` | Computer Programming | ISIC | 1.42 | 9.50 | 47.7% |
| `G471` | Retail Sale Non-specialized | ISIC | 1.22 | 7.50 | 35.5% |
| `I561` | Restaurants & Food Service | ISIC | 1.12 | 6.00 | 25.7% |
| `M702` | Management Consultancy | ISIC | 1.32 | 10.20 | 49.9% |
