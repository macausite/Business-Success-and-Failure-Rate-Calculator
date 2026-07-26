from typing import Dict, Any, List

class GBALocalizationEngine:
    """
    Greater Bay Area (粵港澳大灣區 - GBA) Regional Economic Localization Engine.
    Handles regional multipliers, city tech cluster benchmarks (HK, SZ, GZ, MO, DG, ZH),
    and specialized sector cost adjustments.
    """
    
    GBA_CITIES: Dict[str, Dict[str, Any]] = {
        "HK": {
            "name": "Hong Kong (香港)",
            "focus": "FinTech, Web3 & International Capital Hub",
            "gdp_usd_billions": 360,
            "cost_multiplier": 1.45,
            "survival_multiplier": 1.08
        },
        "SZ": {
            "name": "Shenzhen (深圳)",
            "focus": "Smart Hardware, Microelectronics & R&D",
            "gdp_usd_billions": 480,
            "cost_multiplier": 1.15,
            "survival_multiplier": 1.12
        },
        "GZ": {
            "name": "Guangzhou (廣州)",
            "focus": "Cross-Border E-Commerce, Automotive & BioTech",
            "gdp_usd_billions": 430,
            "cost_multiplier": 1.00,
            "survival_multiplier": 1.06
        },
        "MO": {
            "name": "Macao (澳門)",
            "focus": "Tourism, Gaming Tech & TCM Health Care",
            "gdp_usd_billions": 40,
            "cost_multiplier": 1.20,
            "survival_multiplier": 1.05
        },
        "DG": {
            "name": "Dongguan (東莞)",
            "focus": "Advanced Electronics Manufacturing & Robotics",
            "gdp_usd_billions": 160,
            "cost_multiplier": 0.85,
            "survival_multiplier": 1.07
        },
        "ZH": {
            "name": "Zhuhai (珠海)",
            "focus": "Aeronautics, Integrated Circuits & Clean Tech",
            "gdp_usd_billions": 60,
            "cost_multiplier": 0.90,
            "survival_multiplier": 1.05
        }
    }

    GBA_SECTOR_MULTIPLIERS: Dict[str, Dict[str, Any]] = {
        "3345": {"name": "Smart Hardware & Consumer Electronics", "multiplier": 1.12, "cac_reduction": 0.15},
        "4541": {"name": "Cross-Border E-Commerce & Logistics", "multiplier": 1.10, "cac_reduction": 0.12},
        "3359": {"name": "New Energy Vehicles & Battery Tech", "multiplier": 1.15, "cac_reduction": 0.10},
        "5221": {"name": "FinTech & RegTech Solutions", "multiplier": 1.08, "cac_reduction": 0.08},
        "3254": {"name": "BioTech & Traditional Chinese Medicine", "multiplier": 1.06, "cac_reduction": 0.05},
        "5191": {"name": "Web3, Digital Economy & AI Software", "multiplier": 1.09, "cac_reduction": 0.10}
    }

    def apply_gba_multipliers(
        self,
        base_survival_pct: float,
        industry_code: str,
        city_code: str = "SZ"
    ) -> Dict[str, Any]:
        """
        Applies regional GBA multipliers (1.08x base factor) to Weibull survival probability.
        """
        city_info = self.GBA_CITIES.get(city_code, self.GBA_CITIES["SZ"])
        sector_info = self.GBA_SECTOR_MULTIPLIERS.get(
            industry_code,
            {"name": "General Tech & Services", "multiplier": 1.08, "cac_reduction": 0.05}
        )

        adjusted_survival = min(98.5, base_survival_pct * sector_info["multiplier"])
        
        return {
            "region": "GBA",
            "city": city_info["name"],
            "sector": sector_info["name"],
            "base_survival_pct": round(base_survival_pct, 1),
            "gba_adjusted_survival_pct": round(adjusted_survival, 1),
            "regional_multiplier": sector_info["multiplier"],
            "city_cost_multiplier": city_info["cost_multiplier"],
            "cac_advantage_pct": round(sector_info["cac_reduction"] * 100, 1)
        }
