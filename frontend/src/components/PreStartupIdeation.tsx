import React, { useState } from 'react';
import { Sparkles, DollarSign, AlertTriangle, ArrowRight, CheckCircle2, PieChart, ShieldCheck, Target, Zap, Award, Compass, Layers } from 'lucide-react';
import { Language, translations } from '../lib/i18n';
import { IdeationResult, BusinessProfile } from '../lib/types';
import { parseIdea } from '../lib/api';

interface PreStartupIdeationProps {
  lang: Language;
  onLoadIntoWorkbench: (profileUpdate: Partial<BusinessProfile>) => void;
}

export const PreStartupIdeation: React.FC<PreStartupIdeationProps> = ({ lang, onLoadIntoWorkbench }) => {
  const [prompt, setPrompt] = useState<string>('');
  const [isParsing, setIsParsing] = useState<boolean>(false);
  const [result, setResult] = useState<IdeationResult | null>(null);

  const t = translations[lang];

  const samplePromptsList = [
    {
      label: lang === 'zh-TW' ? '深圳 AI 智能硬體品牌' : 'Shenzhen Smart Hardware IoT',
      text: lang === 'zh-TW' 
        ? '基於深圳的 AI 智能家居硬體品牌，透過跨境電商獨立站與 Amazon 外銷歐美市場...' 
        : 'A smart home IoT consumer device brand based in Shenzhen targeting US/EU cross-border e-commerce...'
    },
    {
      label: lang === 'zh-TW' ? '香港跨境電商獨立站' : 'Hong Kong E-Commerce Platform',
      text: lang === 'zh-TW'
        ? '香港服飾與快時尚跨境電商獨立站，採用柔性供應鏈與 TikTok 社交電商推廣...'
        : 'Hong Kong fashion & apparel cross-border e-commerce store utilizing flexible supply chains and TikTok ads...'
    },
    {
      label: lang === 'zh-TW' ? '廣州 B2B 物流 SaaS 軟體' : 'Guangzhou B2B Logistics SaaS',
      text: lang === 'zh-TW'
        ? '廣州 B2B 供應鏈物流與港口貨代管理 SaaS 軟體，主打中小企業自動化報關與派單...'
        : 'Guangzhou B2B supply chain logistics and freight forwarding SaaS software for SMEs...'
    }
  ];

  const handleParsePrompt = async (textToParse?: string) => {
    const targetText = textToParse || prompt;
    if (!targetText.trim()) return;

    setIsParsing(true);
    try {
      const res = await parseIdea(targetText, lang);
      setResult(res);
    } catch (err) {
      console.error('Failed to parse prompt:', err);
    } finally {
      setIsParsing(false);
    }
  };

  const handleApplyToWorkbench = () => {
    if (!result) return;

    // Strict system normalization to 5 supported standards
    let validSystem: 'NAICS' | 'ISIC' | 'HSIC' | 'CAME' | 'GB_T4754' = 'NAICS';
    const rawSys = (result.industry_system || '').toUpperCase();
    if (rawSys.includes('CAME') || rawSys.includes('MACAU')) validSystem = 'CAME';
    else if (rawSys.includes('HSIC') || rawSys.includes('HONG') || rawSys.includes('HK')) validSystem = 'HSIC';
    else if (rawSys.includes('GB') || rawSys.includes('CHINA') || rawSys.includes('CN')) validSystem = 'GB_T4754';
    else if (rawSys.includes('ISIC')) validSystem = 'ISIC';
    else if (rawSys.includes('NAICS')) validSystem = 'NAICS';
    else if (result.region === 'GBA') validSystem = 'CAME';

    onLoadIntoWorkbench({
      region: result.region || (validSystem === 'CAME' || validSystem === 'HSIC' || validSystem === 'GB_T4754' ? 'GBA' : 'US'),
      industry_system: validSystem,
      industry_code: result.industry_code,
      initial_capital: result.estimated_initial_capital,
      monthly_burn_fixed: result.estimated_monthly_burn,
      cac: result.estimated_cac,
      arpu: result.estimated_arpu,
      churn_rate: result.estimated_churn_rate,
      expected_growth_mom: result.expected_growth_mom,
      team_size: result.team_size,
      market_size_millions: result.market_size_millions,
      business_model: result.business_model
    });
  };

  return (
    <div className="space-y-6 animate-fadeIn">
      {/* Ideation Input Panel - Binance Style */}
      <div className="bg-[#181A20] backdrop-blur-md border border-[#2B313A] rounded-2xl p-6 shadow-2xl space-y-4">
        <div className="flex items-center justify-between border-b border-[#2B313A] pb-3">
          <div>
            <h3 className="text-lg font-bold text-white flex items-center gap-2">
              <Sparkles className="w-5 h-5 text-[#F0B90B] animate-pulse" />
              <span>{t.ideationHeroTitle}</span>
            </h3>
            <p className="text-xs text-slate-400 mt-0.5">
              {t.ideationHeroDesc}
            </p>
          </div>

          <span className="px-2.5 py-1 rounded-full bg-[#F0B90B]/10 text-[#F0B90B] border border-[#F0B90B]/30 text-xs font-mono font-bold">
            DeepSeek Pro Engine
          </span>
        </div>

        {/* Textarea Input */}
        <div className="space-y-2">
          <textarea
            rows={4}
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
            placeholder={t.promptPlaceholder}
            className="w-full bg-[#0B0E11] border border-[#2B313A] rounded-xl p-3.5 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-[#F0B90B] focus:ring-1 focus:ring-[#F0B90B] transition-all resize-none font-mono"
          />

          {/* Sample Prompts */}
          <div className="flex flex-wrap items-center gap-2 pt-1">
            <span className="text-[11px] text-slate-400 font-medium">{t.samplePrompts}</span>
            {samplePromptsList.map((sample, i) => (
              <button
                key={i}
                type="button"
                onClick={() => {
                  setPrompt(sample.text);
                  handleParsePrompt(sample.text);
                }}
                className="text-[10px] bg-[#0B0E11] hover:bg-[#2B313A] text-slate-300 border border-[#2B313A] hover:border-[#F0B90B]/50 px-2.5 py-1 rounded-lg transition-all"
              >
                {sample.label}
              </button>
            ))}
          </div>
        </div>

        {/* Submit Button - Binance Gold */}
        <button
          type="button"
          onClick={() => handleParsePrompt()}
          disabled={isParsing || !prompt.trim()}
          className="w-full py-3.5 rounded-xl bg-[#F0B90B] hover:bg-[#FCD535] text-slate-950 font-extrabold text-sm shadow-xl shadow-[#F0B90B]/20 transition-all flex items-center justify-center space-x-2 disabled:opacity-50"
        >
          {isParsing ? (
            <div className="flex items-center space-x-2">
              <div className="w-4 h-4 border-2 border-slate-950/30 border-t-slate-950 rounded-full animate-spin" />
              <span>{t.parsingBtn}</span>
            </div>
          ) : (
            <div className="flex items-center space-x-2">
              <Zap className="w-4 h-4 text-slate-950 fill-current" />
              <span>{t.parseBtn}</span>
            </div>
          )}
        </button>
      </div>

      {/* Results Display Card - Binance Pro Styling */}
      {result && (
        <div className="bg-[#181A20] backdrop-blur-md border border-[#F0B90B]/30 rounded-2xl p-6 shadow-2xl space-y-6 animate-fadeIn">
          
          {/* Engine Connection & Status Banner */}
          <div className={`p-2.5 rounded-xl border text-xs font-mono flex items-center justify-between gap-2 ${
            result.engine_status === 'DEEPSEEK_LIVE'
              ? 'bg-[#0ECB81]/10 border-[#0ECB81]/30 text-[#0ECB81]'
              : 'bg-[#F0B90B]/10 border-[#F0B90B]/30 text-[#F0B90B]'
          }`}>
            <div className="flex items-center gap-2">
              <span className={`w-2 h-2 rounded-full ${
                result.engine_status === 'DEEPSEEK_LIVE' ? 'bg-[#0ECB81] animate-pulse' : 'bg-[#F0B90B]'
              }`} />
              <strong>{result.engine_status === 'DEEPSEEK_LIVE' ? '🟢 DeepSeek-R1 Live API Connected' : '🟡 Actuarial Heuristic Engine (Fallback Mode)'}</strong>
            </div>
            <span className="text-[11px] opacity-80 truncate">{result.engine_reason || 'Engine Execution Complete'}</span>
          </div>

          {/* Industry Code & Parsed Summary Header */}
          <div className="flex flex-wrap items-center justify-between gap-3 border-b border-[#2B313A] pb-4">
            <div>
              <div className="flex items-center gap-2">
                <span className="px-2.5 py-0.5 text-xs font-mono font-bold bg-[#F0B90B]/20 text-[#F0B90B] border border-[#F0B90B]/30 rounded">
                  {result.industry_system}: {result.industry_code}
                </span>
                <span className="text-base font-bold text-white">{result.industry_name}</span>
              </div>
              <p className="text-xs text-slate-400 mt-1">
                {lang === 'zh-TW' ? 'DeepSeek 自動解析之最佳匹配產業領域與預估營運特徵' : 'DeepSeek AI parsed sector classification and operational benchmarks'}
              </p>
            </div>

            <button
              type="button"
              onClick={handleApplyToWorkbench}
              className="px-4 py-2 rounded-xl bg-[#0ECB81] hover:bg-[#0ECB81]/90 text-slate-950 font-extrabold text-xs flex items-center gap-1.5 shadow-lg shadow-[#0ECB81]/20 transition-all"
            >
              <span>{t.loadWorkbenchBtn}</span>
              <ArrowRight className="w-4 h-4" />
            </button>
          </div>

          {/* Key Metric Highlights Grid - Binance Crypto Metrics */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
            <div className="bg-[#0B0E11] p-3 rounded-xl border border-[#2B313A]">
              <span className="text-[10px] text-slate-400 uppercase tracking-wider">{t.initialCapital}</span>
              <div className="text-base font-bold font-mono text-[#0ECB81] mt-0.5">
                ${result.estimated_initial_capital.toLocaleString()}
              </div>
            </div>

            <div className="bg-[#0B0E11] p-3 rounded-xl border border-[#2B313A]">
              <span className="text-[10px] text-slate-400 uppercase tracking-wider">{t.monthlyBurnFixed}</span>
              <div className="text-base font-bold font-mono text-[#F6465D] mt-0.5">
                ${result.estimated_monthly_burn.toLocaleString()}
              </div>
            </div>

            <div className="bg-[#0B0E11] p-3 rounded-xl border border-[#2B313A]">
              <span className="text-[10px] text-slate-400 uppercase tracking-wider">{t.cac}</span>
              <div className="text-base font-bold font-mono text-[#F0B90B] mt-0.5">
                ${result.estimated_cac}
              </div>
            </div>

            <div className="bg-[#0B0E11] p-3 rounded-xl border border-[#2B313A]">
              <span className="text-[10px] text-slate-400 uppercase tracking-wider">{t.arpu}</span>
              <div className="text-base font-bold font-mono text-[#F0B90B] mt-0.5">
                ${result.estimated_arpu}/mo
              </div>
            </div>
          </div>

          {/* 12-Month Itemized Budget Breakdown Overview */}
          <div className="space-y-3 bg-[#0B0E11]/80 p-4 rounded-xl border border-[#2B313A]">
            <div className="flex items-center justify-between">
              <h4 className="text-xs font-bold text-slate-200 flex items-center gap-1.5">
                <PieChart className="w-4 h-4 text-[#F0B90B]" />
                <span>{t.budgetTitle}</span>
              </h4>

              <span className="px-2.5 py-0.5 text-[11px] font-mono font-bold rounded bg-[#0ECB81]/15 text-[#0ECB81] border border-[#0ECB81]/30">
                {lang === 'zh-TW' ? '12 個月總預算: $' : '12M Budget Total: $'}
                {Object.values(result.itemized_budget_12m).reduce((a, b) => a + b, 0).toLocaleString()}
              </span>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3">
              {Object.entries(result.itemized_budget_12m).map(([itemKey, amount]) => (
                <div key={itemKey} className="bg-[#181A20] p-2.5 rounded-lg border border-[#2B313A] space-y-1">
                  <div className="flex justify-between text-[11px]">
                    <span className="text-slate-300 capitalize">{itemKey.replace(/_/g, ' ')}</span>
                    <span className="font-mono font-bold text-slate-100">${amount.toLocaleString()}</span>
                  </div>
                  <div className="w-full h-1.5 bg-[#0B0E11] rounded-full overflow-hidden">
                    <div
                      className="h-full bg-[#F0B90B] rounded-full"
                      style={{ width: `${Math.min(100, (amount / result.estimated_initial_capital) * 100)}%` }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Detailed Itemized Budget Expenses Sub-Items Breakdown */}
          {result.budget_details_breakdown && result.budget_details_breakdown.length > 0 && (
            <div className="space-y-3 bg-[#0B0E11]/80 p-4 rounded-xl border border-[#0ECB81]/30">
              <h4 className="text-xs font-bold text-[#0ECB81] flex items-center gap-1.5">
                <Layers className="w-4 h-4 text-[#0ECB81]" />
                <span>{t.budgetBreakdownTitle}</span>
              </h4>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                {result.budget_details_breakdown.map((cat, idx) => (
                  <div key={idx} className="bg-[#181A20] p-3.5 rounded-xl border border-[#2B313A] space-y-2">
                    <div className="flex justify-between items-center border-b border-[#2B313A] pb-2">
                      <span className="text-xs font-bold text-white">{cat.category}</span>
                      <span className="text-xs font-bold font-mono text-[#0ECB81]">${cat.amount.toLocaleString()}</span>
                    </div>

                    <div className="space-y-1.5 pt-1">
                      {cat.sub_items.map((sub, sIdx) => (
                        <div key={sIdx} className="flex justify-between items-start text-[11px] bg-[#0B0E11] p-2 rounded-lg border border-[#2B313A]">
                          <div>
                            <div className="font-medium text-slate-200">{sub.item}</div>
                            <div className="text-[10px] text-slate-400">{sub.note}</div>
                          </div>
                          <span className="font-mono font-bold text-[#F0B90B] ml-2">${sub.cost.toLocaleString()}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* DeepSeek Competitive Moat & Defensibility Matrix */}
          {result.competitive_moat_matrix && result.competitive_moat_matrix.length > 0 && (
            <div className="space-y-3 bg-[#0B0E11]/80 p-4 rounded-xl border border-[#F0B90B]/30">
              <h4 className="text-xs font-bold text-[#F0B90B] flex items-center gap-1.5">
                <ShieldCheck className="w-4 h-4 text-[#F0B90B]" />
                <span>{t.moatTitle}</span>
              </h4>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                {result.competitive_moat_matrix.map((moat, idx) => (
                  <div key={idx} className="bg-[#181A20] p-3.5 rounded-xl border border-[#2B313A] space-y-1.5">
                    <div className="flex items-center justify-between">
                      <span className="text-xs font-bold text-white flex items-center gap-1.5">
                        <Award className="w-3.5 h-3.5 text-[#F0B90B]" />
                        <span>{moat.dimension}</span>
                      </span>
                      <span className={`px-2 py-0.5 text-[9px] font-mono font-bold rounded border ${
                        moat.rating === 'STRONG'
                          ? 'bg-[#0ECB81]/15 text-[#0ECB81] border-[#0ECB81]/30'
                          : moat.rating === 'MODERATE'
                          ? 'bg-[#F0B90B]/15 text-[#F0B90B] border-[#F0B90B]/30'
                          : 'bg-amber-500/15 text-amber-400 border-amber-500/30'
                      }`}>
                        {moat.rating}
                      </span>
                    </div>
                    <p className="text-[11px] text-slate-400 leading-relaxed">
                      {moat.description}
                    </p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* DeepSeek Go-To-Market & Acquisition Channel Mix */}
          {result.gtm_strategy_mix && result.gtm_strategy_mix.length > 0 && (
            <div className="space-y-3 bg-[#0B0E11]/80 p-4 rounded-xl border border-blue-500/30">
              <h4 className="text-xs font-bold text-blue-400 flex items-center gap-1.5">
                <Target className="w-4 h-4 text-blue-400" />
                <span>{t.gtmTitle}</span>
              </h4>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
                {result.gtm_strategy_mix.map((gtm, idx) => (
                  <div key={idx} className="bg-[#181A20] p-3.5 rounded-xl border border-[#2B313A] space-y-2">
                    <div className="flex items-center justify-between text-xs font-bold text-white">
                      <span>{gtm.channel}</span>
                    </div>
                    <div className="flex items-center justify-between text-[10px] text-slate-400">
                      <span>{t.allocationLabel}: <strong className="text-[#F0B90B] font-mono">{gtm.allocation_pct}%</strong></span>
                      <span>{t.paybackLabel}: <strong className="text-[#0ECB81] font-mono">{gtm.payback_months} mo</strong></span>
                    </div>
                    <p className="text-[11px] text-slate-400 leading-relaxed">
                      {gtm.strategy}
                    </p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Top 3 Historical Failure Patterns - Binance Red Alert */}
          <div className="space-y-3 bg-[#F6465D]/10 p-4 rounded-xl border border-[#F6465D]/30">
            <h4 className="text-xs font-bold text-[#F6465D] flex items-center gap-1.5">
              <AlertTriangle className="w-4 h-4 text-[#F6465D]" />
              <span>{t.failurePatternTitle}</span>
            </h4>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
              {result.top_3_failure_patterns.map((item, idx) => (
                <div key={idx} className="bg-[#0B0E11] p-3.5 rounded-xl border border-[#2B313A] space-y-2">
                  <div className="flex justify-between items-start">
                    <h5 className="text-xs font-bold text-[#F6465D]">{item.pattern}</h5>
                    <span className="px-2 py-0.5 text-[9px] font-mono font-bold rounded bg-[#F6465D]/20 text-[#F6465D] border border-[#F6465D]/30">
                      {item.frequency}
                    </span>
                  </div>
                  <p className="text-[11px] text-slate-400 leading-relaxed">
                    {item.description}
                  </p>
                </div>
              ))}
            </div>
          </div>

          {/* Prominent Bottom Action Banner - Transfer to Actuarial Risk Workbench */}
          <div className="bg-gradient-to-r from-[#0ECB81]/20 via-[#181A20] to-[#F0B90B]/20 p-4 rounded-xl border border-[#0ECB81]/40 flex flex-col sm:flex-row items-center justify-between gap-3 shadow-xl">
            <div className="space-y-0.5">
              <div className="text-sm font-extrabold text-white flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-[#0ECB81]" />
                <span>{lang === 'zh-TW' ? '準備好將 AI 解析數據帶入精算分析？' : 'Ready to analyze actuarial survival risk with these AI numbers?'}</span>
              </div>
              <p className="text-xs text-slate-300">
                {lang === 'zh-TW' 
                  ? '一鍵帶入資金 ($' + result.estimated_initial_capital.toLocaleString() + ')、燒錢率 ($' + result.estimated_monthly_burn.toLocaleString() + ') 與 CAC/ARPU 進行 Weibull 存活曲線與蒙地卡羅模擬。' 
                  : 'Instantly transfer Capital ($' + result.estimated_initial_capital.toLocaleString() + '), Burn ($' + result.estimated_monthly_burn.toLocaleString() + '), & CAC/ARPU into the Weibull actuarial simulator.'}
              </p>
            </div>

            <button
              type="button"
              onClick={handleApplyToWorkbench}
              className="w-full sm:w-auto px-5 py-3 rounded-xl bg-[#0ECB81] hover:bg-[#0ECB81]/90 text-slate-950 font-extrabold text-xs sm:text-sm flex items-center justify-center gap-2 shadow-lg shadow-[#0ECB81]/20 transition-all shrink-0 active:scale-95"
            >
              <span>{t.loadWorkbenchBtn}</span>
              <ArrowRight className="w-4 h-4 stroke-[2.5]" />
            </button>
          </div>

        </div>
      )}
    </div>
  );
};
