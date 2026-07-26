import React from 'react';
import { SensitivityResponse } from '../lib/types';
import { Zap } from 'lucide-react';
import { Language, translations, translateDynamicText } from '../lib/i18n';

interface SensitivitySlidersProps {
  data: SensitivityResponse;
  lang: Language;
}

export const SensitivitySliders: React.FC<SensitivitySlidersProps> = ({ data, lang }) => {
  const t = translations[lang];
  const levers = data.ranked_mitigation_levers || [];

  return (
    <div className="bg-slate-900/90 backdrop-blur-md border border-slate-800 rounded-2xl p-6 shadow-2xl space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between border-b border-slate-800 pb-3">
        <div>
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <Zap className="w-5 h-5 text-amber-400" />
            <span>{t.sensitivityTitle}</span>
          </h3>
          <p className="text-xs text-slate-400">
            {t.sensitivitySubtitle}
          </p>
        </div>

        <div className="bg-slate-950 px-3 py-1.5 rounded-xl border border-slate-800 text-xs">
          <span className="text-slate-400">{t.survivalRate36m}: </span>
          <span className="font-bold font-mono text-cyan-400">{data.baseline_survival_probability_36m_pct}%</span>
        </div>
      </div>

      {/* Ranked Levers Table / List */}
      <div className="space-y-3">
        {levers.map((item, idx) => (
          <div
            key={idx}
            className="bg-slate-950/80 hover:bg-slate-950 p-4 rounded-xl border border-slate-800/80 transition-all flex flex-col sm:flex-row sm:items-center justify-between gap-3 group"
          >
            <div className="flex items-start space-x-3">
              <div className="w-7 h-7 rounded-lg bg-amber-500/10 border border-amber-500/20 text-amber-400 font-bold text-xs flex items-center justify-center font-mono">
                #{idx + 1}
              </div>
              <div>
                <h4 className="text-sm font-bold text-white group-hover:text-amber-400 transition-colors">
                  {translateDynamicText(item.lever, lang)}
                </h4>
                <p className="text-xs text-slate-400">
                  {translateDynamicText(item.description, lang)}
                </p>
              </div>
            </div>

            <div className="flex items-center space-x-4 self-end sm:self-auto">
              <div className="text-right">
                <span className="text-[10px] text-slate-400 uppercase tracking-widest block">{t.survivalGain}</span>
                <span className="text-sm font-mono font-bold text-emerald-400">
                  +{item.survival_probability_gain_pct}%
                </span>
              </div>
              <div className="bg-slate-900 px-3 py-1.5 rounded-lg border border-slate-800 text-right">
                <span className="text-[10px] text-slate-400 uppercase tracking-widest block">{t.newSurvivalRate}</span>
                <span className="text-xs font-mono font-bold text-cyan-400">
                  {item.new_36m_survival_pct}%
                </span>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
