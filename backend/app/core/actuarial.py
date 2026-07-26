import os
import json
import numpy as np
from scipy.stats import weibull_min
from typing import Dict, Any, List

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def load_benchmarks(system: str = "NAICS") -> Dict[str, Any]:
    """Loads benchmark data for NAICS, ISIC, HSIC (Hong Kong), CAME (Macau), or GB_T4754 (Mainland China)."""
    sys_upper = system.upper()
    if sys_upper in ["HSIC", "HK"]:
        filename = "hsic_benchmarks.json"
    elif sys_upper in ["CAME", "MACAU", "MO"]:
        filename = "came_benchmarks.json"
    elif sys_upper in ["GB_T4754", "GB", "CN", "CHINA"]:
        filename = "gb_benchmarks.json"
    elif sys_upper == "ISIC":
        filename = "isic_benchmarks.json"
    else:
        filename = "naics_benchmarks.json"

    filepath = os.path.join(DATA_DIR, filename)
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


class ActuarialEngine:
    def __init__(self, system: str = "NAICS", region: str = "US"):
        self.system = system.upper()
        self.region = region.upper()
        self.benchmarks = load_benchmarks(self.system)

    def get_industry_metadata(self, code: str) -> Dict[str, Any]:
        """Returns baseline metadata for a specific industry code."""
        if code in self.benchmarks:
            return self.benchmarks[code]
        fallback_key = list(self.benchmarks.keys())[0] if self.benchmarks else "5415"
        return self.benchmarks.get(fallback_key, {
            "code": code,
            "name": f"Industry Sector {code}",
            "sector": "General Business",
            "weibull_shape_k": 1.35,
            "weibull_scale_lambda": 9.0,
            "yearly_survival_rates": {str(i): max(10, 85 - i * 7.5) for i in range(1, 11)},
            "avg_gross_margin": 45.0,
            "avg_monthly_burn": 25000,
            "median_seed_capital": 150000,
            "failure_risk_factors": ["Market Competition", "Runway Depletion"]
        })

    def generate_survival_curve(
        self,
        code: str,
        initial_capital: float,
        monthly_burn: float,
        monthly_revenue: float,
        gross_margin: float,
        founder_experience_years: float = 5.0,
        years: int = 10
    ) -> Dict[str, Any]:
        """
        Fits a 2-parameter Weibull distribution S(t) = exp(-(t/lambda)^k)
        to model 1- to 10-year survival decay curves by industry sector and region
        (US, EU/OECD, Global, GBA - Greater Bay Area 粵港澳大灣區).
        """
        meta = self.get_industry_metadata(code)
        k = float(meta.get("weibull_shape_k", 1.35))
        scale_lambda = float(meta.get("weibull_scale_lambda", 9.0))

        # Regional multiplier adjustments
        # GBA (Greater Bay Area): Strong hardware supply chain & high market velocity
        region_mult = 1.0
        if self.region in ["EU", "OECD"]:
            region_mult = 0.95
        elif self.region == "GLOBAL":
            region_mult = 0.90
        elif self.region == "GBA":
            # GBA regional survival modifier reflecting rapid iteration & supply chain integration
            region_mult = 1.08

        net_burn = max(1.0, monthly_burn - (monthly_revenue * (gross_margin / 100.0)))
        runway_months = initial_capital / net_burn
        runway_modifier = min(1.35, max(0.65, runway_months / 18.0))

        adjusted_lambda = scale_lambda * runway_modifier * region_mult

        time_points = np.linspace(0.1, years, 20)

        # Weibull cumulative survival S(t) = exp(-(t/lambda)^k) * 100
        macro_baseline_s = np.exp(-((time_points / scale_lambda) ** k)) * 100.0
        custom_business_s = np.exp(-((time_points / adjusted_lambda) ** k)) * 100.0

        yearly_comparison = []
        for yr in range(1, years + 1):
            base_s = float(np.exp(-((yr / scale_lambda) ** k)) * 100.0)
            custom_s = float(np.exp(-((yr / adjusted_lambda) ** k)) * 100.0)
            yearly_comparison.append({
                "year": yr,
                "macro_baseline_survival_pct": round(base_s, 1),
                "custom_business_survival_pct": round(custom_s, 1),
                "delta_pct": round(custom_s - base_s, 1)
            })

        curve_points = []
        for t, b_s, c_s in zip(time_points, macro_baseline_s, custom_business_s):
            curve_points.append({
                "time_years": round(float(t), 2),
                "macro_baseline": round(float(b_s), 1),
                "custom_business": round(float(c_s), 1),
                "upper_bound": round(min(100.0, float(c_s) * 1.12), 1),
                "lower_bound": round(max(0.0, float(c_s) * 0.88), 1)
            })

        return {
            "region": self.region,
            "industry_system": self.system,
            "industry_code": code,
            "industry_name": meta.get("name"),
            "name_zh": meta.get("name_zh", meta.get("name")),
            "sector": meta.get("sector"),
            "sector_zh": meta.get("sector_zh", meta.get("sector")),
            "weibull_parameters": {
                "shape_k": k,
                "baseline_lambda": scale_lambda,
                "adjusted_lambda": round(adjusted_lambda, 3),
                "runway_months": round(runway_months, 1)
            },
            "curve_points": curve_points,
            "yearly_comparison": yearly_comparison
        }
