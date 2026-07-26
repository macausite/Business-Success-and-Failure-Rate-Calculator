'use client';

import React, { useState, useEffect } from 'react';
import { Header } from '../components/Header';
import { PreStartupIdeation } from '../components/PreStartupIdeation';
import { CalculatorForm } from '../components/CalculatorForm';
import { ViabilityGauge } from '../components/ViabilityGauge';
import { ModelComparisonCard } from '../components/ModelComparisonCard';
import { DeepSeekPivotCard } from '../components/DeepSeekPivotCard';
import { SurvivalCurveChart } from '../components/SurvivalCurveChart';
import { MonteCarloChart } from '../components/MonteCarloChart';
import { SensitivitySliders } from '../components/SensitivitySliders';
import { RiskBreakdown } from '../components/RiskBreakdown';
import { AdvisoryCards } from '../components/AdvisoryCards';
import { DEFAULT_PROFILE, fetchIndustries, calculateViability } from '../lib/api';
import { BusinessProfile, FullViabilityResponse, IndustryOption } from '../lib/types';
import { Language, translations } from '../lib/i18n';
import { Sparkles, TrendingUp } from 'lucide-react';

export default function Home() {
  const [lang, setLang] = useState<Language>('en');
  const [activeTab, setActiveTab] = useState<'ideation' | 'calculator'>('ideation');
  const [profile, setProfile] = useState<BusinessProfile>(DEFAULT_PROFILE);
  const [industries, setIndustries] = useState<IndustryOption[]>([]);
  const [result, setResult] = useState<FullViabilityResponse | null>(null);
  const [isCalculating, setIsCalculating] = useState<boolean>(false);

  const t = translations[lang];

  // Load industry benchmarks on mount or system change
  useEffect(() => {
    async function loadData() {
      const data = await fetchIndustries(profile.industry_system);
      setIndustries(data);
    }
    loadData();
  }, [profile.industry_system]);

  // Initial calculation on mount
  useEffect(() => {
    handleRunCalculation();
  }, []);

  const handleRunCalculation = async (activeLang?: Language, customProfile?: BusinessProfile) => {
    setIsCalculating(true);
    const targetLang = activeLang || lang;
    const targetProfile = customProfile || profile;
    try {
      const res = await calculateViability({ ...targetProfile, lang: targetLang });
      setResult(res);
    } catch (err: any) {
      console.error('Calculation error:', err);
    } finally {
      setIsCalculating(false);
    }
  };

  const handleLoadIdeationIntoWorkbench = async (profileUpdate: Partial<BusinessProfile>) => {
    // 1. Strict System & Region Normalization
    let validSystem: 'NAICS' | 'ISIC' | 'HSIC' | 'CAME' | 'GB_T4754' = 'NAICS';
    const rawSys = (profileUpdate.industry_system || profile.industry_system || '').toUpperCase();
    if (rawSys.includes('CAME') || rawSys.includes('MACAU')) validSystem = 'CAME';
    else if (rawSys.includes('HSIC') || rawSys.includes('HONG') || rawSys.includes('HK')) validSystem = 'HSIC';
    else if (rawSys.includes('GB') || rawSys.includes('CHINA') || rawSys.includes('CN')) validSystem = 'GB_T4754';
    else if (rawSys.includes('ISIC')) validSystem = 'ISIC';
    else if (rawSys.includes('NAICS')) validSystem = 'NAICS';
    else if (profileUpdate.region === 'GBA') validSystem = 'CAME';

    const targetRegion = profileUpdate.region || (validSystem === 'CAME' || validSystem === 'HSIC' || validSystem === 'GB_T4754' ? 'GBA' : 'US');

    // 2. Pre-fetch industry benchmark options so dropdown is instantly populated
    const industryData = await fetchIndustries(validSystem);
    setIndustries(industryData);

    const updated: BusinessProfile = {
      ...profile,
      ...profileUpdate,
      region: targetRegion as any,
      industry_system: validSystem
    };

    setProfile(updated);
    setActiveTab('calculator');
    handleRunCalculation(lang, updated);
  };

  const handleExportJSON = () => {
    if (!result) return;
    const jsonString = `data:text/json;charset=utf-8,${encodeURIComponent(
      JSON.stringify(result, null, 2)
    )}`;
    const downloadAnchor = document.createElement('a');
    downloadAnchor.setAttribute('href', jsonString);
    downloadAnchor.setAttribute('download', `bsfrc-report-${profile.region}-${profile.industry_code}.json`);
    document.body.appendChild(downloadAnchor);
    downloadAnchor.click();
    downloadAnchor.remove();
  };

  return (
    <div className="min-h-screen flex flex-col bg-[#0B0E11] text-[#EAECEF] font-sans selection:bg-[#F0B90B] selection:text-slate-950">
      {/* Navigation Header with Tab switcher & i18n switcher */}
      <Header
        onExport={handleExportJSON}
        isCalculating={isCalculating}
        lang={lang}
        onLanguageChange={(newLang) => {
          setLang(newLang);
          handleRunCalculation(newLang);
        }}
        activeTab={activeTab}
        onTabChange={setActiveTab}
      />

      {/* Main Content Area */}
      <main className="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
        
        {/* Binance Pro Trading Hero Section */}
        <div className="relative overflow-hidden rounded-3xl bg-[#181A20] border border-[#2B313A] p-8 shadow-2xl">
          <div className="absolute -right-20 -top-20 w-80 h-80 bg-[#F0B90B]/10 rounded-full blur-3xl pointer-events-none" />
          <div className="relative z-10 max-w-3xl space-y-3">
            <div className="inline-flex items-center space-x-2 px-3 py-1 rounded-full bg-[#F0B90B]/10 border border-[#F0B90B]/20 text-[#F0B90B] text-xs font-bold">
              <TrendingUp className="w-3.5 h-3.5" />
              <span>{t.heroTag}</span>
            </div>
            <h1 className="text-3xl sm:text-4xl font-extrabold tracking-tight text-white leading-tight">
              {t.heroTitle}
            </h1>
            <p className="text-sm text-slate-300 leading-relaxed">
              {t.heroDesc}
            </p>
          </div>
        </div>

        {/* TAB 1: Pre-Startup AI Ideation */}
        {activeTab === 'ideation' && (
          <PreStartupIdeation
            lang={lang}
            onLoadIntoWorkbench={handleLoadIdeationIntoWorkbench}
          />
        )}

        {/* TAB 2: Actuarial Calculator Workbench */}
        {activeTab === 'calculator' && (
          <div className="space-y-6">
            {/* AI Auto-Fill Confirmation Notification Banner */}
            <div className="bg-gradient-to-r from-[#0ECB81]/20 via-[#181A20] to-[#F0B90B]/20 p-4 rounded-2xl border border-[#0ECB81]/40 flex items-center justify-between shadow-xl">
              <div className="flex items-center space-x-3">
                <div className="w-8 h-8 rounded-xl bg-[#0ECB81]/20 text-[#0ECB81] border border-[#0ECB81]/30 flex items-center justify-center font-bold text-sm">
                  ✓
                </div>
                <div>
                  <div className="text-xs font-extrabold text-white">
                    {lang === 'zh-TW' ? '已成功帶入 DeepSeek AI 解析創業參數！' : 'Successfully Transferred Parameters from DeepSeek AI Ideation!'}
                  </div>
                  <div className="text-[11px] font-mono text-slate-300 mt-0.5">
                    {lang === 'zh-TW' ? '起始資金: $' : 'Capital: $'}<strong>{profile.initial_capital.toLocaleString()}</strong> | {' '}
                    {lang === 'zh-TW' ? '月燒錢率: $' : 'Monthly Burn: $'}<strong>{profile.monthly_burn_fixed.toLocaleString()}</strong> | {' '}
                    CAC: <strong>${profile.cac}</strong> | ARPU: <strong>${profile.arpu}</strong> | {' '}
                    {lang === 'zh-TW' ? '產業代碼: ' : 'Industry Code: '}<strong>{profile.industry_code}</strong>
                  </div>
                </div>
              </div>

              <span className="px-2.5 py-1 rounded-full bg-[#0ECB81]/15 text-[#0ECB81] border border-[#0ECB81]/30 text-[10px] font-mono font-bold hidden sm:inline">
                Actuarial Sync Active
              </span>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
              
              {/* Calculator Input Form (5 Cols) */}
              <div className="lg:col-span-5 sticky top-20">
                <CalculatorForm
                  profile={profile}
                  industries={industries}
                  onChange={setProfile}
                  onCalculate={() => handleRunCalculation()}
                  isCalculating={isCalculating}
                  lang={lang}
                />
              </div>

            {/* Results Visual Dashboard (7 Cols) */}
            <div className="lg:col-span-7 space-y-8">
              {isCalculating && (
                <div className="bg-[#181A20] border border-[#2B313A] rounded-2xl p-12 flex flex-col items-center justify-center space-y-4">
                  <div className="w-10 h-10 border-4 border-[#F0B90B]/30 border-t-[#F0B90B] rounded-full animate-spin" />
                  <p className="text-sm text-slate-400 font-medium">{t.runningCalculation}</p>
                </div>
              )}

              {!isCalculating && result && (
                <>
                  {/* Viability Gauge & Score Radar */}
                  <ViabilityGauge data={result.ml_prediction} lang={lang} />

                  {/* Multi-Algorithm Machine Learning Benchmark Suite */}
                  <ModelComparisonCard data={result.ml_prediction} lang={lang} />

                  {/* DeepSeek-R1 Strategic Turnaround Pivots (Auto-renders when risk > 60%) */}
                  {result.deepseek_pivot && (
                    <DeepSeekPivotCard data={result.deepseek_pivot} lang={lang} />
                  )}

                  {/* Macro Actuarial Weibull Survival Curve Chart */}
                  <SurvivalCurveChart data={result.actuarial} lang={lang} />

                  {/* Monte Carlo Financial Simulation Chart */}
                  <MonteCarloChart data={result.monte_carlo} lang={lang} />

                  {/* Sensitivity & Lever Optimization Sliders */}
                  <SensitivitySliders data={result.sensitivity} lang={lang} />

                  {/* Risk Drivers Breakdown */}
                  <RiskBreakdown data={result.ml_prediction} lang={lang} />

                  {/* Actionable Strategic Recommendations */}
                  <AdvisoryCards data={result.sensitivity} lang={lang} />
                </>
              )}
            </div>

            </div>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="border-t border-[#2B313A] bg-[#0B0E11] py-6">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row items-center justify-between text-xs text-slate-400 gap-4">
          <div className="flex items-center space-x-2">
            <span className="font-bold text-[#F0B90B]">Business Success & Failure Rate Calculator</span>
            <span>• {t.footerTag}</span>
          </div>
          <div className="flex items-center space-x-4 text-slate-400 font-mono text-[11px]">
            <span>Datasets: BLS (US), OECD & GBA (粵港澳大灣區)</span>
            <span>FastAPI + Next.js + DeepSeek</span>
          </div>
        </div>
      </footer>
    </div>
  );
}
