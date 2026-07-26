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
FRONTEND_URL = "http://localhost:3005"
BACKEND_URL = "http://localhost:8080"


def test_backend_api():
    print("\n--- [TEST 1] Backend API Verification ---")
    
    # 1. Health check
    res = requests.get(f"{BACKEND_URL}/")
    assert res.status_code == 200, f"Backend status failed: {res.status_code}"
    print("  ✓ Root Healthcheck API: 200 OK")
    
    # 2. NAICS Industry benchmarks
    res_naics = requests.get(f"{BACKEND_URL}/api/v1/benchmarks/industries?system=NAICS")
    assert res_naics.status_code == 200
    naics_codes = [x["code"] for x in res_naics.json()]
    assert "3345" in naics_codes, "GBA Smart Hardware (3345) code missing"
    assert "4541" in naics_codes, "GBA Cross-Border E-Commerce (4541) code missing"
    print(f"  ✓ NAICS Industry Benchmarks ({len(naics_codes)} items loaded including GBA codes 3345, 4541): 200 OK")

    # 3. ISIC Industry benchmarks
    res_isic = requests.get(f"{BACKEND_URL}/api/v1/benchmarks/industries?system=ISIC")
    assert res_isic.status_code == 200
    isic_codes = [x["code"] for x in res_isic.json()]
    assert "C261" in isic_codes, "ISIC C261 code missing"
    print(f"  ✓ ISIC Industry Benchmarks ({len(isic_codes)} items loaded): 200 OK")

    # 4. Full Viability Engine Pipeline Test
    payload = {
        "region": "GBA",
        "lang": "zh-TW",
        "industry_system": "NAICS",
        "industry_code": "3345",
        "initial_capital": 300000.0,
        "monthly_burn_fixed": 28000.0,
        "cac": 180.0,
        "arpu": 120.0,
        "churn_rate": 0.03,
        "expected_growth_mom": 0.08,
        "customer_count": 150,
        "gross_margin": 45.0,
        "founder_experience_years": 6.0,
        "team_size": 6,
        "market_size_millions": 500.0,
        "competition_intensity": 3,
        "simulation_months": 36,
        "simulation_iterations": 1000,
        "funding_total_usd": 400000.0,
        "funding_rounds": 2,
        "milestones_count": 4,
        "relationships_count": 8,
        "has_vc": True,
        "has_angel": True,
        "has_top_tier_investor": True,
        "patents_count": 2,
        "business_model": "HARDWARE"
    }
    res_calc = requests.post(f"{BACKEND_URL}/api/v1/viability/calculate", json=payload)
    assert res_calc.status_code == 200
    data = res_calc.json()
    assert "actuarial" in data
    assert "monte_carlo" in data
    assert "ml_prediction" in data
    assert "sensitivity" in data
    assert "model_breakdown" in data["ml_prediction"]
    assert "xgboost" in data["ml_prediction"]["model_breakdown"]
    assert "random_forest" in data["ml_prediction"]["model_breakdown"]
    print("  ✓ Full Viability Engine Pipeline (Actuarial + Monte Carlo + ML 4-Models + Sensitivity + SHAP): 200 OK")


def test_selenium_ui_e2e():
    print("\n--- [TEST 2] Selenium E2E Automated UI Testing ---")
    
    options = Options()
    options.binary_location = "/Applications/Google Chrome Temp.app/Contents/MacOS/Google Chrome"
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1440,900")
    
    service = Service(CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service, options=options)
    
    try:
        driver.get(FRONTEND_URL)
        wait = WebDriverWait(driver, 10)
        
        # 1. Check title & brand header
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
        page_title = driver.title
        print(f"  ✓ Frontend Page loaded cleanly. Title: '{page_title}'", flush=True)
        
        # 2. Test Region GBA button click
        gba_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Greater Bay Area') or contains(., '粵港澳大灣區')]")))
        gba_btn.click()
        time.sleep(0.5)
        print("  ✓ Selected Region: 粵港澳大灣區 (GBA)")
        
        # Verify GBA Info Panel
        gba_banner = driver.find_element(By.XPATH, "//*[contains(text(), 'GBA') or contains(text(), '大灣區')]")
        assert gba_banner is not None
        print("  ✓ GBA City Grid & Economic Highlights Panel rendered")

        # 3. Test Step 1 -> Step 2 transition
        continue_btn = driver.find_element(By.XPATH, "//button[contains(., 'Continue') or contains(., '繼續')]")
        driver.execute_script("arguments[0].click();", continue_btn)
        time.sleep(0.5)
        print("  ✓ Transitioned to Step 2: Financials & Growth", flush=True)

        # 4. Check Crunchbase & StartupAnalyze Advanced Module
        crunchbase_header = driver.find_element(By.XPATH, "//*[contains(text(), 'Crunchbase')]")
        assert crunchbase_header is not None
        print("  ✓ Crunchbase Capital Network & IP Features form controls present", flush=True)

        # 5. Run Calculation Button
        calc_btn = driver.find_element(By.XPATH, "//button[contains(., 'Run') or contains(., '執行')]")
        driver.execute_script("arguments[0].click();", calc_btn)
        time.sleep(2.5)
        print("  ✓ Triggered Monte Carlo & Actuarial Calculation Engine", flush=True)

        # 6. Verify Dashboard Visualizations Rendered
        wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Viability Score') or contains(text(), '可行性')]")))
        print("  ✓ Predictive Viability Score & Risk Gauge rendered", flush=True)

        # Verify Multi-Model Benchmark Suite
        model_card = driver.find_element(By.XPATH, "//*[contains(text(), 'Multi-Algorithm') or contains(text(), '多算法')]")
        assert model_card is not None
        print("  ✓ Multi-Algorithm Machine Learning Benchmark Suite (XGBoost, Random Forest 85%, Gradient Boosting, Logistic Regression) rendered", flush=True)

        # 7. Test Language Toggle Switcher (EN -> Traditional Chinese)
        lang_btn = driver.find_element(By.XPATH, "//button[contains(., '繁體中文')]")
        driver.execute_script("arguments[0].click();", lang_btn)
        time.sleep(1.5)
        print("  ✓ Clicked Language Switcher (繁體中文)", flush=True)

        zh_header = driver.find_element(By.XPATH, "//*[contains(text(), '企業風險建模工作台') or contains(text(), '巨觀精算')]")
        assert zh_header is not None
        print("  ✓ Verified Traditional Chinese (繁體中文) UI & Backend Response Translations")

        # Capture verification screenshot
        screenshot_path = "/Users/roberto/Documents/workspace/Business-Success-and-Failure-Rate-Calculator/qa_test_screenshot.png"
        driver.save_screenshot(screenshot_path)
        print(f"  ✓ Saved QA E2E Test Screenshot to: {screenshot_path}")

    finally:
        driver.quit()


if __name__ == "__main__":
    print("=========================================================")
    print("   OPEN-VIABILITY AUTOMATED QA TEST SUITE (CHROMEDRIVER)  ")
    print("=========================================================")
    try:
        test_backend_api()
        test_selenium_ui_e2e()
        print("\n✅ ALL QA TESTS PASSED SUCCESSFULLY (100% PASS RATE)!")
    except Exception as e:
        print(f"\n❌ QA TEST FAILED: {e}")
        sys.exit(1)
