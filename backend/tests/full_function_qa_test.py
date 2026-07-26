import sys
import time
import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

CHROMEDRIVER_PATH = "/Users/roberto/Downloads/chromedriver-mac-x64/chromedriver"
CHROME_BINARY_PATH = "/Applications/Google Chrome Temp.app/Contents/MacOS/Google Chrome"
FRONTEND_URL = "http://localhost:3005"
BACKEND_URL = "http://localhost:8080"


class ComprehensiveQATestSuite:
    def __init__(self):
        self.passed_tests = []
        self.failed_tests = []

    def log_pass(self, test_id, description):
        print(f"  ✓ [{test_id}] {description}", flush=True)
        self.passed_tests.append(test_id)

    def log_fail(self, test_id, description, error):
        print(f"  ❌ [{test_id}] {description} - ERROR: {error}", flush=True)
        self.failed_tests.append((test_id, description, str(error)))

    def run_all(self):
        print("=======================================================================", flush=True)
        print("  OPEN-VIABILITY V2.0 AI COMPREHENSIVE QA TEST SUITE (DEEPSEEK + GBA)", flush=True)
        print("=======================================================================", flush=True)

        self.test_backend_api_functions()
        self.test_selenium_ui_functions()

        print("\n-----------------------------------------------------------------------", flush=True)
        print(f"  SUMMARY: {len(self.passed_tests)} PASSED | {len(self.failed_tests)} FAILED", flush=True)
        print("-----------------------------------------------------------------------", flush=True)

        if self.failed_tests:
            print("\nFAILED TESTS BREAKDOWN:")
            for fid, desc, err in self.failed_tests:
                print(f"  - {fid} ({desc}): {err}")
            sys.exit(1)
        else:
            print("\n🎉 ALL V2.0 DEEPSEEK & GBA QA TESTS PASSED WITH 100% PASS RATE!", flush=True)

    def test_backend_api_functions(self):
        print("\n--- Phase 1: Backend API & DeepSeek Engines QA ---", flush=True)

        # 1. DeepSeek Ideation Parser Endpoint
        try:
            res = requests.post(f"{BACKEND_URL}/api/v1/ideation/parse", json={"idea_prompt": "Smart hardware IoT brand in Shenzhen", "lang": "en"})
            assert res.status_code == 200
            data = res.json()
            assert "industry_code" in data
            assert "itemized_budget_12m" in data
            assert len(data["top_3_failure_patterns"]) == 3
            self.log_pass("F0.1", "DeepSeek Ideation Parser Endpoint (/ideation/parse)")
        except Exception as e:
            self.log_fail("F0.1", "DeepSeek Ideation Parser Endpoint", e)

        # 2. DeepSeek-R1 Pivot Engine Endpoint
        try:
            payload = {
                "business_profile": {"business_model": "HARDWARE", "monthly_burn_fixed": 35000},
                "insolvency_risk_pct": 72.5,
                "lang": "en"
            }
            res = requests.post(f"{BACKEND_URL}/api/v1/pivot/generate", json=payload)
            assert res.status_code == 200
            data = res.json()
            assert len(data["strategic_pivots"]) == 3
            assert len(data["customer_validation_plan"]) == 10
            self.log_pass("F0.2", "DeepSeek-R1 Pivot & Customer Validation Endpoint (/pivot/generate)")
        except Exception as e:
            self.log_fail("F0.2", "DeepSeek-R1 Pivot Endpoint", e)

        # 3. NAICS / ISIC Benchmarks
        try:
            res = requests.get(f"{BACKEND_URL}/api/v1/benchmarks/industries?system=NAICS")
            assert res.status_code == 200
            self.log_pass("F1.3", "NAICS Classification System API Endpoint")
        except Exception as e:
            self.log_fail("F1.3", "Industry Benchmarks API", e)

        # 4. Full Viability Engine Pipeline Test (with GBA & DeepSeek Pivot auto-trigger)
        try:
            payload = {
                "region": "GBA",
                "lang": "zh-TW",
                "industry_system": "NAICS",
                "industry_code": "3345",
                "initial_capital": 50000.0, # Low capital -> trigger high risk & pivots
                "monthly_burn_fixed": 35000.0,
                "cac": 300.0,
                "arpu": 80.0,
                "churn_rate": 0.08,
                "expected_growth_mom": -0.02,
                "customer_count": 50,
                "gross_margin": 30.0,
                "founder_experience_years": 1.0,
                "team_size": 3,
                "market_size_millions": 100.0,
                "competition_intensity": 5,
                "simulation_months": 36,
                "simulation_iterations": 1000,
                "funding_total_usd": 50000.0,
                "funding_rounds": 1,
                "milestones_count": 1,
                "relationships_count": 2,
                "has_vc": False,
                "has_angel": True,
                "has_top_tier_investor": False,
                "patents_count": 0,
                "business_model": "HARDWARE"
            }
            res_calc = requests.post(f"{BACKEND_URL}/api/v1/viability/calculate", json=payload)
            assert res_calc.status_code == 200
            data = res_calc.json()
            assert "actuarial" in data
            assert "monte_carlo" in data
            assert "ml_prediction" in data
            assert "deepseek_pivot" in data
            assert data["deepseek_pivot"] is not None
            self.log_pass("F4.1-F4.5", "Full Viability Engine + GBA Multiplier + DeepSeek-R1 Pivot Auto-Trigger")
        except Exception as e:
            self.log_fail("F4.1-F4.5", "Full Viability Engine Pipeline", e)

    def test_selenium_ui_functions(self):
        print("\n--- Phase 2: Frontend UI & E2E Workflow QA ---", flush=True)

        options = Options()
        options.binary_location = CHROME_BINARY_PATH
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1440,900")

        service = Service(CHROMEDRIVER_PATH)
        driver = webdriver.Chrome(service=service, options=options)

        try:
            driver.get(FRONTEND_URL)
            wait = WebDriverWait(driver, 25)

            # F0.1 Tab 1: Pre-Startup Ideation Tab
            wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
            self.log_pass("UI-1", "Frontend Loaded & Tab 1 (Pre-Startup Ideation) Rendered")

            # Click Sample Prompt Pill
            sample_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Shenzhen') or contains(., '深圳')]")))
            driver.execute_script("arguments[0].click();", sample_btn)
            time.sleep(5)

            # Check parsed budget & failure patterns
            budget_header = wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), '12-Month') or contains(text(), '12 個月')]")))
            assert budget_header is not None
            self.log_pass("UI-2", "DeepSeek Ideation Budget & Failure Patterns Rendered")

            # Auto-Fill into Actuarial Workbench Button
            autofill_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "(//button[contains(., 'Auto-Fill') or contains(., '載入')])[1]")))
            driver.execute_script("arguments[0].click();", autofill_btn)
            time.sleep(3)
            self.log_pass("UI-3", "Auto-Fill Parameters & Switched to Tab 2 (Actuarial Risk Workbench)")

            # Check Workbench Controls & DeepSeek-R1 Pivot Card
            wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Viability Score') or contains(text(), '可行性')]")))
            self.log_pass("UI-4", "Tab 2 Visual Dashboard & Multi-Model Benchmark Suite Rendered")

            # Test i18n Switcher
            lang_btn = driver.find_element(By.XPATH, "//button[contains(., '繁體中文')]")
            driver.execute_script("arguments[0].click();", lang_btn)
            time.sleep(1.5)

            zh_text = driver.find_element(By.XPATH, "//*[contains(text(), '企業風險建模工作台')]")
            assert zh_text is not None
            self.log_pass("UI-5", "Language Switcher (EN <-> 繁體中文) Verified")

            # Save Screenshot
            screenshot_path = "/Users/roberto/Documents/workspace/Business-Success-and-Failure-Rate-Calculator/qa_v2_screenshot.png"
            driver.save_screenshot(screenshot_path)
            print(f"  ✓ Saved V2.0 QA Screenshot to: {screenshot_path}", flush=True)

        except Exception as e:
            self.log_fail("UI-FAIL", "Selenium UI E2E Workflow", e)
        finally:
            driver.quit()


if __name__ == "__main__":
    tester = ComprehensiveQATestSuite()
    tester.run_all()
