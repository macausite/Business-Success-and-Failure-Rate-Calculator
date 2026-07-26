from typing import Dict, Any, List
from app.core.monte_carlo import MonteCarloEngine


class SensitivityEngine:
    def __init__(self):
        self.mc = MonteCarloEngine(seed=42)

    def analyze_sensitivity(
        self,
        initial_capital: float,
        monthly_burn_fixed: float,
        cac: float = 150.0,
        arpu: float = 85.0,
        churn_rate: float = 0.04,
        expected_growth_mom: float = 0.05,
        customer_count: int = 100,
        lang: str = "en"
    ) -> Dict[str, Any]:
        """
        Calculates sensitivity & lever rankings for user parameter adjustments:
        - "Reduce CAC by 15%"
        - "Increase starting capital by $20,000"
        - "Reduce Churn by 1%"
        - "Increase ARPU by 10%"
        - "Reduce Fixed Burn by 15%"
        
        Outputs ranked mitigation levers with exact survival probability delta.
        """
        # Baseline simulation
        base_res = self.mc.simulate(
            initial_capital=initial_capital,
            monthly_burn_fixed=monthly_burn_fixed,
            cac=cac,
            arpu=arpu,
            churn_rate=churn_rate,
            expected_growth_mom=expected_growth_mom,
            customer_count=customer_count,
            months=36,
            iterations=2000
        )
        base_survival = base_res["overall_insolvency_probability_36m"]
        base_survival_prob = 100.0 - base_survival

        levers = []

        is_zh = (lang == "zh-TW")

        # 1. Reduce CAC by 15%
        res_cac = self.mc.simulate(
            initial_capital=initial_capital,
            monthly_burn_fixed=monthly_burn_fixed,
            cac=cac * 0.85,
            arpu=arpu,
            churn_rate=churn_rate,
            expected_growth_mom=expected_growth_mom,
            customer_count=customer_count,
            months=36,
            iterations=2000
        )
        new_surv_cac = 100.0 - res_cac["overall_insolvency_probability_36m"]
        delta_cac = round(new_surv_cac - base_survival_prob, 1)
        levers.append({
            "lever": "降低客戶獲取成本 (CAC) 15%" if is_zh else "Reduce CAC by 15%",
            "description": f"將 CAC 從 ${cac:.0f} 降至 ${cac * 0.85:.0f}" if is_zh else f"Lower CAC from ${cac:.0f} to ${cac * 0.85:.0f}",
            "survival_probability_gain_pct": delta_cac,
            "new_36m_survival_pct": round(new_surv_cac, 1)
        })

        # 2. Increase starting capital by $20,000 (or +20%)
        cap_increase = max(20000.0, initial_capital * 0.20)
        res_cap = self.mc.simulate(
            initial_capital=initial_capital + cap_increase,
            monthly_burn_fixed=monthly_burn_fixed,
            cac=cac,
            arpu=arpu,
            churn_rate=churn_rate,
            expected_growth_mom=expected_growth_mom,
            customer_count=customer_count,
            months=36,
            iterations=2000
        )
        new_surv_cap = 100.0 - res_cap["overall_insolvency_probability_36m"]
        delta_cap = round(new_surv_cap - base_survival_prob, 1)
        levers.append({
            "lever": f"注入額外儲備資金 ${cap_increase:,.0f}" if is_zh else f"Increase Runway Capital by ${cap_increase:,.0f}",
            "description": f"增加現金緩衝使總資本達到 ${initial_capital + cap_increase:,.0f}" if is_zh else f"Inject additional cash buffer to reach ${initial_capital + cap_increase:,.0f}",
            "survival_probability_gain_pct": delta_cap,
            "new_36m_survival_pct": round(new_surv_cap, 1)
        })

        # 3. Reduce Churn Rate by 1%
        res_churn = self.mc.simulate(
            initial_capital=initial_capital,
            monthly_burn_fixed=monthly_burn_fixed,
            cac=cac,
            arpu=arpu,
            churn_rate=max(0.005, churn_rate - 0.01),
            expected_growth_mom=expected_growth_mom,
            customer_count=customer_count,
            months=36,
            iterations=2000
        )
        new_surv_churn = 100.0 - res_churn["overall_insolvency_probability_36m"]
        delta_churn = round(new_surv_churn - base_survival_prob, 1)
        levers.append({
            "lever": "降低每月客戶流失率 1%" if is_zh else "Reduce Monthly Churn by 1%",
            "description": f"將月流失率從 {churn_rate*100:.1f}% 改善至 {max(0.5, (churn_rate - 0.01)*100):.1f}%" if is_zh else f"Improve customer retention from {churn_rate*100:.1f}% to {max(0.5, (churn_rate - 0.01)*100):.1f}%",
            "survival_probability_gain_pct": delta_churn,
            "new_36m_survival_pct": round(new_surv_churn, 1)
        })

        # 4. Increase ARPU by 10%
        res_arpu = self.mc.simulate(
            initial_capital=initial_capital,
            monthly_burn_fixed=monthly_burn_fixed,
            cac=cac,
            arpu=arpu * 1.10,
            churn_rate=churn_rate,
            expected_growth_mom=expected_growth_mom,
            customer_count=customer_count,
            months=36,
            iterations=2000
        )
        new_surv_arpu = 100.0 - res_arpu["overall_insolvency_probability_36m"]
        delta_arpu = round(new_surv_arpu - base_survival_prob, 1)
        levers.append({
            "lever": "提升用戶平均月收入 (ARPU) 10%" if is_zh else "Increase ARPU by 10%",
            "description": f"將 ARPU 從 ${arpu:.0f} 擴展至 ${arpu * 1.10:.0f}" if is_zh else f"Expand average revenue per user from ${arpu:.0f} to ${arpu * 1.10:.0f}",
            "survival_probability_gain_pct": delta_arpu,
            "new_36m_survival_pct": round(new_surv_arpu, 1)
        })

        # 5. Reduce Fixed Burn by 15%
        res_burn = self.mc.simulate(
            initial_capital=initial_capital,
            monthly_burn_fixed=monthly_burn_fixed * 0.85,
            cac=cac,
            arpu=arpu,
            churn_rate=churn_rate,
            expected_growth_mom=expected_growth_mom,
            customer_count=customer_count,
            months=36,
            iterations=2000
        )
        new_surv_burn = 100.0 - res_burn["overall_insolvency_probability_36m"]
        delta_burn = round(new_surv_burn - base_survival_prob, 1)
        levers.append({
            "lever": "削減每月固定營運支出 15%" if is_zh else "Reduce Fixed Burn by 15%",
            "description": f"將每月固定燒錢包從 ${monthly_burn_fixed:,.0f} 縮減至 ${monthly_burn_fixed * 0.85:,.0f}" if is_zh else f"Trim fixed monthly operating burn from ${monthly_burn_fixed:,.0f} to ${monthly_burn_fixed * 0.85:,.0f}",
            "survival_probability_gain_pct": delta_burn,
            "new_36m_survival_pct": round(new_surv_burn, 1)
        })

        # Sort levers by survival probability gain descending
        levers.sort(key=lambda x: x["survival_probability_gain_pct"], reverse=True)

        return {
            "baseline_survival_probability_36m_pct": round(base_survival_prob, 1),
            "baseline_insolvency_probability_36m_pct": round(base_survival, 1),
            "ranked_mitigation_levers": levers
        }
