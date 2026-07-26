import numpy as np
from typing import Dict, Any, List, Optional


class MonteCarloEngine:
    def __init__(self, seed: int = 42):
        self.seed = seed

    def simulate(
        self,
        initial_capital: float,
        monthly_burn_fixed: float,
        cac: float = 150.0,
        arpu: float = 85.0,
        churn_rate: float = 0.04,
        expected_growth_mom: float = 0.05,
        customer_count: int = 100,
        revenue_variance_sigma: float = 0.12,
        months: int = 36,
        iterations: int = 10000
    ) -> Dict[str, Any]:
        """
        Executes 10,000 stochastic iterations introducing random variance (sigma)
        to monthly revenue growth, CAC payback, and customer churn over `months`.

        Returns:
        - insolvency_probability_12m
        - insolvency_probability_24m
        - median_runway_months
        - cash_zero_distribution
        """
        np.random.seed(self.seed)

        # Cash balance matrix: shape (iterations, months + 1)
        cash_paths = np.zeros((iterations, months + 1))
        cash_paths[:, 0] = initial_capital

        customers = np.full((iterations, months + 1), fill_value=float(customer_count))
        
        # Track month when cash reaches <= 0 (cash_zero)
        cash_zero_months = np.full(iterations, fill_value=months + 1, dtype=int)

        # Generate stochastic shocks
        growth_shocks = np.random.normal(
            loc=expected_growth_mom,
            scale=revenue_variance_sigma,
            size=(iterations, months)
        )
        churn_shocks = np.random.normal(
            loc=churn_rate,
            scale=max(0.01, churn_rate * 0.25),
            size=(iterations, months)
        )
        cac_payback_shocks = np.random.normal(
            loc=1.0,
            scale=0.10,
            size=(iterations, months)
        )

        for m in range(1, months + 1):
            prev_cash = cash_paths[:, m - 1]
            prev_cust = customers[:, m - 1]
            active_mask = prev_cash > 0

            # Growth in customer base with stochastic churn and growth variance
            g = np.clip(growth_shocks[:, m - 1], -0.40, 0.80)
            c_rate = np.clip(churn_shocks[:, m - 1], 0.005, 0.35)

            new_cust_acquired = np.maximum(0.0, prev_cust * g)
            retained_cust = np.maximum(0.0, prev_cust * (1.0 - c_rate))
            current_cust = retained_cust + new_cust_acquired
            customers[:, m] = current_cust

            # Revenue = customers * ARPU
            monthly_rev = current_cust * arpu

            # Customer Acquisition Costs (CAC) for new customers
            effective_cac = cac * np.maximum(0.7, cac_payback_shocks[:, m - 1])
            total_cac_spend = new_cust_acquired * effective_cac

            # Net Cash Flow = Revenue - (Fixed Burn + CAC Spend)
            net_cash_flow = monthly_rev - (monthly_burn_fixed + total_cac_spend)

            new_cash = prev_cash.copy()
            new_cash[active_mask] = prev_cash[active_mask] + net_cash_flow[active_mask]

            newly_insolvent = active_mask & (new_cash <= 0)
            cash_zero_months[newly_insolvent] = m

            new_cash[new_cash <= 0] = 0.0
            cash_paths[:, m] = new_cash

        # Calculate insolvency probabilities at 12M and 24M
        insolvent_12m = np.sum(cash_paths[:, min(12, months)] <= 0)
        insolvent_24m = np.sum(cash_paths[:, min(24, months)] <= 0)

        insolvency_probability_12m = round(float((insolvent_12m / iterations) * 100.0), 1)
        insolvency_probability_24m = round(float((insolvent_24m / iterations) * 100.0), 1)

        # Cash zero distribution (frequency histogram of month of cash exhaustion)
        zero_distribution = []
        for m in range(1, months + 1):
            count = int(np.sum(cash_zero_months == m))
            zero_distribution.append({
                "month": m,
                "exhausted_count": count,
                "pct_of_total": round((count / iterations) * 100.0, 2)
            })

        # Median runway months across all runs
        insolvent_runs_months = cash_zero_months[cash_zero_months <= months]
        if len(insolvent_runs_months) > 0:
            median_runway_months = float(np.median(cash_zero_months))
            if median_runway_months > months:
                median_runway_months = float(months)
        else:
            median_runway_months = float(months)

        # Percentile envelopes P10, P50, P90
        p10 = np.percentile(cash_paths, 10, axis=0)
        p50 = np.percentile(cash_paths, 50, axis=0)
        p90 = np.percentile(cash_paths, 90, axis=0)
        insolvency_timeline = (np.sum(cash_paths <= 0, axis=0) / iterations) * 100.0

        monthly_timepoints = []
        for m in range(months + 1):
            monthly_timepoints.append({
                "month": m,
                "p10_cash": round(float(p10[m]), 2),
                "p50_cash": round(float(p50[m]), 2),
                "p90_cash": round(float(p90[m]), 2),
                "insolvency_probability_pct": round(float(insolvency_timeline[m]), 1)
            })

        return {
            "simulation_parameters": {
                "initial_capital": initial_capital,
                "monthly_burn_fixed": monthly_burn_fixed,
                "cac": cac,
                "arpu": arpu,
                "churn_rate": churn_rate,
                "expected_growth_mom": expected_growth_mom,
                "customer_count": customer_count,
                "iterations": iterations,
                "months": months
            },
            "insolvency_probability_12m": insolvency_probability_12m,
            "insolvency_probability_24m": insolvency_probability_24m,
            "overall_insolvency_probability_36m": round(float(insolvency_timeline[-1]), 1),
            "median_runway_months": round(median_runway_months, 1),
            "cash_zero_distribution": zero_distribution,
            "monthly_timepoints": monthly_timepoints
        }
