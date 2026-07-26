import React from 'react';
import { PredictResponse } from '../lib/types';
import { ShieldCheck, TrendingUp, AlertTriangle } from 'lucide-react';
import { Language, translations, translateDynamicText } from '../lib/i18n';

interface RiskBreakdownProps {
  data: PredictResponse;
  lang: Language;
}

export const RiskBreakdown: React.FC<RiskBreakdownProps> = ({ data, lang }) => {
  const t = translations[lang];

  return (
    <div className="bg-slate-900/90 backdrop-blur-md border border-slate-800 rounded-2xl p-6 shadow-2xl space-y-6">
      
      <div className="border-b border-slate-800 pb-3">
        <h3 className="text-base font-bold text-white flex items-center gap-2">
          <TrendingUp className="w-5 h-5 text-emerald-400" />
          <span>{t.riskBreakdownTitle}</span>
        </h3>
        <p className="text-xs text-slate-400">
          {t.riskBreakdownSubtitle}
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        
        {/* Positive Strength Drivers */}
        <div className="space-y-3">
          <h4 className="text-xs font-bold text-emerald-400 uppercase tracking-wider flex items-center gap-1.5">
            <ShieldCheck className="w-4 h-4" />
            <span>{lang === 'zh-TW' ? '生存優勢驅動因素（正面影響）' : 'Viability Catalysts (+ Impact)'}</span>
          </h4>

          {data.positive_drivers.length === 0 ? (
            <p className="text-xs text-slate-500 italic">
              {lang === 'zh-TW' ? '未識別出顯著的正面得分驅動因素。' : 'No significant positive score drivers identified.'}
            </p>
          ) : (
            <div className="space-y-2">
              {data.positive_drivers.map((item, idx) => (
                <div key={idx} className="bg-emerald-950/20 border border-emerald-500/20 rounded-xl p-3 space-y-1">
                  <div className="flex justify-between items-center text-xs">
                    <span className="font-bold text-emerald-300">{translateDynamicText(item.feature, lang)}</span>
                    <span className="font-mono text-emerald-400 font-bold bg-emerald-500/10 px-2 py-0.5 rounded">
                      {item.impact}
                    </span>
                  </div>
                  <p className="text-xs text-slate-400">{translateDynamicText(item.description, lang)}</p>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Risk Drivers */}
        <div className="space-y-3">
          <h4 className="text-xs font-bold text-rose-400 uppercase tracking-wider flex items-center gap-1.5">
            <AlertTriangle className="w-4 h-4" />
            <span>{lang === 'zh-TW' ? '失敗風險驅動因素（負面影響）' : 'Failure Risk Drivers (- Impact)'}</span>
          </h4>

          {data.risk_drivers.length === 0 ? (
            <div className="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs text-slate-400">
              {lang === 'zh-TW'
                ? '未偵測到關鍵失敗風險因素。您的營運緩衝空間良好！'
                : 'No critical failure risk drivers detected. Your operational cushion is solid!'}
            </div>
          ) : (
            <div className="space-y-2">
              {data.risk_drivers.map((item, idx) => (
                <div key={idx} className="bg-rose-950/20 border border-rose-500/20 rounded-xl p-3 space-y-1">
                  <div className="flex justify-between items-center text-xs">
                    <span className="font-bold text-rose-300">{translateDynamicText(item.feature, lang)}</span>
                    <span className="font-mono text-rose-400 font-bold bg-rose-500/10 px-2 py-0.5 rounded">
                      {item.impact}
                    </span>
                  </div>
                  <p className="text-xs text-slate-400">{translateDynamicText(item.description, lang)}</p>
                </div>
              ))}
            </div>
          )}
        </div>

      </div>
    </div>
  );
};
