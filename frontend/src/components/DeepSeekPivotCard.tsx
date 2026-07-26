import React from 'react';
import { PivotResult } from '../lib/types';
import { RefreshCw, HelpCircle, ShieldAlert, Sparkles, TrendingUp, CheckSquare } from 'lucide-react';
import { Language, translations } from '../lib/i18n';

interface DeepSeekPivotCardProps {
  data?: PivotResult;
  lang: Language;
}

export const DeepSeekPivotCard: React.FC<DeepSeekPivotCardProps> = ({ data, lang }) => {
  const t = translations[lang];

  if (!data || !data.strategic_pivots) return null;

  return (
    <div className="bg-[#181A20] backdrop-blur-md border border-[#F0B90B]/40 rounded-2xl p-6 shadow-2xl space-y-6 animate-fadeIn">
      {/* Card Header */}
      <div className="flex items-center justify-between border-b border-[#2B313A] pb-3">
        <div>
          <h3 className="text-base font-bold text-[#F0B90B] flex items-center gap-2">
            <RefreshCw className="w-5 h-5 text-[#F0B90B] animate-spin-slow" />
            <span>{t.pivotTitle}</span>
          </h3>
          <p className="text-xs text-slate-400 mt-0.5">
            {t.pivotSubtitle} ({data.insolvency_risk_pct}% Risk Detected)
          </p>
        </div>

        <span className="px-3 py-1 rounded-full bg-[#F0B90B]/10 text-[#F0B90B] border border-[#F0B90B]/30 text-xs font-mono font-bold flex items-center gap-1.5">
          <Sparkles className="w-3.5 h-3.5 text-[#F0B90B]" />
          <span>DeepSeek-R1 Pro Engine</span>
        </span>
      </div>

      {/* 3 Strategic Business Model Pivots */}
      <div className="space-y-3">
        <h4 className="text-xs font-bold text-slate-300 uppercase tracking-wider flex items-center gap-1.5">
          <TrendingUp className="w-4 h-4 text-[#0ECB81]" />
          <span>{lang === 'zh-TW' ? '三大戰略商業模式轉型提案' : '3 Strategic Business Model Pivots'}</span>
        </h4>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
          {data.strategic_pivots.map((pivot, idx) => (
            <div
              key={idx}
              className="bg-[#0B0E11] p-4 rounded-xl border border-[#2B313A] space-y-2 hover:border-[#F0B90B]/50 transition-all"
            >
              <div className="flex justify-between items-start">
                <span className="px-2 py-0.5 text-[9px] font-mono font-bold rounded bg-[#F0B90B]/10 text-[#F0B90B] border border-[#F0B90B]/30">
                  {pivot.target_model}
                </span>
                <span className="text-xs font-mono font-bold text-[#0ECB81]">
                  +{pivot.expected_survival_boost_pct}% {lang === 'zh-TW' ? '生存率' : 'Boost'}
                </span>
              </div>

              <h5 className="text-xs font-bold text-white leading-snug">
                {pivot.pivot_title}
              </h5>

              <p className="text-[11px] text-slate-400 leading-relaxed">
                {pivot.rationale}
              </p>
            </div>
          ))}
        </div>
      </div>

      {/* 10-Question Customer PMF Validation Plan */}
      <div className="space-y-3 bg-[#0B0E11]/80 p-4 rounded-xl border border-[#2B313A]">
        <div className="flex items-center justify-between border-b border-[#2B313A] pb-2">
          <h4 className="text-xs font-bold text-slate-200 flex items-center gap-1.5">
            <HelpCircle className="w-4 h-4 text-[#F0B90B]" />
            <span>{t.validationTitle}</span>
          </h4>
          <span className="text-[10px] text-slate-400 font-mono">10 Customer Interview Questions</span>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-3 max-h-96 overflow-y-auto pr-1">
          {data.customer_validation_plan.map((q) => (
            <div key={q.question_number} className="bg-[#181A20] p-3 rounded-lg border border-[#2B313A] space-y-1.5">
              <div className="flex items-center justify-between text-[10px]">
                <span className="font-mono text-[#F0B90B] font-bold">Q{q.question_number}</span>
                <span className="px-1.5 py-0.5 rounded bg-[#0B0E11] text-slate-300 font-mono border border-[#2B313A]">
                  {q.category}
                </span>
              </div>

              <p className="text-xs font-medium text-slate-100 leading-snug">
                "{q.question}"
              </p>

              <div className="text-[10px] text-slate-400 flex items-start gap-1 pt-0.5">
                <CheckSquare className="w-3 h-3 text-[#0ECB81] shrink-0 mt-0.5" />
                <span>{q.objective}</span>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};
