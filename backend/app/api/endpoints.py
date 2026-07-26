from fastapi import APIRouter, HTTPException, Query
from typing import Dict, Any, List
from app.api.schemas import (
    BusinessProfileRequest,
    IdeationParseRequest,
    IdeationParseResponse,
    PivotRequest,
    PivotResponse,
    ActuarialResponse,
    MonteCarloResponse,
    PredictResponse,
    FullViabilityResponse
)
from app.core.actuarial import ActuarialEngine, load_benchmarks
from app.core.monte_carlo import MonteCarloEngine
from app.core.ml_scorer import MLViabilityScorer
from app.core.sensitivity import SensitivityEngine
from app.core.deepseek_parser import DeepSeekParser
from app.core.deepseek_pivot import DeepSeekPivotEngine
from app.core.gba_localization import GBALocalizationEngine

router = APIRouter(prefix="/api/v1", tags=["Viability Engine"])


@router.post("/ideation/parse", response_model=IdeationParseResponse)
def parse_ideation(req: IdeationParseRequest):
    """
    Pre-Startup Ideation Endpoint powered by DeepSeek API.
    Parses plain text business description into NAICS code, itemized launch budget,
    estimated CAC/ARPU/burn, and top 3 historical failure patterns.
    """
    parser = DeepSeekParser()
    result = parser.parse_idea(req.idea_prompt, lang=req.lang or "en")
    return result


@router.post("/ideation/map-industry")
def map_industry(idea_prompt: str = Query(..., description="Business concept"), system: str = Query("NAICS", description="Classification system")):
    """
    DeepSeek AI Intelligent Industry Mapper.
    Dynamically maps any business prompt or concept description to the exact matching benchmark code in the database.
    """
    parser = DeepSeekParser()
    result = parser.map_custom_industry(idea_prompt, system=system)
    return {
        "industry_system": result.get("industry_system"),
        "industry_code": result.get("industry_code"),
        "industry_name": result.get("industry_name")
    }


@router.post("/pivot/generate", response_model=PivotResponse)
def generate_pivots(req: PivotRequest):
    """
    DeepSeek-R1 Pivot & Customer Validation Plan Engine.
    Generates 3 strategic business model pivots and a 10-question PMF validation plan.
    """
    pivot_engine = DeepSeekPivotEngine()
    result = pivot_engine.generate_pivot_and_validation(
        business_profile=req.business_profile,
        insolvency_risk_pct=req.insolvency_risk_pct,
        lang=req.lang or "en"
    )
    return result


@router.get("/benchmarks/industries", response_model=List[Dict[str, Any]])
def get_industries(system: str = Query("NAICS", description="NAICS or ISIC")):
    """Returns all benchmark industries available in NAICS or ISIC."""
    data = load_benchmarks(system)
    result = []
    for code, info in data.items():
        result.append({
            "code": code,
            "name": info.get("name"),
            "name_zh": info.get("name_zh", info.get("name")),
            "sector": info.get("sector"),
            "sector_zh": info.get("sector_zh", info.get("sector")),
            "avg_gross_margin": info.get("avg_gross_margin"),
            "avg_monthly_burn": info.get("avg_monthly_burn"),
            "median_seed_capital": info.get("median_seed_capital")
        })
    return result


@router.get("/benchmarks/survival/{code}")
def get_survival_benchmark(code: str, system: str = Query("NAICS"), region: str = Query("US")):
    """Retrieves baseline survival curve for a specific industry code."""
    actuarial = ActuarialEngine(system=system, region=region)
    meta = actuarial.get_industry_metadata(code)
    curve = actuarial.generate_survival_curve(
        code=code,
        initial_capital=meta.get("median_seed_capital", 150000),
        monthly_burn=meta.get("avg_monthly_burn", 25000),
        monthly_revenue=10000.0,
        gross_margin=meta.get("avg_gross_margin", 50.0),
        founder_experience_years=5.0
    )
    return curve


@router.post("/simulate", response_model=MonteCarloResponse)
def run_simulation(profile: BusinessProfileRequest):
    """Runs a 10,000-iteration Monte Carlo cash flow & insolvency simulation."""
    mc = MonteCarloEngine()
    result = mc.simulate(
        initial_capital=profile.initial_capital,
        monthly_burn_fixed=profile.monthly_burn_fixed,
        cac=profile.cac,
        arpu=profile.arpu,
        churn_rate=profile.churn_rate,
        expected_growth_mom=profile.expected_growth_mom,
        customer_count=profile.customer_count,
        months=profile.simulation_months,
        iterations=profile.simulation_iterations
    )
    return result


@router.post("/predict", response_model=PredictResponse)
def predict_viability(profile: BusinessProfileRequest):
    """Evaluates business profile using 4-algorithm ML Viability Scorer."""
    scorer = MLViabilityScorer()
    actuarial_engine = ActuarialEngine(system=profile.industry_system, region=profile.region)
    meta = actuarial_engine.get_industry_metadata(profile.industry_code)
    surv_5yr = meta.get("yearly_survival_rates", {}).get("5", 46.5)

    monthly_rev = profile.customer_count * profile.arpu
    result = scorer.predict(
        initial_capital=profile.initial_capital,
        monthly_revenue=monthly_rev,
        monthly_burn=profile.monthly_burn_fixed,
        gross_margin=profile.gross_margin,
        founder_experience_years=profile.founder_experience_years,
        team_size=profile.team_size,
        market_size_millions=profile.market_size_millions,
        competition_intensity=profile.competition_intensity,
        fixed_cost_ratio=0.60,
        macro_survival_5yr_pct=surv_5yr,
        lang=profile.lang or "en",
        funding_total_usd=profile.funding_total_usd,
        funding_rounds=profile.funding_rounds,
        milestones_count=profile.milestones_count,
        relationships_count=profile.relationships_count,
        has_vc=profile.has_vc,
        has_angel=profile.has_angel,
        has_top_tier_investor=profile.has_top_tier_investor,
        patents_count=profile.patents_count,
        business_model=profile.business_model
    )
    return result


@router.post("/viability/calculate", response_model=FullViabilityResponse)
def calculate_full_viability(profile: BusinessProfileRequest):
    """
    Full Actuarial & Financial Risk Pipeline:
    1. Actuarial Weibull Curve (with GBA Multiplier)
    2. 10,000 Monte Carlo Simulations
    3. Multi-Algorithm ML Suite (XGBoost, RF 85%, GB, LogReg)
    4. Sensitivity Levers Ranking
    5. DeepSeek-R1 Pivot & Customer Validation Plan (auto-triggered if risk > 60%)
    """
    monthly_rev = profile.customer_count * profile.arpu

    # 1. Actuarial Engine
    actuarial_engine = ActuarialEngine(system=profile.industry_system, region=profile.region)
    actuarial_res = actuarial_engine.generate_survival_curve(
        code=profile.industry_code,
        initial_capital=profile.initial_capital,
        monthly_burn=profile.monthly_burn_fixed,
        monthly_revenue=monthly_rev,
        gross_margin=profile.gross_margin,
        founder_experience_years=profile.founder_experience_years
    )

    # Apply GBA Regional Multiplier if GBA selected
    if profile.region == "GBA":
        gba_engine = GBALocalizationEngine()
        # Adjust custom survival probabilities with 1.08x regional factor
        for pt in actuarial_res.get("curve_points", []):
            gba_adj = gba_engine.apply_gba_multipliers(pt["custom_business"], profile.industry_code)
            pt["custom_business"] = gba_adj["gba_adjusted_survival_pct"]

    # 2. Monte Carlo Engine
    mc_engine = MonteCarloEngine()
    monte_carlo_res = mc_engine.simulate(
        initial_capital=profile.initial_capital,
        monthly_burn_fixed=profile.monthly_burn_fixed,
        cac=profile.cac,
        arpu=profile.arpu,
        churn_rate=profile.churn_rate,
        expected_growth_mom=profile.expected_growth_mom,
        customer_count=profile.customer_count,
        months=profile.simulation_months,
        iterations=profile.simulation_iterations
    )

    # 3. ML Viability Scorer
    ml_engine = MLViabilityScorer()
    meta = actuarial_engine.get_industry_metadata(profile.industry_code)
    surv_5yr = meta.get("yearly_survival_rates", {}).get("5", 46.5)
    ml_res = ml_engine.predict(
        initial_capital=profile.initial_capital,
        monthly_revenue=monthly_rev,
        monthly_burn=profile.monthly_burn_fixed,
        gross_margin=profile.gross_margin,
        founder_experience_years=profile.founder_experience_years,
        team_size=profile.team_size,
        market_size_millions=profile.market_size_millions,
        competition_intensity=profile.competition_intensity,
        fixed_cost_ratio=0.60,
        macro_survival_5yr_pct=surv_5yr,
        lang=profile.lang or "en",
        funding_total_usd=profile.funding_total_usd,
        funding_rounds=profile.funding_rounds,
        milestones_count=profile.milestones_count,
        relationships_count=profile.relationships_count,
        has_vc=profile.has_vc,
        has_angel=profile.has_angel,
        has_top_tier_investor=profile.has_top_tier_investor,
        patents_count=profile.patents_count,
        business_model=profile.business_model
    )

    # 4. Sensitivity Analysis
    sens_engine = SensitivityEngine()
    sens_res = sens_engine.analyze_sensitivity(
        initial_capital=profile.initial_capital,
        monthly_burn_fixed=profile.monthly_burn_fixed,
        cac=profile.cac,
        arpu=profile.arpu,
        churn_rate=profile.churn_rate,
        expected_growth_mom=profile.expected_growth_mom,
        customer_count=profile.customer_count,
        lang=profile.lang or "en"
    )

    # 5. DeepSeek-R1 Pivot & Validation Plan (Triggered if 36M risk > 60%)
    pivot_res = None
    overall_risk = monte_carlo_res.get("overall_insolvency_probability_36m", 0.0)
    if overall_risk > 60.0 or ml_res.get("viability_score", 100.0) < 45.0:
        pivot_engine = DeepSeekPivotEngine()
        pivot_res = pivot_engine.generate_pivot_and_validation(
            business_profile=profile.dict(),
            insolvency_risk_pct=overall_risk,
            lang=profile.lang or "en"
        )

    return {
        "input_profile": profile,
        "actuarial": actuarial_res,
        "monte_carlo": monte_carlo_res,
        "ml_prediction": ml_res,
        "sensitivity": sens_res,
        "deepseek_pivot": pivot_res
    }
