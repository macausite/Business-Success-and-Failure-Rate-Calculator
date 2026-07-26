import React from 'react';
import { PredictResponse } from '../lib/types';
import { Gauge, ShieldCheck, AlertTriangle, AlertOctagon } from 'lucide-react';
import {
  RadarChart,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  Radar,
  ResponsiveContainer
} from 'recharts';
import { Language, translations, translateDynamicText } from '../lib/i18n';

interface ViabilityGaugeProps {
  data: PredictResponse;
  lang: Language;
}

export const ViabilityGauge: React.FC<ViabilityGaugeProps> = ({ data, lang }) => {
  const t = translations[lang];
  const score = data.viability_score;

  // Determine Tier colors
  let tierColor = 'text-emerald-400 bg-emerald-500/10 border-emerald-500/30';
  let Icon = ShieldCheck;

  if (data.risk_tier === 'MODERATE_RISK') {
    tierColor = 'text-blue-400 bg-blue-500/10 border-blue-500/30';
    Icon = ShieldCheck;
  } else if (data.risk_tier === 'HIGH_RISK') {
    tierColor = 'text-amber-400 bg-amber-500/10 border-amber-500/30';
    Icon = AlertTriangle;
  } else if (data.risk_tier === 'CRITICAL_RISK') {
    tierColor = 'text-rose-400 bg-rose-500/10 border-rose-500/30';
    Icon = AlertOctagon;
  }

  // Radar data points — labels translated
  const radarData = [
    {
      subject: lang === 'zh-TW' ? '財務跑道' : 'Financial Runway',
      A: Math.min(100, (data.key_metrics.runway_months / 24) * 100)
    },
    {
      subject: lang === 'zh-TW' ? '收益覆蓋率' : 'Revenue Coverage',
      A: Math.min(100, data.key_metrics.revenue_coverage_pct)
    },
    {
      subject: lang === 'zh-TW' ? '資本比率' : 'Capital Ratio',
      A: Math.min(100, (data.key_metrics.capital_to_burn_ratio / 12) * 100)
    },
    {
      subject: lang === 'zh-TW' ? '執行能力' : 'Execution Power',
      A: Math.min(100, score * 1.05)
    }
  ];

  return (
    <div className="bg-slate-900/90 backdrop-blur-md border border-slate-800 rounded-2xl p-6 shadow-2xl space-y-6">
      
      {/* Header */}
      <div className="flex items-center justify-between border-b border-slate-800 pb-3">
        <h3 className="text-base font-bold text-white flex items-center gap-2">
          <Gauge className="w-5 h-5 text-cyan-400" />
          <span>{t.viabilityScoreTitle}</span>
        </h3>
        <span className={`px-3 py-1 text-xs font-bold rounded-xl border flex items-center gap-1.5 ${tierColor}`}>
          <Icon className="w-3.5 h-3.5" />
          <span>{translateDynamicText(data.risk_badge, lang)}</span>
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 items-center">
        
        {/* Score Radial Dial */}
        <div className="flex flex-col items-center justify-center p-6 bg-slate-950/60 rounded-2xl border border-slate-800/80 relative">
          <div className="relative w-44 h-44 flex items-center justify-center">
            {/* SVG Ring Background */}
            <svg className="w-full h-full transform -rotate-90" viewBox="0 0 100 100">
              <circle
                cx="50"
                cy="50"
                r="40"
                className="text-slate-800"
                strokeWidth="10"
                stroke="currentColor"
                fill="transparent"
              />
              <circle
                cx="50"
                cy="50"
                r="40"
                stroke="url(#scoreGradient)"
                strokeWidth="10"
                strokeDasharray={251.2}
                strokeDashoffset={251.2 - (251.2 * score) / 100}
                strokeLinecap="round"
                fill="transparent"
                className="transition-all duration-1000 ease-out"
              />
              <defs>
                <linearGradient id="scoreGradient" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" stopColor="#06b6d4" />
                  <stop offset="50%" stopColor="#3b82f6" />
                  <stop offset="100%" stopColor="#6366f1" />
                </linearGradient>
              </defs>
            </svg>

            {/* Score Text inside Ring */}
            <div className="absolute flex flex-col items-center justify-center text-center">
              <span className="text-4xl font-extrabold text-white font-mono tracking-tight">
                {score}
              </span>
              <span className="text-[10px] font-semibold text-slate-400 uppercase tracking-widest mt-1">
                {lang === 'zh-TW' ? '滿分 100' : 'Out of 100'}
              </span>
            </div>
          </div>

          <div className="mt-4 text-center space-y-1">
            <div className="text-xs text-slate-400">
              {lang === 'zh-TW' ? '相對行業基準勝算比：' : 'Relative Odds Ratio vs Sector Baseline:'}{' '}
              <span className="font-bold text-cyan-400 font-mono">{data.relative_odds_ratio}x</span>
            </div>
            <p className="text-[11px] text-slate-500">
              {lang === 'zh-TW'
                ? '由梯度提升決策樹計算之機器學習生存可行性指數'
                : 'Machine learning viability index calculated via Gradient Boosted Decision Trees'}
            </p>
          </div>
        </div>

        {/* Viability Radar Chart */}
        <div className="h-60 w-full flex flex-col items-center justify-center">
          <h4 className="text-xs font-semibold text-slate-400 uppercase tracking-wider mb-1">
            {lang === 'zh-TW' ? '四軸能力雷達圖' : '4-Axis Capability Radar'}
          </h4>
          <ResponsiveContainer width="100%" height="100%">
            <RadarChart cx="50%" cy="50%" outerRadius="70%" data={radarData}>
              <PolarGrid stroke="#1e293b" />
              <PolarAngleAxis dataKey="subject" stroke="#94a3b8" fontSize={10} />
              <PolarRadiusAxis angle={30} domain={[0, 100]} stroke="#334155" fontSize={8} />
              <Radar
                name={lang === 'zh-TW' ? '企業韌性' : 'Business Resilience'}
                dataKey="A"
                stroke="#38bdf8"
                fill="#38bdf8"
                fillOpacity={0.35}
              />
            </RadarChart>
          </ResponsiveContainer>
        </div>

      </div>
    </div>
  );
};
