import pytest
from app.core.deepseek_parser import DeepSeekParser
from app.core.deepseek_pivot import DeepSeekPivotEngine
from app.core.gba_localization import GBALocalizationEngine
from app.api.schemas import IdeationParseRequest, PivotRequest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_deepseek_parser_fallback():
    parser = DeepSeekParser(api_key="")
    res = parser.parse_idea("A smart hardware IoT consumer device from Shenzhen", lang="en")
    assert res["industry_code"] == "3345"
    assert res["estimated_initial_capital"] > 0
    assert "itemized_budget_12m" in res
    assert len(res["top_3_failure_patterns"]) == 3


def test_deepseek_parser_zh():
    parser = DeepSeekParser(api_key="")
    res = parser.parse_idea("廣州跨境電商獨立站與服飾外貿平台", lang="zh-TW")
    assert res["industry_code"] == "4541"
    assert "上漲" in res["top_3_failure_patterns"][0]["description"] or "ROAS" in res["top_3_failure_patterns"][0]["pattern"]


def test_gba_localization():
    gba = GBALocalizationEngine()
    adj = gba.apply_gba_multipliers(base_survival_pct=50.0, industry_code="3345", city_code="SZ")
    assert adj["gba_adjusted_survival_pct"] == 56.0 # 50.0 * 1.12
    assert adj["city"] == "Shenzhen (深圳)"


def test_deepseek_pivot_engine():
    pivot_engine = DeepSeekPivotEngine(api_key="")
    res = pivot_engine.generate_pivot_and_validation(
        business_profile={"business_model": "HARDWARE", "monthly_burn_fixed": 35000},
        insolvency_risk_pct=75.0,
        lang="zh-TW"
    )
    assert res["insolvency_risk_pct"] == 75.0
    assert len(res["strategic_pivots"]) == 3
    assert len(res["customer_validation_plan"]) == 10


def test_api_ideation_endpoint():
    res = client.post("/api/v1/ideation/parse", json={"idea_prompt": "B2B SaaS tool for logistics", "lang": "en"})
    assert res.status_code == 200
    data = res.json()
    assert data["industry_code"] == "5415"
    assert "top_3_failure_patterns" in data
