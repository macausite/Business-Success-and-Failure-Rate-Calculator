import os
import json
import httpx
from typing import Dict, Any, List

class DeepSeekPivotEngine:
    """
    Pivot & Customer Validation Engine powered by DeepSeek-R1 Reasoning API.
    Triggers when failure risk > 60% to generate 3 strategic business model pivots
    and a structured 10-question PMF validation interview plan.
    """

    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("DEEPSEEK_API_KEY", "")
        self.api_url = "https://api.deepseek.com/chat/completions"

    def generate_pivot_and_validation(
        self,
        business_profile: Dict[str, Any],
        insolvency_risk_pct: float,
        lang: str = "en"
    ) -> Dict[str, Any]:
        """
        Generates pivots and 10-question validation plan.
        """
        if self.api_key:
            try:
                return self._call_deepseek_r1(business_profile, insolvency_risk_pct, lang)
            except Exception as e:
                print(f"[DeepSeekPivotEngine] API call failed ({e}). Using intelligent fallback engine.", flush=True)

        return self._heuristic_fallback_pivots(business_profile, insolvency_risk_pct, lang)

    def _call_deepseek_r1(self, profile: Dict[str, Any], risk_pct: float, lang: str) -> Dict[str, Any]:
        system_prompt = (
            "You are DeepSeek-R1, an elite startup turnaround strategist and venture partner. "
            "The target business has high failure risk (>60%). Analyze their financial profile and "
            "generate 3 strategic business model pivots and a 10-question customer validation interview plan. "
            "Respond ONLY with valid JSON containing keys: insolvency_risk_pct, strategic_pivots (array of 3 objects "
            "with pivot_title, target_model, rationale, expected_survival_boost_pct), and customer_validation_plan "
            "(array of 10 objects with question_number, category, question, objective)."
        )

        user_content = f"Business Profile: {json.dumps(profile)}. 36M Insolvency Risk: {risk_pct}%. Language: {lang}."

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": os.getenv("DEEPSEEK_REASONER_MODEL", "deepseek-v4-flash"),
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            "response_format": {"type": "json_object"}
        }

        response = httpx.post(self.api_url, headers=headers, json=payload, timeout=30.0)
        response.raise_for_status()
        res_json = response.json()
        content = res_json["choices"][0]["message"]["content"]
        return json.loads(content)

    def _heuristic_fallback_pivots(self, profile: Dict[str, Any], risk_pct: float, lang: str) -> Dict[str, Any]:
        is_zh = lang == "zh-TW" or profile.get("lang") == "zh-TW"

        model = profile.get("business_model", "B2B")
        burn = profile.get("monthly_burn_fixed", 20000.0)

        pivots = [
            {
                "pivot_title": "Shift to B2B Enterprise Licensing" if not is_zh else "轉型為 B2B 企業授權模式",
                "target_model": "B2B SaaS",
                "rationale": "High consumer CAC is draining reserves. Enterprise B2B licensing secures upfront annual contracts ($15k-$50k ACV), stabilizing cash flow." if not is_zh else "高昂的 B2C CAC 正迅速耗盡現金。轉向 B2B 企業授權可獲取預付年度合約 ($1.5萬-$5萬 ACV)，立即改善現金流。",
                "expected_survival_boost_pct": 24.5
            },
            {
                "pivot_title": "Hardware-as-a-Service (HaaS) Recurring Subscription" if not is_zh else "轉型為 HaaS 硬體即服務訂閱制",
                "target_model": "HARDWARE + SAAS",
                "rationale": "Eliminates high upfront hardware price friction by bundling device + cloud analytics into a predictable $99/mo subscription." if not is_zh else "消除高昂一次性硬體門檻，將設備與雲端分析打包為每月 $99 的可預測訂閱費用。",
                "expected_survival_boost_pct": 18.2
            },
            {
                "pivot_title": "Lean White-Label Partner Distribution" if not is_zh else "輕資產貼牌 (White-Label) 渠道合作",
                "target_model": "MARKETPLACE",
                "rationale": "Outsource direct retail marketing costs by supplying core technology to established distributors with existing customer pipelines." if not is_zh else "將核心技術授權予成熟渠道經銷商，免去直接 C 端行銷推廣支出，大幅降低營運燒錢包。",
                "expected_survival_boost_pct": 15.8
            }
        ]

        questions = [
            {
                "question_number": 1,
                "category": "Problem Validation" if not is_zh else "痛點真實性驗證",
                "question": "What is the single most frustrating bottleneck in your current workflow?" if not is_zh else "在您目前的日常工作流程中，最令人沮喪的核心痛點是什麼？",
                "objective": "Verify if the core pain point is active and severe." if not is_zh else "驗證目標客戶是否確實具備急迫且高頻的痛點。"
            },
            {
                "question_number": 2,
                "category": "Problem Validation" if not is_zh else "痛點真實性驗證",
                "question": "How do you currently solve this problem today, and what is your annual budget for it?" if not is_zh else "您目前如何解決此問題？每年為此支付多少預算或替代成本？",
                "objective": "Uncover existing alternative workarounds and price baselines." if not is_zh else "探查替代方案與現有預算基準。"
            },
            {
                "question_number": 3,
                "category": "Willingness-to-Pay" if not is_zh else "付費意願測試",
                "question": "If a solution reduced this hassle by 50%, would you authorize a $100/mo subscription?" if not is_zh else "如果一套新方案能降低 50% 效率損失，您是否願每個月支付 $100 訂閱費？",
                "objective": "Test direct pricing elasticity and purchasing decision authority." if not is_zh else "測試價格彈性與採購決策權限。"
            },
            {
                "question_number": 4,
                "category": "Willingness-to-Pay" if not is_zh else "付費意願測試",
                "question": "What internal procurement approvals or security reviews are required to sign a contract?" if not is_zh else "貴公司簽署一筆新工具採購合約需要經過哪些內部審查與審批流程？",
                "objective": "Map out customer sales cycle and contract lead time." if not is_zh else "梳理採購審批流程與簽約週期。"
            },
            {
                "question_number": 5,
                "category": "Channel Discovery" if not is_zh else "獲客渠道探索",
                "question": "Where do you typically learn about new enterprise software tools or industry hardware?" if not is_zh else "您平時主要透過哪些專業社群、展會或渠道獲取最新產業工具資訊？",
                "objective": "Identify high-conversion organic customer acquisition channels." if not is_zh else "鎖定高轉換率的目標獲客渠道。"
            },
            {
                "question_number": 6,
                "category": "Channel Discovery" if not is_zh else "獲客渠道探索",
                "question": "Who else in your organization needs to buy into this tool before adoption?" if not is_zh else "除了您之外，團隊中還有哪些關鍵利益相關人需要同意才能引進該工具？",
                "objective": "Identify multi-stakeholder buyer personas." if not is_zh else "確認多決策者的買家畫像。"
            },
            {
                "question_number": 7,
                "category": "Product-Market Fit" if not is_zh else "PMF 切入點驗證",
                "question": "What single must-have feature would make this tool non-negotiable for daily operations?" if not is_zh else "產品必須具備哪一個核心功能，才會讓您覺得『每日營運不可或缺』？",
                "objective": "Isolate core MVP feature priority." if not is_zh else "精準定義 MVP 最小可行性產品的核心功能。"
            },
            {
                "question_number": 8,
                "category": "Product-Market Fit" if not is_zh else "PMF 切入點驗證",
                "question": "How would you measure ROI within the first 90 days of using this product?" if not is_zh else "在導入產品的前 90 天內，您會透過哪些量化指標來衡量投資回報 (ROI)？",
                "objective": "Define key success metrics for customer retention." if not is_zh else "定義客戶留存的關鍵成功量化指標。"
            },
            {
                "question_number": 9,
                "category": "Churn Risk" if not is_zh else "流失風險防禦",
                "question": "What would cause you to cancel your subscription after 3 months?" if not is_zh else "使用 3 個月後，什麼情況會導致您決定取消訂閱或要求退款？",
                "objective": "Uncover friction points leading to early churn." if not is_zh else "預先防禦導致早期客戶流失的關鍵地雷。"
            },
            {
                "question_number": 10,
                "category": "Customer Referral" if not is_zh else "推薦與口碑擴散",
                "question": "Can you introduce us to 2 peers in your industry who face this same problem?" if not is_zh else "您是否方便推薦 2 位同樣面臨此痛點的同業朋友進行深度訪談？",
                "objective": "Build organic referral network for validation interviews." if not is_zh else "建立自發性推薦鏈，擴大高質量訪談對象。"
            }
        ]

        return {
            "insolvency_risk_pct": risk_pct,
            "strategic_pivots": pivots,
            "customer_validation_plan": questions
        }
