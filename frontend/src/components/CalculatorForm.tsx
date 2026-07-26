import React, { useState } from 'react';
import { BusinessProfile, IndustryOption } from '../lib/types';
import { Language, translations } from '../lib/i18n';
import { Building2, DollarSign, TrendingUp, Users, Globe, Sliders, ArrowRight, ArrowLeft, MapPin, HelpCircle, Info, ExternalLink, Sparkles } from 'lucide-react';
import { mapCustomIndustry } from '../lib/api';

interface CalculatorFormProps {
  profile: BusinessProfile;
  industries: IndustryOption[];
  onChange: (updated: BusinessProfile) => void;
  onCalculate: () => void;
  isCalculating: boolean;
  lang: Language;
}

export const CalculatorForm: React.FC<CalculatorFormProps> = ({
  profile,
  industries,
  onChange,
  onCalculate,
  isCalculating,
  lang
}) => {
  const [activeStep, setActiveStep] = useState<1 | 2>(1);
  const [showIndustryGuide, setShowIndustryGuide] = useState<boolean>(false);
  const [aiQuery, setAiQuery] = useState<string>('');
  const [isMapping, setIsMapping] = useState<boolean>(false);
  const t = translations[lang];

  const handleAiAutoMap = async () => {
    if (!aiQuery.trim()) return;
    setIsMapping(true);
    try {
      const res = await mapCustomIndustry(aiQuery, profile.industry_system);
      if (res && res.industry_code) {
        const ind = industries.find((i) => i.code === res.industry_code);
        onChange({
          ...profile,
          industry_code: res.industry_code,
          gross_margin: ind?.avg_gross_margin || profile.gross_margin
        });
      }
    } catch (err) {
      console.error('AI Mapping error:', err);
    } finally {
      setIsMapping(false);
    }
  };

  const handleChange = (key: keyof BusinessProfile, value: any) => {
    onChange({ ...profile, [key]: value });
  };

  const currentIndustry = industries.find((i) => i.code === profile.industry_code);

  return (
    <div className="bg-slate-900/90 backdrop-blur-md border border-slate-800 rounded-2xl p-6 shadow-2xl space-y-6">
      
      {/* Header & Step Indicator */}
      <div className="flex items-center justify-between border-b border-slate-800 pb-4">
        <div>
          <h2 className="text-lg font-bold text-white flex items-center gap-2">
            <Sliders className="w-5 h-5 text-cyan-400" />
            <span>{t.workbenchTitle}</span>
          </h2>
          <p className="text-xs text-slate-400 mt-0.5">
            {activeStep === 1 ? t.step1Title : t.step2Title}
          </p>
        </div>

        {/* Step Indicator Tabs */}
        <div className="flex bg-slate-950 p-1 rounded-xl border border-slate-800">
          <button
            type="button"
            onClick={() => setActiveStep(1)}
            className={`px-3 py-1.5 text-xs font-semibold rounded-lg transition-all ${
              activeStep === 1
                ? 'bg-cyan-500/20 text-cyan-400 border border-cyan-500/30'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            {t.step1Title}
          </button>
          <button
            type="button"
            onClick={() => setActiveStep(2)}
            className={`px-3 py-1.5 text-xs font-semibold rounded-lg transition-all ${
              activeStep === 2
                ? 'bg-cyan-500/20 text-cyan-400 border border-cyan-500/30'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            {t.step2Title}
          </button>
        </div>
      </div>

      {/* STEP 1: Region & Industry Sector */}
      {activeStep === 1 && (
        <div className="space-y-5 animate-fadeIn">
          
          {/* Region Selector (US, EU, GLOBAL, GBA) */}
          <div className="space-y-2">
            <label className="block text-xs font-semibold text-slate-300 uppercase tracking-wider flex items-center gap-1.5">
              <Globe className="w-4 h-4 text-cyan-400" />
              <span>{t.targetRegion}</span>
            </label>
            <div className="grid grid-cols-2 gap-2">
              <button
                type="button"
                onClick={() => handleChange('region', 'US')}
                className={`py-2 px-3 text-xs font-bold rounded-xl border transition-all text-left ${
                  profile.region === 'US'
                    ? 'bg-blue-600/20 border-blue-500 text-white shadow-lg shadow-blue-500/10'
                    : 'bg-slate-950/60 border-slate-800 text-slate-400 hover:border-slate-700'
                }`}
              >
                <div>🇺🇸 {t.regionUS}</div>
              </button>

              <button
                type="button"
                onClick={() => handleChange('region', 'EU')}
                className={`py-2 px-3 text-xs font-bold rounded-xl border transition-all text-left ${
                  profile.region === 'EU'
                    ? 'bg-blue-600/20 border-blue-500 text-white shadow-lg shadow-blue-500/10'
                    : 'bg-slate-950/60 border-slate-800 text-slate-400 hover:border-slate-700'
                }`}
              >
                <div>🇪🇺 {t.regionEU}</div>
              </button>

              <button
                type="button"
                onClick={() => handleChange('region', 'GLOBAL')}
                className={`py-2 px-3 text-xs font-bold rounded-xl border transition-all text-left ${
                  profile.region === 'GLOBAL'
                    ? 'bg-blue-600/20 border-blue-500 text-white shadow-lg shadow-blue-500/10'
                    : 'bg-slate-950/60 border-slate-800 text-slate-400 hover:border-slate-700'
                }`}
              >
                <div>🌐 {t.regionGlobal}</div>
              </button>

              <button
                type="button"
                onClick={() => handleChange('region', 'GBA')}
                className={`py-2 px-3 text-xs font-bold rounded-xl border transition-all text-left relative overflow-hidden ${
                  profile.region === 'GBA'
                    ? 'bg-gradient-to-r from-red-950/40 via-amber-950/40 to-slate-900 border-amber-500 text-amber-300 shadow-lg shadow-amber-500/10'
                    : 'bg-slate-950/60 border-slate-800 text-slate-400 hover:border-slate-700'
                }`}
              >
                <div className="flex items-center gap-1 font-extrabold text-amber-400">
                  <MapPin className="w-3.5 h-3.5" />
                  <span>{t.regionGBA}</span>
                </div>
              </button>
            </div>

            {profile.region === 'GBA' && (
              <div className="space-y-3">
                {/* GBA Mode Banner */}
                <div className="text-[11px] text-amber-300/90 bg-amber-950/20 p-2.5 rounded-xl border border-amber-500/30">
                  💡 <strong>{lang === 'zh-TW' ? 'GBA 大灣區模式 (粵港澳大灣區)' : 'GBA Region Mode (粵港澳大灣區)'}</strong>:{' '}
                  {lang === 'zh-TW'
                    ? '已套用大灣區供應鏈速度、科技生態系統與區域政策優惠乘數（涵蓋香港、深圳、廣州與澳門）。'
                    : 'Applies regional supply chain speed, tech ecosystem & policy advantage multipliers for HK, Shenzhen, Guangzhou & Macao.'}
                </div>

                {/* GBA City Grid */}
                <div className="grid grid-cols-2 gap-1.5">
                  {[
                    { city: lang === 'zh-TW' ? '香港' : 'Hong Kong', flag: '🇭🇰', role: lang === 'zh-TW' ? '國際金融中心' : "Int'l Finance Hub", color: 'border-red-500/30 bg-red-950/20' },
                    { city: lang === 'zh-TW' ? '深圳' : 'Shenzhen', flag: '🏭', role: lang === 'zh-TW' ? '科技硬體製造' : 'Tech & Hardware Mfg', color: 'border-cyan-500/30 bg-cyan-950/20' },
                    { city: lang === 'zh-TW' ? '廣州' : 'Guangzhou', flag: '🏙️', role: lang === 'zh-TW' ? '貿易與物流樞紐' : 'Trade & Logistics Hub', color: 'border-emerald-500/30 bg-emerald-950/20' },
                    { city: lang === 'zh-TW' ? '澳門' : 'Macao', flag: '🎰', role: lang === 'zh-TW' ? '旅遊與博彩業' : 'Tourism & Gaming', color: 'border-amber-500/30 bg-amber-950/20' },
                    { city: lang === 'zh-TW' ? '東莞' : 'Dongguan', flag: '⚙️', role: lang === 'zh-TW' ? '精密製造業' : 'Precision Manufacturing', color: 'border-slate-500/30 bg-slate-800/40' },
                    { city: lang === 'zh-TW' ? '珠海' : 'Zhuhai', flag: '✈️', role: lang === 'zh-TW' ? '航空與高新科技' : 'Aerospace & HiTech', color: 'border-indigo-500/30 bg-indigo-950/20' },
                  ].map((c) => (
                    <div key={c.city} className={`p-1.5 rounded-lg border text-[10px] ${c.color}`}>
                      <div className="font-bold text-white">{c.flag} {c.city}</div>
                      <div className="text-slate-400">{c.role}</div>
                    </div>
                  ))}
                </div>

                {/* GBA Key Stats */}
                <div className="bg-slate-950/60 rounded-xl border border-slate-800 p-2.5 space-y-1.5">
                  <div className="text-[10px] font-bold text-amber-400 uppercase tracking-wider">
                    {lang === 'zh-TW' ? '大灣區經濟亮點' : 'GBA Economic Highlights'}
                  </div>
                  <div className="grid grid-cols-3 gap-2 text-center">
                    {[
                      { val: '86M+', label: lang === 'zh-TW' ? '人口' : 'Population' },
                      { val: '$1.9T', label: lang === 'zh-TW' ? 'GDP (USD)' : 'GDP (USD)' },
                      { val: '23%', label: lang === 'zh-TW' ? '科技業占比' : 'Tech Sector' },
                    ].map((s) => (
                      <div key={s.label}>
                        <div className="text-sm font-extrabold text-white font-mono">{s.val}</div>
                        <div className="text-[9px] text-slate-400">{s.label}</div>
                      </div>
                    ))}
                  </div>
                </div>

                {/* GBA Key Sectors */}
                <div className="flex flex-wrap gap-1">
                  {(lang === 'zh-TW'
                    ? ['半導體', '新能源汽車', '金融科技', '跨境電商', '人工智能', '生物科技', '航空航天']
                    : ['Semiconductors', 'New Energy Vehicles', 'FinTech', 'Cross-border E-commerce', 'AI & Robotics', 'Biotech', 'Aerospace']
                  ).map((tag) => (
                    <span key={tag} className="px-2 py-0.5 text-[9px] font-semibold rounded-full bg-amber-500/10 text-amber-300 border border-amber-500/20">
                      {tag}
                    </span>
                  ))}
                </div>
              </div>
            )}
          </div>

          {/* Classification System Selector */}
          <div className="space-y-2">
            <label className="block text-xs font-semibold text-slate-300 uppercase tracking-wider">
              {t.classificationStandard}
            </label>
            <div className="grid grid-cols-3 sm:grid-cols-5 gap-1 bg-[#0B0E11] p-1 rounded-xl border border-[#2B313A]">
              {[
                { id: 'NAICS', label: 'NAICS (US)', zh: 'NAICS 美國' },
                { id: 'ISIC', label: 'ISIC (OECD)', zh: 'ISIC 國際' },
                { id: 'HSIC', label: 'HSIC (HK)', zh: '🇭🇰 HSIC 香港' },
                { id: 'CAME', label: 'CAME (Macau)', zh: '🇲🇴 CAME 澳門' },
                { id: 'GB_T4754', label: 'GB/T (China)', zh: '🇨🇳 GB/T 中國' },
              ].map((sys) => (
                <button
                  key={sys.id}
                  type="button"
                  onClick={() => handleChange('industry_system', sys.id as any)}
                  className={`py-1.5 px-1 text-[10px] sm:text-xs font-bold rounded-lg transition-all ${
                    profile.industry_system === sys.id
                      ? 'bg-[#F0B90B] text-slate-950 shadow-md font-extrabold'
                      : 'text-slate-400 hover:text-white'
                  }`}
                >
                  {lang === 'zh-TW' ? sys.zh : sys.label}
                </button>
              ))}
            </div>
          </div>

          {/* Industry Code Select & Guide */}
          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <label className="block text-xs font-semibold text-slate-300 uppercase tracking-wider flex items-center gap-1.5">
                <Building2 className="w-4 h-4 text-indigo-400" />
                <span>{t.industryBenchmark}</span>
              </label>

              <button
                type="button"
                onClick={() => setShowIndustryGuide(!showIndustryGuide)}
                className="text-[11px] text-[#F0B90B] hover:underline flex items-center gap-1 font-bold"
              >
                <HelpCircle className="w-3.5 h-3.5" />
                <span>{lang === 'zh-TW' ? '了解產業代碼指南' : 'Learn About Industry Codes'}</span>
              </button>
            </div>

            <select
              value={profile.industry_code}
              onChange={(e) => {
                const code = e.target.value;
                const ind = industries.find((i) => i.code === code);
                onChange({
                  ...profile,
                  industry_code: code,
                  gross_margin: ind?.avg_gross_margin || profile.gross_margin
                });
              }}
              className="w-full bg-[#0B0E11] border border-[#2B313A] rounded-xl px-4 py-2.5 text-sm text-white focus:outline-none focus:ring-2 focus:ring-[#F0B90B]"
            >
              {industries.map((ind) => {
                const displayName = lang === 'zh-TW' && ind.name_zh ? ind.name_zh : ind.name;
                const displaySector = lang === 'zh-TW' && ind.sector_zh ? ind.sector_zh : ind.sector;
                return (
                  <option key={ind.code} value={ind.code}>
                    [{ind.code}] {displayName} - ({displaySector})
                  </option>
                );
              })}
            </select>

            {/* DeepSeek AI Auto-Mapper Search Bar */}
            <div className="pt-1 flex items-center gap-2">
              <input
                type="text"
                value={aiQuery}
                onChange={(e) => setAiQuery(e.target.value)}
                placeholder={lang === 'zh-TW' ? '輸入自訂業務概念（如：二手物品交易、導師配對）由 AI 智慧映射...' : 'Type custom concept (e.g. tutor matching, second hand exchange) for AI auto-mapping...'}
                className="flex-1 bg-[#0B0E11] border border-[#2B313A] rounded-xl px-3 py-1.5 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-[#F0B90B] font-mono"
              />
              <button
                type="button"
                onClick={handleAiAutoMap}
                disabled={isMapping || !aiQuery.trim()}
                className="px-3 py-1.5 rounded-xl bg-[#F0B90B] hover:bg-[#FCD535] text-slate-950 font-extrabold text-xs flex items-center gap-1 shadow-md disabled:opacity-50 transition-all shrink-0"
              >
                {isMapping ? (
                  <div className="w-3.5 h-3.5 border-2 border-slate-950/30 border-t-slate-950 rounded-full animate-spin" />
                ) : (
                  <Sparkles className="w-3.5 h-3.5 fill-current" />
                )}
                <span>{lang === 'zh-TW' ? 'DeepSeek 映射' : 'AI Auto-Map'}</span>
              </button>
            </div>

            {currentIndustry && (
              <div className="text-xs text-slate-400 bg-slate-950/60 p-3 rounded-xl border border-slate-800 flex flex-wrap gap-x-4 gap-y-1">
                <span>{lang === 'zh-TW' ? '平均毛利率' : 'Avg Margin'}: <strong className="text-cyan-400">{currentIndustry.avg_gross_margin}%</strong></span>
                <span>{lang === 'zh-TW' ? '平均每月支出' : 'Avg Burn'}: <strong className="text-cyan-400">${currentIndustry.avg_monthly_burn.toLocaleString()}/{lang === 'zh-TW' ? '月' : 'mo'}</strong></span>
                <span>{lang === 'zh-TW' ? '種子輪中位數' : 'Median Seed'}: <strong className="text-cyan-400">${currentIndustry.median_seed_capital.toLocaleString()}</strong></span>
              </div>
            )}

            {/* Expandable Industry Code Guide Card */}
            {showIndustryGuide && (
              <div className="bg-[#0B0E11] border border-[#F0B90B]/30 p-4 rounded-xl space-y-3 animate-fadeIn text-xs">
                <div className="flex items-center justify-between border-b border-[#2B313A] pb-2">
                  <div className="font-bold text-[#F0B90B] flex items-center gap-1.5">
                    <Info className="w-4 h-4 text-[#F0B90B]" />
                    <span>{lang === 'zh-TW' ? 'NAICS & ISIC 產業分類代碼權威對照表' : 'NAICS & ISIC Classification System Guide'}</span>
                  </div>
                  <span className="text-[10px] text-slate-400 font-mono">U.S. Census & OECD Standard</span>
                </div>

                <p className="text-slate-300 leading-relaxed text-[11px]">
                  {lang === 'zh-TW'
                    ? '產業分類代碼 (Industry Code) 是全球政府與投資機構用於統計企業存活率、毛利率與破產風險的標準分類系統：'
                    : 'Industry Classification Codes are standard numerical codes used by global governments & VCs to track failure rates, margins, and seed benchmarks:'}
                </p>

                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 text-[11px]">
                  <div className="bg-[#181A20] p-2.5 rounded-lg border border-[#2B313A]">
                    <div className="font-bold text-[#0ECB81]">5415 / 541511</div>
                    <div className="text-slate-300 font-medium">{lang === 'zh-TW' ? 'SaaS 軟體與 AI 應用' : 'SaaS, AI & Custom Software'}</div>
                    <div className="text-[10px] text-slate-400">{lang === 'zh-TW' ? '高毛利 (70-85%)、初期資額 $150k' : 'High Margin (70-85%), $150k Seed'}</div>
                  </div>

                  <div className="bg-[#181A20] p-2.5 rounded-lg border border-[#2B313A]">
                    <div className="font-bold text-[#0ECB81]">3345 / 334515</div>
                    <div className="text-slate-300 font-medium">{lang === 'zh-TW' ? '智能硬體與 IoT 消費電子' : 'Smart Hardware & IoT Devices'}</div>
                    <div className="text-[10px] text-slate-400">{lang === 'zh-TW' ? '開模資本高 ($320k)、供應鏈交期風險' : 'High CapEx ($320k), Tooling Risks'}</div>
                  </div>

                  <div className="bg-[#181A20] p-2.5 rounded-lg border border-[#2B313A]">
                    <div className="font-bold text-[#0ECB81]">4541 / 454111</div>
                    <div className="text-slate-300 font-medium">{lang === 'zh-TW' ? '跨境電商與獨立站零售' : 'Cross-Border E-Commerce'}</div>
                    <div className="text-[10px] text-slate-400">{lang === 'zh-TW' ? '廣告獲客成本高 (CAC $45)、庫存積壓' : 'High CAC ($45), Inventory Lockup'}</div>
                  </div>

                  <div className="bg-[#181A20] p-2.5 rounded-lg border border-[#2B313A]">
                    <div className="font-bold text-[#0ECB81]">6117 / 611710</div>
                    <div className="text-slate-300 font-medium">{lang === 'zh-TW' ? 'EdTech 線上家教與 AI 平台' : 'EdTech & Online Tutor Matching'}</div>
                    <div className="text-[10px] text-slate-400">{lang === 'zh-TW' ? '雙邊網絡效應、考季後季節性流失' : 'Network Effects, Exam Season Churn'}</div>
                  </div>
                </div>

                <div className="flex flex-wrap items-center justify-between pt-2 text-[10px] text-slate-400 border-t border-[#2B313A] gap-2">
                  <div className="font-bold text-white">{lang === 'zh-TW' ? '全球與大灣區官方登記與稅務系統：' : 'Global & Greater Bay Area (GBA) Registries:'}</div>
                  <div className="flex flex-wrap items-center gap-3">
                    <a
                      href="https://www.censtatd.gov.hk/en/page_86.html"
                      target="_blank"
                      rel="noopener noreferrer"
                      className="text-[#F0B90B] hover:underline flex items-center gap-0.5"
                    >
                      <span>🇭🇰 HK HSIC / IRD BR</span>
                      <ExternalLink className="w-3 h-3" />
                    </a>
                    <a
                      href="https://www.dsec.gov.mo/zh-MO/StatisticalDatabase/CAMERev1"
                      target="_blank"
                      rel="noopener noreferrer"
                      className="text-[#F0B90B] hover:underline flex items-center gap-0.5"
                    >
                      <span>🇲🇴 Macao CAME</span>
                      <ExternalLink className="w-3 h-3" />
                    </a>
                    <a
                      href="http://www.gsxt.gov.cn/"
                      target="_blank"
                      rel="noopener noreferrer"
                      className="text-[#F0B90B] hover:underline flex items-center gap-0.5"
                    >
                      <span>🇨🇳 China GB/T 4754</span>
                      <ExternalLink className="w-3 h-3" />
                    </a>
                    <a
                      href="https://www.census.gov/naics/"
                      target="_blank"
                      rel="noopener noreferrer"
                      className="text-[#F0B90B] hover:underline flex items-center gap-0.5"
                    >
                      <span>🇺🇸 US NAICS</span>
                      <ExternalLink className="w-3 h-3" />
                    </a>
                  </div>
                </div>
              </div>
            )}
          </div>

          <button
            type="button"
            onClick={() => setActiveStep(2)}
            className="w-full py-3 rounded-xl bg-slate-800 hover:bg-slate-700 text-white font-bold text-xs flex items-center justify-center space-x-2 transition-all"
          >
            <span>{t.continueToFinancials}</span>
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>
      )}

      {/* STEP 2: Financial Projections */}
      {activeStep === 2 && (
        <div className="space-y-4 animate-fadeIn">
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
            {/* Initial Capital */}
            <div className="space-y-1.5 bg-slate-950/40 p-3 rounded-xl border border-slate-800">
              <div className="flex justify-between items-center text-xs">
                <span className="font-medium text-slate-300">{t.initialCapital}</span>
                <span className="font-mono text-emerald-400 font-bold">${profile.initial_capital.toLocaleString()}</span>
              </div>
              <input
                type="range"
                min="10000"
                max="2000000"
                step="10000"
                value={profile.initial_capital}
                onChange={(e) => handleChange('initial_capital', parseFloat(e.target.value))}
                className="w-full h-1.5 bg-slate-800 rounded-lg appearance-none cursor-pointer accent-emerald-500"
              />
            </div>

            {/* Monthly Burn Fixed */}
            <div className="space-y-1.5 bg-slate-950/40 p-3 rounded-xl border border-slate-800">
              <div className="flex justify-between items-center text-xs">
                <span className="font-medium text-slate-300">{t.monthlyBurnFixed}</span>
                <span className="font-mono text-rose-400 font-bold">${profile.monthly_burn_fixed.toLocaleString()}</span>
              </div>
              <input
                type="range"
                min="2000"
                max="200000"
                step="1000"
                value={profile.monthly_burn_fixed}
                onChange={(e) => handleChange('monthly_burn_fixed', parseFloat(e.target.value))}
                className="w-full h-1.5 bg-slate-800 rounded-lg appearance-none cursor-pointer accent-rose-500"
              />
            </div>

            {/* CAC */}
            <div className="space-y-1 bg-slate-950/40 p-3 rounded-xl border border-slate-800">
              <div className="flex justify-between items-center text-xs">
                <span className="text-slate-300">{t.cac}</span>
                <span className="font-mono text-cyan-400 font-bold">${profile.cac}</span>
              </div>
              <input
                type="number"
                min="0"
                max="5000"
                value={profile.cac}
                onChange={(e) => handleChange('cac', parseFloat(e.target.value) || 0)}
                className="w-full bg-slate-950 border border-slate-800 rounded-lg px-2.5 py-1 text-xs text-white"
              />
            </div>

            {/* ARPU */}
            <div className="space-y-1 bg-slate-950/40 p-3 rounded-xl border border-slate-800">
              <div className="flex justify-between items-center text-xs">
                <span className="text-slate-300">{t.arpu}</span>
                <span className="font-mono text-cyan-400 font-bold">${profile.arpu}</span>
              </div>
              <input
                type="number"
                min="1"
                max="10000"
                value={profile.arpu}
                onChange={(e) => handleChange('arpu', parseFloat(e.target.value) || 1)}
                className="w-full bg-slate-950 border border-slate-800 rounded-lg px-2.5 py-1 text-xs text-white"
              />
            </div>

            {/* Churn Rate */}
            <div className="space-y-1 bg-slate-950/40 p-3 rounded-xl border border-slate-800">
              <div className="flex justify-between items-center text-xs">
                <span className="text-slate-300">{t.churnRate}</span>
                <span className="font-mono text-amber-400 font-bold">{(profile.churn_rate * 100).toFixed(1)}%</span>
              </div>
              <input
                type="range"
                min="0.005"
                max="0.25"
                step="0.005"
                value={profile.churn_rate}
                onChange={(e) => handleChange('churn_rate', parseFloat(e.target.value))}
                className="w-full h-1.5 bg-slate-800 rounded-lg appearance-none cursor-pointer accent-amber-500"
              />
            </div>

            {/* MoM Growth */}
            <div className="space-y-1 bg-slate-950/40 p-3 rounded-xl border border-slate-800">
              <div className="flex justify-between items-center text-xs">
                <span className="text-slate-300">{t.expectedGrowthMoM}</span>
                <span className="font-mono text-emerald-400 font-bold">{(profile.expected_growth_mom * 100).toFixed(1)}%</span>
              </div>
              <input
                type="range"
                min="-0.10"
                max="0.40"
                step="0.01"
                value={profile.expected_growth_mom}
                onChange={(e) => handleChange('expected_growth_mom', parseFloat(e.target.value))}
                className="w-full h-1.5 bg-slate-800 rounded-lg appearance-none cursor-pointer accent-emerald-500"
              />
            </div>
          </div>

          {/* Crunchbase & StartupAnalyze Advanced Module */}
          <div className="bg-slate-950/70 p-4 rounded-xl border border-cyan-500/20 space-y-3">
            <div className="border-b border-slate-800 pb-2 flex justify-between items-center">
              <div>
                <h4 className="text-xs font-bold text-cyan-400 uppercase tracking-wider">
                  {t.crunchbaseTitle}
                </h4>
                <p className="text-[11px] text-slate-400">
                  {t.crunchbaseSubtitle}
                </p>
              </div>
              <span className="text-[9px] bg-cyan-500/10 text-cyan-300 px-2 py-0.5 rounded border border-cyan-500/30 font-mono">
                Crunchbase + StartupAnalyze ML
              </span>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3">
              {/* Total Funding */}
              <div className="space-y-1 bg-slate-900/60 p-2.5 rounded-lg border border-slate-800">
                <div className="flex justify-between text-[11px]">
                  <span className="text-slate-300">{t.fundingTotal}</span>
                  <span className="font-mono text-cyan-400 font-bold">${(profile.funding_total_usd || 0).toLocaleString()}</span>
                </div>
                <input
                  type="number"
                  min="0"
                  max="10000000"
                  step="25000"
                  value={profile.funding_total_usd || 0}
                  onChange={(e) => handleChange('funding_total_usd', parseFloat(e.target.value) || 0)}
                  className="w-full bg-slate-950 border border-slate-800 rounded px-2 py-1 text-xs text-white"
                />
              </div>

              {/* Funding Rounds */}
              <div className="space-y-1 bg-slate-900/60 p-2.5 rounded-lg border border-slate-800">
                <div className="flex justify-between text-[11px]">
                  <span className="text-slate-300">{t.fundingRounds}</span>
                  <span className="font-mono text-cyan-400 font-bold">{profile.funding_rounds || 0}</span>
                </div>
                <input
                  type="number"
                  min="0"
                  max="10"
                  value={profile.funding_rounds || 0}
                  onChange={(e) => handleChange('funding_rounds', parseInt(e.target.value) || 0)}
                  className="w-full bg-slate-950 border border-slate-800 rounded px-2 py-1 text-xs text-white"
                />
              </div>

              {/* Milestones */}
              <div className="space-y-1 bg-slate-900/60 p-2.5 rounded-lg border border-slate-800">
                <div className="flex justify-between text-[11px]">
                  <span className="text-slate-300">{t.milestonesCount}</span>
                  <span className="font-mono text-emerald-400 font-bold">{profile.milestones_count || 0}</span>
                </div>
                <input
                  type="number"
                  min="0"
                  max="20"
                  value={profile.milestones_count || 0}
                  onChange={(e) => handleChange('milestones_count', parseInt(e.target.value) || 0)}
                  className="w-full bg-slate-950 border border-slate-800 rounded px-2 py-1 text-xs text-white"
                />
              </div>

              {/* Executive Network / Relationships */}
              <div className="space-y-1 bg-slate-900/60 p-2.5 rounded-lg border border-slate-800">
                <div className="flex justify-between text-[11px]">
                  <span className="text-slate-300">{t.relationshipsCount}</span>
                  <span className="font-mono text-indigo-400 font-bold">{profile.relationships_count || 0}</span>
                </div>
                <input
                  type="number"
                  min="0"
                  max="50"
                  value={profile.relationships_count || 0}
                  onChange={(e) => handleChange('relationships_count', parseInt(e.target.value) || 0)}
                  className="w-full bg-slate-950 border border-slate-800 rounded px-2 py-1 text-xs text-white"
                />
              </div>

              {/* Patents */}
              <div className="space-y-1 bg-slate-900/60 p-2.5 rounded-lg border border-slate-800">
                <div className="flex justify-between text-[11px]">
                  <span className="text-slate-300">{t.patentsCount}</span>
                  <span className="font-mono text-amber-400 font-bold">{profile.patents_count || 0}</span>
                </div>
                <input
                  type="number"
                  min="0"
                  max="30"
                  value={profile.patents_count || 0}
                  onChange={(e) => handleChange('patents_count', parseInt(e.target.value) || 0)}
                  className="w-full bg-slate-950 border border-slate-800 rounded px-2 py-1 text-xs text-white"
                />
              </div>

              {/* Business Model */}
              <div className="space-y-1 bg-slate-900/60 p-2.5 rounded-lg border border-slate-800">
                <div className="text-[11px] text-slate-300">{t.businessModel}</div>
                <select
                  value={profile.business_model || 'B2B'}
                  onChange={(e) => handleChange('business_model', e.target.value)}
                  className="w-full bg-slate-950 border border-slate-800 rounded px-2 py-1 text-xs text-white"
                >
                  <option value="B2B">B2B SaaS / Enterprise</option>
                  <option value="B2C">B2C Consumer</option>
                  <option value="MARKETPLACE">Two-Sided Marketplace</option>
                  <option value="HARDWARE">Smart Hardware & DeepTech</option>
                </select>
              </div>
            </div>

            {/* Investor Toggles */}
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-2 pt-1">
              <label className="flex items-center space-x-2 bg-slate-900/40 p-2 rounded-lg border border-slate-800 cursor-pointer">
                <input
                  type="checkbox"
                  checked={!!profile.has_vc}
                  onChange={(e) => handleChange('has_vc', e.target.checked)}
                  className="rounded bg-slate-950 border-slate-700 text-cyan-500 focus:ring-0"
                />
                <span className="text-[11px] text-slate-300">{t.vcBacked}</span>
              </label>

              <label className="flex items-center space-x-2 bg-slate-900/40 p-2 rounded-lg border border-slate-800 cursor-pointer">
                <input
                  type="checkbox"
                  checked={!!profile.has_angel}
                  onChange={(e) => handleChange('has_angel', e.target.checked)}
                  className="rounded bg-slate-950 border-slate-700 text-cyan-500 focus:ring-0"
                />
                <span className="text-[11px] text-slate-300">{t.angelBacked}</span>
              </label>

              <label className="flex items-center space-x-2 bg-slate-900/40 p-2 rounded-lg border border-slate-800 cursor-pointer">
                <input
                  type="checkbox"
                  checked={!!profile.has_top_tier_investor}
                  onChange={(e) => handleChange('has_top_tier_investor', e.target.checked)}
                  className="rounded bg-slate-950 border-slate-700 text-cyan-500 focus:ring-0"
                />
                <span className="text-[11px] text-slate-300 font-bold text-amber-300">{t.topTierInvestor}</span>
              </label>
            </div>
          </div>

          <div className="flex gap-2 pt-2">
            <button
              type="button"
              onClick={() => setActiveStep(1)}
              className="px-4 py-3 rounded-xl bg-slate-800 hover:bg-slate-700 text-white font-bold text-xs flex items-center gap-1.5"
            >
              <ArrowLeft className="w-4 h-4" />
              <span>{t.back}</span>
            </button>

            <button
              type="button"
              onClick={onCalculate}
              disabled={isCalculating}
              className="flex-1 py-3.5 rounded-xl bg-gradient-to-r from-cyan-500 via-blue-600 to-indigo-600 hover:from-cyan-400 hover:to-indigo-500 text-white font-bold text-sm shadow-xl shadow-cyan-500/20 transition-all flex items-center justify-center space-x-2 disabled:opacity-50"
            >
              {isCalculating ? (
                <div className="w-5 h-5 border-2 border-white/30 border-t-white rounded-full animate-spin" />
              ) : (
                <span>{t.runCalculation}</span>
              )}
            </button>
          </div>
        </div>
      )}

    </div>
  );
};
