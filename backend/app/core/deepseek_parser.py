import os
import re
import json
import httpx
from typing import Dict, Any, List

def _load_env_file():
    for path in [".env", "backend/.env", os.path.join(os.path.dirname(__file__), "..", "..", ".env"), os.path.join(os.path.dirname(__file__), "..", "..", "..", ".env")]:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        os.environ.setdefault(k.strip(), v.strip().strip("'\""))

_load_env_file()

class DeepSeekParser:
    """
    Pre-Startup Ideation Layer powered by DeepSeek API.
    Parses plain-text business descriptions into structured financial estimates,
    NAICS/ISIC benchmarks, itemized 12-month launch budgets with item breakdowns,
    competitive moat matrix, GTM channel mix, and top 3 historical failure patterns.
    Includes strict actuarial reconciliation ensuring Initial Capital Reserves >= Total 12-Month Itemized Budget.
    """

    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("DEEPSEEK_API_KEY", "")
        self.api_url = "https://api.deepseek.com/chat/completions"

    def parse_idea(self, idea_prompt: str, lang: str = "en") -> Dict[str, Any]:
        """
        Parses plain text idea prompt using DeepSeek API or intelligent heuristic fallback,
        then strictly reconciles financial math so initial capital matches total itemized budget.
        """
        prompt_lower = idea_prompt.lower()

        # Regional Location & Classification System Auto-Detection
        detected_region = "US"
        detected_system = "NAICS"
        if any(w in prompt_lower for w in ["macau", "macao", "澳門", "澳门"]):
            detected_region = "GBA"
            detected_system = "CAME"
        elif any(w in prompt_lower for w in ["hong kong", "hk", "香港"]):
            detected_region = "GBA"
            detected_system = "HSIC"
        elif any(w in prompt_lower for w in ["shenzhen", "guangzhou", "china", "gba", "大灣區", "大湾区", "中國", "中国", "深圳", "廣州", "广州"]):
            detected_region = "GBA"
            detected_system = "GB_T4754"
        elif any(w in prompt_lower for w in ["europe", "eu", "uk", "london", "paris", "berlin", "歐洲"]):
            detected_region = "EU"
            detected_system = "ISIC"

        fallback_reason = "DeepSeek API Error / Timeout"
        if self.api_key:
            try:
                res = self._call_deepseek_api(idea_prompt, lang)
                res["engine_status"] = "DEEPSEEK_LIVE"
                res["engine_reason"] = "DeepSeek-R1 Live API Response (HTTP 200 OK)"
                
                # Normalize industry_system strictly to valid 5-system standards
                sys_str = str(res.get("industry_system", "")).upper()
                if "CAME" in sys_str or "MACAU" in sys_str:
                    res["industry_system"] = "CAME"
                    res["region"] = "GBA"
                elif "HSIC" in sys_str or "HONG" in sys_str or "HK" in sys_str:
                    res["industry_system"] = "HSIC"
                    res["region"] = "GBA"
                elif "GB" in sys_str or "CHINA" in sys_str or "CN" in sys_str:
                    res["industry_system"] = "GB_T4754"
                    res["region"] = "GBA"
                elif "ISIC" in sys_str:
                    res["industry_system"] = "ISIC"
                    res["region"] = res.get("region", "EU")
                elif "NAICS" in sys_str:
                    res["industry_system"] = "NAICS"
                    res["region"] = res.get("region", "US")
                else:
                    res["industry_system"] = detected_system
                    res["region"] = detected_region

                res = self._verify_and_remap_industry(res, idea_prompt)
                return self._reconcile_financial_consistency(res)
            except Exception as e:
                err_msg = str(e)
                print(f"[DeepSeekParser Warning] DeepSeek API failed or timed out ({err_msg}). Falling back to actuarial heuristic engine.")
                fallback_reason = f"DeepSeek API Exception: {err_msg[:60]}"
        else:
            fallback_reason = "No DeepSeek API Key configured"

        res = self._heuristic_fallback_parse(idea_prompt, lang, detected_system)
        res["region"] = detected_region
        res["industry_system"] = detected_system
        res["engine_status"] = "HEURISTIC_FALLBACK"
        res["engine_reason"] = f"Actuarial Heuristic Fallback Engine — Reason: {fallback_reason}"
        res = self._verify_and_remap_industry(res, idea_prompt)
        return self._reconcile_financial_consistency(res)

    def _verify_and_remap_industry(self, res: Dict[str, Any], idea_prompt: str) -> Dict[str, Any]:
        """
        Two-pass DeepSeek AI Industry Verifier:
        Pass 1 — If code is missing from benchmarks, ask DeepSeek to map it.
        Pass 2 — Even if the code EXISTS, ask DeepSeek to semantically validate it is
                  actually the correct sector for this specific business description.
                  This prevents wrong-but-valid codes (e.g. Education for a second-hand platform).
        """
        from app.core.actuarial import load_benchmarks

        system = res.get("industry_system", "NAICS").upper()
        benchmarks = load_benchmarks(system)
        if not benchmarks:
            benchmarks = load_benchmarks("NAICS")
            system = "NAICS"
            res["industry_system"] = "NAICS"

        code = str(res.get("industry_code", "")).strip()

        available_options = [
            f"Code: {c} | Sector: {data.get('sector')} | Name: {data.get('name')}"
            for c, data in benchmarks.items()
        ]
        options_text = "\n".join(available_options)

        # --- DeepSeek Semantic Validation (runs for both missing AND existing codes) ---
        if self.api_key:
            try:
                if code in benchmarks:
                    current_name = benchmarks[code].get("name", "")
                    # Use json.dumps to safely escape special chars (&, quotes, etc.) in names
                    safe_code = json.dumps(code)
                    safe_name = json.dumps(current_name)
                    verify_prompt = (
                        f"You are an expert industry classifier for the {system} standard.\n"
                        f"A business was described as: {json.dumps(idea_prompt)}.\n"
                        f"It was classified as Code {code}: {safe_name}.\n"
                        f"Is this classification CORRECT and the BEST match for this specific business?\n"
                        f"If YES, respond with JSON: {{\"is_correct\": true, \"mapped_code\": {safe_code}, \"mapped_name\": {safe_name}}}\n"
                        f"If NO, pick the single BEST code from this list and respond with JSON: {{\"is_correct\": false, \"mapped_code\": \"<code>\", \"mapped_name\": \"<name>\"}}\n"
                        f"Available codes:\n{options_text}"
                    )
                else:
                    verify_prompt = (
                        f"You are an expert industry classification mapper for {system} standards.\n"
                        f"A startup concept was described as: {json.dumps(idea_prompt)}.\n"
                        f"The previously assigned code {json.dumps(code)} does NOT exist in the database.\n"
                        f"Choose the single BEST matching code from the official list below:\n"
                        f"{options_text}\n\n"
                        f"Respond ONLY with valid JSON: {{\"is_correct\": false, \"mapped_code\": \"<exact_code>\", \"mapped_name\": \"<exact_name>\"}}"
                    )

                headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
                map_sys = "You are an industry classification JSON assistant. Always respond with valid JSON containing is_correct (boolean), mapped_code (string), and mapped_name (string)."
                payload = {
                    "model": os.getenv("DEEPSEEK_MODEL", "deepseek-v4-flash"),
                    "messages": [
                        {"role": "system", "content": map_sys},
                        {"role": "user", "content": verify_prompt}
                    ],
                    "response_format": {"type": "json_object"},
                    "temperature": 0.1,
                    "max_tokens": 200
                }
                with httpx.Client(timeout=10.0, trust_env=False) as client:
                    resp = client.post(self.api_url, headers=headers, json=payload)
                    if resp.status_code == 200:
                        parsed = json.loads(resp.json()["choices"][0]["message"]["content"])
                        is_correct = parsed.get("is_correct", True)
                        mapped_code = str(parsed.get("mapped_code", code)).strip()
                        if mapped_code in benchmarks:
                            if not is_correct:
                                print(f"[DeepSeek Verifier] Remapped '{idea_prompt[:40]}': {code} → {mapped_code} ({benchmarks[mapped_code].get('name')})")
                            else:
                                print(f"[DeepSeek Verifier] Confirmed '{idea_prompt[:40]}' → {mapped_code} ✓")
                            res["industry_code"] = mapped_code
                            res["industry_name"] = benchmarks[mapped_code].get("name")
                            return res
                        elif code in benchmarks:
                            # DeepSeek gave an invalid mapped_code, keep the original if it exists
                            res["industry_name"] = benchmarks[code].get("name", res.get("industry_name"))
                            return res
            except Exception as map_err:
                print(f"[DeepSeek Verifier Warning] Semantic verify failed ({map_err}). Using keyword fallback.")

        # --- Smart Keyword Match Fallback (no API key, or API failed) ---
        if code in benchmarks:
            res["industry_name"] = benchmarks[code].get("name", res.get("industry_name"))
            return res

        prompt_lower = idea_prompt.lower()
        best_code = None

        if any(w in prompt_lower for w in ["second hand", "exchange", "used", "c2c", "marketplace", "e-commerce", "retail", "shop", "trading", "二手", "交易", "市集", "電商", "買賣", "平台"]):
            for c in ["4791", "5292"]:
                if c in benchmarks:
                    best_code = c
                    break
        elif any(w in prompt_lower for w in ["tutor", "education", "school", "teaching", "edtech", "補習", "教育", "學生"]):
            for c in ["8500", "8549", "8299", "6117"]:
                if c in benchmarks:
                    best_code = c
                    break
        elif any(w in prompt_lower for w in ["food", "snack", "restaurant", "dining", "cafe", "drink", "魚蛋", "餐飲", "小食"]):
            for c in ["5610", "6210"]:
                if c in benchmarks:
                    best_code = c
                    break

        if not best_code:
            for c, data in benchmarks.items():
                name_lower = data.get("name", "").lower()
                sector_lower = data.get("sector", "").lower()
                if any(w in prompt_lower for w in name_lower.split()) or any(w in prompt_lower for w in sector_lower.split()):
                    best_code = c
                    break

        if not best_code:
            best_code = "4791" if "4791" in benchmarks else list(benchmarks.keys())[0]

        res["industry_code"] = best_code
        res["industry_name"] = benchmarks[best_code].get("name")
        return res

    def map_custom_industry(self, idea_prompt: str, system: str = "NAICS") -> Dict[str, Any]:
        """
        Public method to map any arbitrary idea prompt or custom text directly to an official benchmark code.
        """
        temp_res = {"industry_system": system, "industry_code": "UNMAPPED"}
        return self._verify_and_remap_industry(temp_res, idea_prompt)

    def _reconcile_financial_consistency(self, res: Dict[str, Any]) -> Dict[str, Any]:
        """
        Strict Actuarial Financial Reconciliation:
        1. Ensures each category amount in budget_details_breakdown equals the sum of its sub_items.
        2. Syncs itemized_budget_12m totals with budget_details_breakdown.
        3. Ensures estimated_initial_capital >= total 12-month itemized budget sum.
        """
        itemized_budget = res.get("itemized_budget_12m", {})
        budget_breakdown = res.get("budget_details_breakdown", [])

        # Step 1: Reconcile sub_items sum to category amount in budget_details_breakdown
        if budget_breakdown:
            for cat in budget_breakdown:
                sub_items = cat.get("sub_items", [])
                if sub_items:
                    cat_sub_total = sum(float(sub.get("cost", 0.0)) for sub in sub_items)
                    cat["amount"] = cat_sub_total

        # Step 2: Calculate total 12-month itemized budget sum
        total_budget_sum = 0.0
        if budget_breakdown:
            total_budget_sum = sum(float(cat.get("amount", 0.0)) for cat in budget_breakdown)
        elif itemized_budget:
            total_budget_sum = sum(float(val) for val in itemized_budget.values())

        # Step 3: Ensure estimated_initial_capital is at least total 12-month launch budget
        current_capital = float(res.get("estimated_initial_capital", 0.0))
        if current_capital < total_budget_sum:
            res["estimated_initial_capital"] = total_budget_sum
        elif total_budget_sum > 0 and current_capital > 0:
            # Scale itemized budget proportionally if initial capital was set larger
            pass

        # Step 4: Ensure itemized_budget_12m reflects final reconciled category totals
        if budget_breakdown:
            new_itemized = {}
            for cat in budget_breakdown:
                cat_name = cat.get("category", "").lower().replace("&", "").replace("/", "").replace(" ", "_")
                # Clean key name
                if "payroll" in cat_name:
                    new_itemized["payroll"] = cat["amount"]
                elif "marketing" in cat_name or "acquisition" in cat_name:
                    new_itemized["marketing"] = cat["amount"]
                elif "overhead" in cat_name or "operation" in cat_name:
                    new_itemized["overhead"] = cat["amount"]
                elif "rnd" in cat_name or "r_d" in cat_name or "tech" in cat_name:
                    new_itemized["rnd"] = cat["amount"]
                else:
                    new_itemized[cat_name] = cat["amount"]

            if "inventory" not in new_itemized:
                new_itemized["inventory"] = itemized_budget.get("inventory", 0.0)

            res["itemized_budget_12m"] = new_itemized

        return res

    def _call_deepseek_api(self, idea_prompt: str, lang: str) -> Dict[str, Any]:
        system_prompt = (
            "You are an expert venture capitalist, startup financial analyst, and actuarial risk scientist. "
            "Analyze the given business concept description and extract structured launch metrics in JSON format. "
            "IMPORTANT FINANCIAL CONSTRAINT: The estimated_initial_capital MUST EQUAL OR EXCEED the sum of all items in itemized_budget_12m! "
            "REALISTIC AGENCY BUSINESS MODEL RULE: Differentiate between a tech SaaS product and a traditional service/matching agency. "
            "For non-tech agency, matching service, or local referral brokers (e.g. student and tutor matching agency, nanny matching, maid agency), "
            "DO NOT allocate heavy in-house engineering salaries (Full-Stack Engineers, Frontend Developers) OR expensive software outsourcing ($80k+). "
            "A traditional agency operates primarily via human matching, community managers, WeChat/WhatsApp operations, and low-cost web/WeChat Mini-Program setup ($3k-$10k). "
            "Allocate payroll to Operations Managers, Tutor Recruiters, and Community Leads instead of software engineers. "
            "Respond ONLY with valid JSON containing keys: industry_code, industry_name, industry_system, "
            "estimated_initial_capital, estimated_monthly_burn, estimated_cac, estimated_arpu, estimated_churn_rate, "
            "expected_growth_mom, team_size, market_size_millions, business_model, itemized_budget_12m (dict with "
            "payroll, rnd, marketing, inventory, overhead), budget_details_breakdown (array of objects with category, amount, sub_items: array of objects with item, cost, note), "
            "competitive_moat_matrix (array of 4 objects with dimension, rating, description), "
            "gtm_strategy_mix (array of 3 objects with channel, allocation_pct, payback_months, strategy), and "
            "top_3_failure_patterns (array of 3 objects with pattern, description, frequency)."
        )

        user_content = f"Business Idea Description: '{idea_prompt}'. Target Language: {lang}."

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": os.getenv("DEEPSEEK_MODEL", "deepseek-v4-flash"),
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            "response_format": {"type": "json_object"},
            "temperature": 0.2,
            "max_tokens": 4096
        }

        try:
            response = httpx.post(self.api_url, headers=headers, json=payload, timeout=20.0)
            response.raise_for_status()
        except (httpx.TimeoutException, httpx.HTTPError):
            # Fast retry once with 25s timeout if first attempt encounters a hiccup
            response = httpx.post(self.api_url, headers=headers, json=payload, timeout=25.0)
            response.raise_for_status()

        res_json = response.json()
        choice = res_json["choices"][0]
        content = choice["message"]["content"]
        finish_reason = choice.get("finish_reason", "stop")

        # Warn when the model stopped due to token limit — JSON may be truncated
        if finish_reason == "length":
            print("[DeepSeekParser Warning] finish_reason='length' — response was token-truncated. Attempting JSON repair.")

        # Strip markdown code fences if present
        clean_content = re.sub(r"^```json\s*", "", content, flags=re.MULTILINE)
        clean_content = re.sub(r"^```\s*", "", clean_content, flags=re.MULTILINE).strip()

        # Extract the outermost JSON object
        start_idx = clean_content.find("{")
        end_idx = clean_content.rfind("}")
        if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
            json_str = clean_content[start_idx:end_idx + 1]
            try:
                return json.loads(json_str)
            except json.JSONDecodeError:
                # Attempt best-effort repair for truncated responses
                repaired = self._repair_truncated_json(clean_content[start_idx:])
                if repaired:
                    return repaired

        return json.loads(clean_content)

    def _repair_truncated_json(self, raw: str) -> Dict[str, Any]:
        """
        Best-effort repair for JSON responses that were cut off mid-stream due to token limits.
        Strategy: scan for open structures (strings, arrays, objects) and close them cleanly,
        then attempt to parse the resulting repaired string.
        Returns the parsed dict, or None if repair fails.
        """
        try:
            # Work character by character to find the last safe truncation point
            depth_stack = []  # tracks open { and [
            in_string = False
            escape_next = False
            last_safe_close = 0  # position of the last complete } at depth 0

            for i, ch in enumerate(raw):
                if escape_next:
                    escape_next = False
                    continue
                if ch == "\\" and in_string:
                    escape_next = True
                    continue
                if ch == '"':
                    in_string = not in_string
                    continue
                if in_string:
                    continue
                if ch == "{" or ch == "[":
                    depth_stack.append(ch)
                elif ch == "}" or ch == "]":
                    if depth_stack:
                        depth_stack.pop()
                    if not depth_stack:
                        last_safe_close = i + 1

            # Try 1: slice at the last complete top-level close
            if last_safe_close > 0:
                try:
                    return json.loads(raw[:last_safe_close])
                except json.JSONDecodeError:
                    pass

            # Try 2: close any open structures to create a valid (partial) JSON
            closing = ""
            if in_string:
                closing += '"'
            for ch in reversed(depth_stack):
                closing += "}" if ch == "{" else "]"
            repaired = raw.rstrip().rstrip(",") + closing
            return json.loads(repaired)

        except Exception as e:
            print(f"[DeepSeekParser] JSON repair failed: {e}")
            return None

    def _heuristic_fallback_parse(self, idea_prompt: str, lang: str, detected_system: str = "NAICS") -> Dict[str, Any]:

        prompt_lower = idea_prompt.lower()
        is_zh = lang == "zh-TW" or any("\u4e00" <= c <= "\u9fff" for c in idea_prompt)

        if any(w in prompt_lower for w in ["phone", "mobile", "luxury", "retail", "shop", "store", "studio city", "casino", "mall", "boutique", "手機", "手提電話", "奢侈品", "精品", "零售", "店舖", "專門店", "賭場"]):
            code = "4791"
            name = "Luxury Goods, Mobile Phones & Electronics Retail Boutique" if not is_zh else "綜合度假村奢華精品、高端手機與電子產品專門店"
            burn = 35000.0
            cac = 180.0
            arpu = 450.0
            model = "B2C"
            budget_breakdown = [
                {
                    "category": "Inventory & Stock Acquisition" if not is_zh else "高端手機與精品庫存採購 (Inventory)",
                    "amount": 120000.0,
                    "sub_items": [
                        {"item": "Luxury Limited Edition Phone Stock" if not is_zh else "奢華限量版手機與配件首批庫存", "cost": 80000.0, "note": "High-end flagship device stock" if not is_zh else "高端旗艦機與鍍金配件首期進貨"},
                        {"item": "Display Vault & Secure Storage" if not is_zh else "店面展示櫃與高安全性保險庫", "cost": 40000.0, "note": "Custom luxury display cases" if not is_zh else "防盜玻璃展示櫃與防護設施"}
                    ]
                },
                {
                    "category": "Commercial Lease & Store Design" if not is_zh else " Studio City 店面租金與奢華裝潢 (Lease)",
                    "amount": 90000.0,
                    "sub_items": [
                        {"item": "Studio City Retail Space Lease Deposit" if not is_zh else "新濠影匯 (Studio City) 租金押金與預付", "cost": 60000.0, "note": "3-month commercial security deposit" if not is_zh else "3 個月商場押金與租金"},
                        {"item": "Luxury Store Interior Fit-out" if not is_zh else "旗艦店精品裝潢與品牌燈光設計", "cost": 30000.0, "note": "VIP tasting & lounge area" if not is_zh else "VIP 貴賓候客區與高質感照明"}
                    ]
                },
                {
                    "category": "Payroll & Luxury Sales Staff" if not is_zh else "店長與 VIP 奢華銷售團隊薪資 (Payroll)",
                    "amount": 45000.0,
                    "sub_items": [
                        {"item": "Boutique Store Manager & Concierge" if not is_zh else "資深奢華門市店長與接待主管", "cost": 25000.0, "note": "6 months base salary & commission" if not is_zh else "6 個月底薪與高額銷售獎金"},
                        {"item": "Multilingual Retail Sales Associates" if not is_zh else "多語種 (粵語/普語/英語) 銷售顧問", "cost": 20000.0, "note": "2 associates for VIP tourist service" if not is_zh else "2 名精品顧問專職服務遊客"}
                    ]
                },
                {
                    "category": "Marketing & Tourist Acquisition" if not is_zh else "度假村遊客行銷與貴賓引流 (Marketing)",
                    "amount": 25000.0,
                    "sub_items": [
                        {"item": "Resort Digital Billboard & Airport Ads" if not is_zh else "度假村大型屏幕與機場出入境廣告", "cost": 15000.0, "note": "High net-worth tourist targeting" if not is_zh else "高淨值遊客與商務客流引流"},
                        {"item": "VIP Member Private Experience Events" if not is_zh else "VIP 貴賓私享體驗會與禮贈", "cost": 10000.0, "note": "Luxury launch event invitations" if not is_zh else "新品首發私享酒會與推廣"}
                    ]
                }
            ]
            capital = sum(b["amount"] for b in budget_breakdown) # $280,000.0
            budget = {
                "inventory": 120000.0,
                "overhead": 90000.0,
                "payroll": 45000.0,
                "marketing": 25000.0,
                "rnd": 0.0
            }
            moats = [
                {
                    "dimension": "Studio City Prime Location & VIP Footfall" if not is_zh else "新濠影匯黃金店面與高淨值客流人流",
                    "rating": "STRONG",
                    "description": "Securing exclusive retail placement in high-roller resort corridors ensures footfall of affluent international tourists." if not is_zh else "佔據綜合度假村核心店位，鎖定高淨值博彩與度假遊客。"
                }
            ]
            gtm = [
                {
                    "channel": "Hotel VIP Concierge Partnership" if not is_zh else "酒店 VIP 禮賓部與貴賓會合作轉介紹",
                    "allocation_pct": 50,
                    "payback_months": 1,
                    "strategy": "Partner with luxury resort concierges for high-value guest referrals." if not is_zh else "與五星級酒店禮賓部合作，針對高消費住客提供專車接送與私人品鑑。"
                }
            ]
            fail_patterns = [
                {
                    "pattern": "High Commercial Rent Expense vs Fluctuating Tourist Traffic" if not is_zh else "商場高昂固定租金與客流波動擠壓利潤",
                    "description": "Studio City premium retail lease costs erode margins during off-peak tourist seasons." if not is_zh else "淡季遊客減少時，昂貴的商場固定租金快速消耗營運資金。",
                    "frequency": "44%"
                }
            ]

        elif any(w in prompt_lower for w in ["fish ball", "food", "snack", "restaurant", "catering", "cafe", "dining", "meal", "drink", "tea", "魚蛋", "雞蛋仔", "小食", "餐飲", "小吃", "飲食", "茶餐廳", "快餐", "美食"]):
            code = "5610"
            name = "Food & Beverage, Street Snack Shop & Local Dining" if not is_zh else "香港地道街頭小食店 (魚蛋/雞蛋仔)、茶餐廳與餐飲服務"
            burn = 28000.0
            cac = 25.0
            arpu = 45.0
            model = "B2C"
            budget_breakdown = [
                {
                    "category": "Ingredient Supplies & Stock Acquisition" if not is_zh else "食材 (魚蛋/秘製醬汁/麵粉) 與初購庫存 (Inventory)",
                    "amount": 40000.0,
                    "sub_items": [
                        {"item": "Fish Ball & Secret Curry Sauce Stock" if not is_zh else "優質魚蛋、秘製咖哩醬汁與串燒食材", "cost": 25000.0, "note": "First month ingredient supply" if not is_zh else "首月食材與高消耗醬汁庫存"},
                        {"item": "Eco-Packaging & Beverage Containers" if not is_zh else "環保餐具、紙杯與外帶外賣包材", "cost": 15000.0, "note": "Takeaway cups & bowls" if not is_zh else "外賣盒與環保包材庫存"}
                    ]
                },
                {
                    "category": "Commercial Lease & Kitchen Equipment" if not is_zh else "街頭黃金店面租金押金與生財生鐵生設備 (Lease & Equipment)",
                    "amount": 50000.0,
                    "sub_items": [
                        {"item": "Street-level Retail Space Lease Deposit" if not is_zh else "街頭熱門鋪位租金押金 (2 個月押金)", "cost": 32000.0, "note": "High footfall street corner" if not is_zh else "人流密集街角小鋪"},
                        {"item": "Commercial Deep Fryer & Steamer Equipment" if not is_zh else "商用電熱蒸爐、炸爐與冰櫃設備", "cost": 18000.0, "note": "Kitchen hardware setup" if not is_zh else "生財蒸炸設備與冷凍櫃"}
                    ]
                },
                {
                    "category": "Payroll & Kitchen Staffing" if not is_zh else "小食店門市與廚務人員薪資 (Payroll)",
                    "amount": 20000.0,
                    "sub_items": [
                        {"item": "Front-of-House Counter Staff" if not is_zh else "門市售賣與招呼員工 (2 名)", "cost": 12000.0, "note": "Monthly staffing cost" if not is_zh else "輪班門市人員薪資"},
                        {"item": "Kitchen Prep & Food Handler" if not is_zh else "後廚食材備料與清潔人員", "cost": 8000.0, "note": "Food prep & hygiene support" if not is_zh else "醬汁調配與環境衛生"}
                    ]
                },
                {
                    "category": "Licensing, Marketing & Delivery Setup" if not is_zh else "餐飲牌照、地方宣傳與外賣平台上架 (Marketing & Licensing)",
                    "amount": 10000.0,
                    "sub_items": [
                        {"item": "Food Factory License & Legal Hygiene Compliance" if not is_zh else "食物製造廠牌照 (FEHD) 與消防合規", "cost": 6000.0, "note": "FEHD license application" if not is_zh else "食環署牌照顧問與規費"},
                        {"item": "Keeta / Foodpanda / Deliveroo Setup & Signage" if not is_zh else "外賣平台上架、招牌與街坊宣傳", "cost": 4000.0, "note": "Local promotion & delivery apps" if not is_zh else "外送上架與門店發光招牌"}
                    ]
                }
            ]
            capital = sum(b["amount"] for b in budget_breakdown) # $120,000.0
            budget = {
                "inventory": 40000.0,
                "overhead": 50000.0,
                "payroll": 20000.0,
                "marketing": 10000.0,
                "rnd": 0.0
            }
            moats = [
                {
                    "dimension": "Secret Recipe Curry Sauce & High Footfall Corner" if not is_zh else "獨家秘製咖哩醬汁與黃金街角鋪位",
                    "rating": "STRONG",
                    "description": "Unique proprietary sauce blend drives high daily repeat local purchases." if not is_zh else "獨特調配咖哩醬汁形成口感回頭客壁壘。"
                }
            ]
            gtm = [
                {
                    "channel": "High-Footfall Impulse Retail & Food Delivery Apps" if not is_zh else "街頭即興衝動消費與三大外賣平台引流",
                    "allocation_pct": 60,
                    "payback_months": 1,
                    "strategy": "Capture footfall traffic and list on Keeta/Foodpanda for impulse ordering." if not is_zh else "透過門面現蒸香氣吸引行人即興購買，並輔以外送平台加成。"
                }
            ]
            fail_patterns = [
                {
                    "pattern": "High Commercial Rent Squeezing Gross Margin" if not is_zh else "地鋪高昂租金與原物料漲價擠壓毛利",
                    "description": "Street-level commercial rent eats into unit margins during rain or low footfall days." if not is_zh else "雨天或淡季街頭人流減少時，昂貴固定地租快速耗盡盈餘。",
                    "frequency": "46%"
                }
            ]

        elif any(w in prompt_lower for w in ["tutor", "education", "edtech", "school", "learn", "course", "教輔", "家教", "補習", "教育"]):
            if detected_system in ["CAME", "MACAU", "MO"]:
                code = "8500"
                name = "Macau CAME 8500: Education, Tutoring & EdTech Services" if not is_zh else "澳門 CAME 8500: 教育培訓、補習中心與 AI 智慧教育"
            elif detected_system in ["HSIC", "HK", "HONGKONG"]:
                code = "8549"
                name = "Hong Kong HSIC 8549: Education & EdTech Services" if not is_zh else "香港 HSIC 8549: 教育支援服務、補習中心與 AI 學習系統"
            elif detected_system in ["GB_T4754", "GB", "CN", "CHINA"]:
                code = "8299"
                name = "China GB/T 4754-8299: Education & EdTech Services" if not is_zh else "中國國標 GB/T 4754-8299: 教育輔助服務與 AI 智慧學習平台"
            elif detected_system == "ISIC":
                code = "P854"
                name = "ISIC P854: Other Education & Educational Support Services" if not is_zh else "ISIC P854: 教育與教育支援服務"
            else:
                code = "6117"
                name = "NAICS 6117: Educational Support Services & EdTech Platforms" if not is_zh else "NAICS 6117: 教育支援服務與 EdTech 平台"
            burn = 16000.0
            cac = 65.0
            arpu = 95.0
            model = "MARKETPLACE"
            budget = {
                "payroll": 30000.0,
                "marketing": 15000.0,
                "overhead": 10000.0,
                "rnd": 5000.0,
                "inventory": 0.0
            }
            budget_breakdown = [
                {
                    "category": "Payroll & Staffing" if not is_zh else "薪資與團隊津貼 (Payroll)",
                    "amount": 30000.0,
                    "sub_items": [
                        {"item": "Tutor Matching & Operations Manager" if not is_zh else "家教匹配與社群營運經理", "cost": 18000.0, "note": "Matchmaking & customer success" if not is_zh else "學員導師匹配與微信社群營運"},
                        {"item": "Tutor Verification & Onboarding Lead" if not is_zh else "師資審核與背景調查專員", "cost": 12000.0, "note": "Background checks & onboarding" if not is_zh else "學歷證照審核與進駐服務"}
                    ]
                },
                {
                    "category": "Marketing & Acquisition" if not is_zh else "行銷與雙邊獲客 (Marketing)",
                    "amount": 15000.0,
                    "sub_items": [
                        {"item": "Google Search & Meta Targeted Ads" if not is_zh else "Google 與 FB/IG 家長精準廣告", "cost": 9000.0, "note": "K-12 tutor search keywords" if not is_zh else "家教與升學關鍵字"},
                        {"item": "Parent Community Referral Credits" if not is_zh else "家長社群推薦獎勵抵用金", "cost": 6000.0, "note": "Referral viral program" if not is_zh else "舊生帶新生學費抵扣"}
                    ]
                },
                {
                    "category": "Overhead & Operations" if not is_zh else "營運與合規開支 (Overhead)",
                    "amount": 10000.0,
                    "sub_items": [
                        {"item": "Legal Terms, Privacy & Escrow Gateway" if not is_zh else "法務條款、資安合規與託管金流", "cost": 6000.0, "note": "Stripe/PayPal escrow integration" if not is_zh else "學費託管與金流審查"},
                        {"item": "Domain, Accounting & SaaS Tooling" if not is_zh else "網域、雲端軟體與會計服務", "cost": 4000.0, "note": "Administrative overhead" if not is_zh else "行政營運軟體工具"}
                    ]
                },
                {
                    "category": "R&D & Cloud API Hosting" if not is_zh else "研發與雲端 API 託管 (R&D)",
                    "amount": 5000.0,
                    "sub_items": [
                        {"item": "GCP Cloud Server & Database Hosting" if not is_zh else "GCP 雲端伺服器與資料庫託管", "cost": 3000.0, "note": "PostgreSQL & Vector DB" if not is_zh else "向量資料庫與 API 服務"},
                        {"item": "DeepSeek / LLM API Matching Credits" if not is_zh else "DeepSeek / 大模型匹配 API 點數", "cost": 2000.0, "note": "AI tutor matching algorithm" if not is_zh else "AI 智慧算力與匹配推理"}
                    ]
                }
            ]
            capital = sum(b["amount"] for b in budget_breakdown) # $60,000.0
            moats = [
                {
                    "dimension": "Two-Sided Network Effects" if not is_zh else "雙邊家教與學生網絡效應",
                    "rating": "STRONG",
                    "description": "Liquidity of verified qualified tutors attracts students, driving higher platform matching speed." if not is_zh else "優質師資網絡吸引學生加入，形成雙邊平台流動性壁壘。"
                },
                {
                    "dimension": "AI Knowledge-Graph & Adaptive Learning" if not is_zh else "AI 知識圖譜與自適應學習算法",
                    "rating": "STRONG",
                    "description": "Proprietary AI diagnostic test pinpointing student knowledge gaps increases learning outcome retention." if not is_zh else "AI 弱點診斷演算法精準匹配導師，顯著提升學習成效與續費率。"
                }
            ]
            gtm = [
                {
                    "channel": "SEO & Parent Community Referral Rewards" if not is_zh else "SEO 搜尋行銷與家長社群轉介紹",
                    "allocation_pct": 45,
                    "payback_months": 2,
                    "strategy": "Incentivize existing parents with free session credits upon successful referral." if not is_zh else "提供學費抵用金鼓勵現有家長在社群推薦新學生。"
                }
            ]
            fail_patterns = [
                {
                    "pattern": "High Student Churn After Exam Seasons" if not is_zh else "考季結束後高流失率與季節性波動",
                    "description": "Subscription cancellations spike post-exams, creating volatile seasonal revenue dips." if not is_zh else "大考結束後遭遇大量退訂，導致非考季營收顯著下挫。",
                    "frequency": "41%"
                }
            ]

        else: # Default B2B / Hardware / E-commerce
            code = "5415"
            name = "Computer Systems Design (SaaS & AI Software)" if not is_zh else "電腦系統設計 (SaaS 與 AI 軟體)"
            burn = 18000.0
            cac = 150.0
            arpu = 85.0
            model = "B2B"
            budget = {
                "payroll": 85000.0,
                "rnd": 25000.0,
                "marketing": 25000.0,
                "overhead": 10000.0,
                "inventory": 5000.0
            }
            budget_breakdown = [
                {
                    "category": "Payroll & Engineering" if not is_zh else "工程與團隊薪資 (Payroll)",
                    "amount": 85000.0,
                    "sub_items": [
                        {"item": "Full-Stack Core Engineers" if not is_zh else "全棧核心工程師薪資", "cost": 55000.0, "note": "2 engineers for 6 months" if not is_zh else "2 名工程師 6 個月"},
                        {"item": "Product Design & Architecture" if not is_zh else "產品設計與架構設計", "cost": 30000.0, "note": "UI/UX & system architecture" if not is_zh else "介面設計與系統架構"}
                    ]
                },
                {
                    "category": "R&D & Cloud Infrastructure" if not is_zh else "研發與雲端基建 (R&D)",
                    "amount": 25000.0,
                    "sub_items": [
                        {"item": "Cloud Compute & Model Training" if not is_zh else "雲端運算與 AI 模型訓練", "cost": 15000.0, "note": "GCP/AWS GPU instances" if not is_zh else "雲端 GPU 算力"},
                        {"item": "DevOps & Security Audits" if not is_zh else "DevOps 與資安合規審查", "cost": 10000.0, "note": "SOC2 & SSL infrastructure" if not is_zh else "資安維核與部署"}
                    ]
                },
                {
                    "category": "Marketing & Acquisition" if not is_zh else "行銷與獲客 (Marketing)",
                    "amount": 25000.0,
                    "sub_items": [
                        {"item": "Paid Search & Meta B2B Ads" if not is_zh else "Google 搜尋與 Meta B2B 廣告", "cost": 15000.0, "note": "Targeted decision makers" if not is_zh else "B2B 決策者投放"},
                        {"item": "Trade Shows & Whitepaper Content" if not is_zh else "產業展會與技術白皮書", "cost": 10000.0, "note": "Content marketing & lead gen" if not is_zh else "內容行銷與線索獲取"}
                    ]
                },
                {
                    "category": "Overhead & Operational Expenses" if not is_zh else "行政與營運開支 (Overhead)",
                    "amount": 10000.0,
                    "sub_items": [
                        {"item": "Incorporation, Tax & Legal Setup" if not is_zh else "公司註冊、稅務與法務規劃", "cost": 6000.0, "note": "Corporate legal counsel" if not is_zh else "公司法務顧問"},
                        {"item": "Office & Administration" if not is_zh else "行政辦公與雜項開支", "cost": 4000.0, "note": "SaaS tooling & utilities" if not is_zh else "軟體與辦公支出"}
                    ]
                }
            ]
            capital = sum(b["amount"] for b in budget_breakdown) # $145,000.0
            moats = [
                {
                    "dimension": "High Data Workflow Switching Costs" if not is_zh else "工作流與歷史數據高轉換成本",
                    "rating": "STRONG",
                    "description": "Integrating with customer ERP/CRM databases creates high replacement friction once deployed." if not is_zh else "深度整合客戶核心 ERP/CRM 資料庫，完成部署後防替換性極高。"
                }
            ]
            gtm = [
                {
                    "channel": "Product-Led Self-Serve Freemium" if not is_zh else "PLG 產品驅動免費試用轉換",
                    "allocation_pct": 45,
                    "payback_months": 3,
                    "strategy": "Offer 14-day full feature trial driving bottom-up developer and manager adoption." if not is_zh else "提供 14 天全功能免費試用，由下而上吸引工程師與經理試用。"
                }
            ]
            fail_patterns = [
                {
                    "pattern": "Premature Scaling Before PMF" if not is_zh else "過早規模化與未達 PMF 燒錢",
                    "description": "Hiring sales teams before achieving Product-Market Fit burned capital without repeatable revenue." if not is_zh else "在未驗證產品與市場契合度 (PMF) 前過早擴招銷售團隊。",
                    "frequency": "45%"
                }
            ]

        return {
            "industry_system": "NAICS",
            "industry_code": code,
            "industry_name": name,
            "estimated_initial_capital": capital,
            "estimated_monthly_burn": burn,
            "estimated_cac": cac,
            "estimated_arpu": arpu,
            "estimated_churn_rate": 0.04,
            "expected_growth_mom": 0.05,
            "team_size": 4,
            "market_size_millions": 250.0,
            "business_model": model,
            "itemized_budget_12m": budget,
            "budget_details_breakdown": budget_breakdown,
            "competitive_moat_matrix": moats,
            "gtm_strategy_mix": gtm,
            "top_3_failure_patterns": fail_patterns
        }
