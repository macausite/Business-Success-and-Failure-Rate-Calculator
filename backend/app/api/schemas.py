from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional


class BusinessProfileRequest(BaseModel):
    region: str = Field(default="US", description="Region: US, EU/OECD, GLOBAL, or GBA (Greater Bay Area)")
    lang: Optional[str] = Field(default="en", description="Language: en or zh-TW")
    industry_system: str = Field(default="NAICS", description="Classification system: NAICS or ISIC")
    industry_code: str = Field(default="5415", description="Industry sector code e.g. 5415 or J620")
    initial_capital: float = Field(default=150000.0, ge=0.0, description="Starting cash reserves ($)")
    monthly_burn_fixed: float = Field(default=18000.0, ge=0.0, description="Fixed monthly operating burn ($)")
    cac: float = Field(default=150.0, ge=0.0, description="Customer Acquisition Cost ($)")
    arpu: float = Field(default=85.0, ge=0.0, description="Average Revenue Per User ($/mo)")
    churn_rate: float = Field(default=0.04, ge=0.0, le=0.50, description="Monthly churn rate (0.04 = 4%)")
    expected_growth_mom: float = Field(default=0.05, description="Expected MoM customer growth rate")
    customer_count: int = Field(default=100, ge=0, description="Current active customer count")
    gross_margin: float = Field(default=70.0, ge=0.0, le=100.0, description="Gross profit margin %")
    founder_experience_years: float = Field(default=5.0, ge=0.0, description="Founder domain experience in years")
    team_size: int = Field(default=4, ge=1, description="Number of team members")
    market_size_millions: float = Field(default=250.0, ge=1.0, description="Total Addressable Market in $M")
    competition_intensity: int = Field(default=3, ge=1, le=5, description="1 (Low) to 5 (Critical)")
    simulation_months: int = Field(default=36, ge=12, le=60, description="Monte Carlo timeframe in months")
    simulation_iterations: int = Field(default=10000, ge=500, le=10000, description="Number of simulation runs")
    
    # Crunchbase ML Features (RyanFabrick, sumitjhaleriya)
    funding_total_usd: float = Field(default=250000.0, ge=0.0, description="Total Crunchbase funding raised ($)")
    funding_rounds: int = Field(default=2, ge=0, description="Number of funding rounds completed")
    milestones_count: int = Field(default=3, ge=0, description="Key milestones achieved")
    relationships_count: int = Field(default=5, ge=0, description="Advisors & executive network count")
    has_vc: bool = Field(default=True, description="Venture Capital backed")
    has_angel: bool = Field(default=True, description="Angel Investor backed")
    has_top_tier_investor: bool = Field(default=False, description="Backed by Top 500 VC or Tier 1 Accelerator")
    
    # StartupAnalyze Features (RobertArustamyan)
    patents_count: int = Field(default=1, ge=0, description="Patents & IP assets owned")
    business_model: str = Field(default="B2B", description="Business model: B2B, B2C, MARKETPLACE, HARDWARE")


class IdeationParseRequest(BaseModel):
    idea_prompt: str = Field(..., description="Plain-text startup idea description")
    lang: Optional[str] = Field(default="en", description="Target response language: en or zh-TW")


class IdeationParseResponse(BaseModel):
    region: Optional[str] = "US"
    engine_status: Optional[str] = "DEEPSEEK_LIVE"
    engine_reason: Optional[str] = "DeepSeek-R1 Live API"
    industry_system: str
    industry_code: str
    industry_name: str
    estimated_initial_capital: float
    estimated_monthly_burn: float
    estimated_cac: float
    estimated_arpu: float
    estimated_churn_rate: float
    expected_growth_mom: float
    team_size: int
    market_size_millions: float
    business_model: str
    itemized_budget_12m: Dict[str, float]
    budget_details_breakdown: Optional[List[Dict[str, Any]]] = None
    competitive_moat_matrix: Optional[List[Dict[str, Any]]] = None
    gtm_strategy_mix: Optional[List[Dict[str, Any]]] = None
    top_3_failure_patterns: List[Dict[str, Any]]


class PivotRequest(BaseModel):
    business_profile: Dict[str, Any]
    insolvency_risk_pct: float
    lang: Optional[str] = Field(default="en")


class PivotResponse(BaseModel):
    insolvency_risk_pct: float
    strategic_pivots: List[Dict[str, Any]]
    customer_validation_plan: List[Dict[str, Any]]


class ActuarialResponse(BaseModel):
    region: str
    industry_system: str
    industry_code: str
    industry_name: str
    name_zh: Optional[str] = None
    sector: str
    sector_zh: Optional[str] = None
    weibull_parameters: Dict[str, Any]
    curve_points: List[Dict[str, Any]]
    yearly_comparison: List[Dict[str, Any]]


class MonteCarloResponse(BaseModel):
    simulation_parameters: Dict[str, Any]
    insolvency_probability_12m: float
    insolvency_probability_24m: float
    overall_insolvency_probability_36m: float
    median_runway_months: float
    cash_zero_distribution: List[Dict[str, Any]]
    monthly_timepoints: List[Dict[str, Any]]


class PredictResponse(BaseModel):
    viability_score: float
    risk_tier: str
    risk_badge: str
    relative_odds_ratio: float
    key_metrics: Dict[str, Any]
    positive_drivers: List[Dict[str, Any]]
    risk_drivers: List[Dict[str, Any]]
    model_breakdown: Optional[Dict[str, Any]] = None


class SensitivityResponse(BaseModel):
    baseline_survival_probability_36m_pct: float
    baseline_insolvency_probability_36m_pct: float
    ranked_mitigation_levers: List[Dict[str, Any]]


class FullViabilityResponse(BaseModel):
    input_profile: BusinessProfileRequest
    actuarial: ActuarialResponse
    monte_carlo: MonteCarloResponse
    ml_prediction: PredictResponse
    sensitivity: SensitivityResponse
    deepseek_pivot: Optional[PivotResponse] = None
