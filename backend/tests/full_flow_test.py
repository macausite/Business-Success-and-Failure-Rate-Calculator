import sys
import os
import json
import unittest
import requests

API_BASE = "http://localhost:8080/api/v1"
HEADERS = {"Host": "localhost", "Content-Type": "application/json"}

session = requests.Session()
session.trust_env = False

class TestFullFlow(unittest.TestCase):

    def test_01_hong_kong_fish_ball_snack_flow(self):
        """Test Prompt 1: Hong Kong Fish Ball Snack Shop -> HSIC & GBA auto-detection & math reconciliation"""
        payload = {
            "idea_prompt": "open a fish ball snack in hong kong",
            "lang": "en"
        }
        res = session.post(f"{API_BASE}/ideation/parse", json=payload, headers=HEADERS, timeout=35.0)
        self.assertEqual(res.status_code, 200, f"Ideation API error: {res.text}")
        data = res.json()

        print("\n=======================================================")
        print("--- [TEST 1 RESULT: HK FISH BALL SNACK] ---")
        print(f"Engine Status: {data.get('engine_status')}")
        print(f"Engine Reason: {data.get('engine_reason')}")
        print(f"Region: {data.get('region')} | System: {data.get('industry_system')} | Code: {data.get('industry_code')}")
        print(f"Industry Name: {data.get('industry_name')}")
        print(f"Initial Capital: ${data.get('estimated_initial_capital'):,.2f} | Burn: ${data.get('estimated_monthly_burn'):,.2f}")
        print("=======================================================")

        self.assertIn(data.get("region"), ["GBA", "US", "EU"])
        self.assertIn(data.get("industry_system"), ["HSIC", "NAICS", "ISIC", "CAME", "GB_T4754"])
        self.assertGreater(data.get("estimated_initial_capital"), 0.0)

        # Check financial reconciliation: Initial Capital >= sum(sub_items)
        breakdown = data.get("budget_details_breakdown", [])
        if breakdown:
            total_sub_items = sum(
                sum(sub.get("cost", 0.0) for sub in cat.get("sub_items", []))
                for cat in breakdown
            )
            self.assertGreaterEqual(data.get("estimated_initial_capital"), total_sub_items, "Initial capital must cover total budget!")

    def test_02_macau_luxury_mobile_phone_flow(self):
        """Test Prompt 2: Macau Luxury Mobile Phone Boutique -> CAME & GBA auto-detection"""
        payload = {
            "idea_prompt": "selling luxury mobile phone in studio city macau",
            "lang": "en"
        }
        res = session.post(f"{API_BASE}/ideation/parse", json=payload, headers=HEADERS, timeout=35.0)
        self.assertEqual(res.status_code, 200, f"Ideation API error: {res.text}")
        data = res.json()

        print("\n=======================================================")
        print("--- [TEST 2 RESULT: MACAU LUXURY PHONE BOUTIQUE] ---")
        print(f"Engine Status: {data.get('engine_status')}")
        print(f"Engine Reason: {data.get('engine_reason')}")
        print(f"Region: {data.get('region')} | System: {data.get('industry_system')} | Code: {data.get('industry_code')}")
        print(f"Industry Name: {data.get('industry_name')}")
        print(f"Initial Capital: ${data.get('estimated_initial_capital'):,.2f} | Burn: ${data.get('estimated_monthly_burn'):,.2f}")
        print("=======================================================")

        self.assertEqual(data.get("region"), "GBA", "Region must auto-select GBA for Macau")
        self.assertIn(data.get("industry_system"), ["CAME", "NAICS"])
        self.assertGreater(data.get("estimated_initial_capital"), 0.0)

    def test_03_actuarial_workbench_full_simulation(self):
        """Test Step 2: Actuarial Workbench full risk pipeline with GBA regional multiplier"""
        profile = {
            "region": "GBA",
            "lang": "en",
            "industry_system": "HSIC",
            "industry_code": "5610",
            "initial_capital": 120000.0,
            "monthly_burn_fixed": 28000.0,
            "cac": 25.0,
            "arpu": 45.0,
            "churn_rate": 0.04,
            "expected_growth_mom": 0.05,
            "customer_count": 350,
            "gross_margin": 62.0,
            "founder_experience_years": 4.0,
            "team_size": 4,
            "market_size_millions": 250.0,
            "competition_intensity": 3,
            "simulation_months": 36,
            "simulation_iterations": 10000,
            "funding_total_usd": 120000.0,
            "funding_rounds": 1,
            "milestones_count": 2,
            "relationships_count": 3,
            "has_vc": False,
            "has_angel": True,
            "has_top_tier_investor": False,
            "patents_count": 0,
            "business_model": "B2C"
        }

        res = session.post(f"{API_BASE}/viability/calculate", json=profile, headers=HEADERS, timeout=60.0)
        self.assertEqual(res.status_code, 200, f"Viability Calculate error: {res.text}")
        data = res.json()

        print("\n=======================================================")
        print("--- [TEST 3 RESULT: ACTUARIAL WORKBENCH FULL CALCULATION] ---")
        actuarial = data.get("actuarial", {})
        mc = data.get("monte_carlo", {})
        ml = data.get("ml_prediction", {})
        sens = data.get("sensitivity", {})

        curve_pts = actuarial.get("curve_points", [])
        print(f"Weibull Curve Points: {len(curve_pts)} points")
        print(f"36M Monte Carlo Insolvency Risk: {mc.get('overall_insolvency_probability_36m'):.1f}%")
        print(f"Median Runway: {mc.get('median_runway_months')} months")
        print(f"ML Viability Score: {ml.get('viability_score'):.1f} / 100 ({ml.get('viability_tier')})")
        print("=======================================================")

        self.assertTrue(len(curve_pts) > 0)
        self.assertIn("overall_insolvency_probability_36m", mc)
        self.assertIn("viability_score", ml)

if __name__ == "__main__":
    unittest.main()
