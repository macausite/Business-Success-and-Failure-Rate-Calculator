import React from 'react';
import { SensitivityResponse } from '../lib/types';
import { Lightbulb, CheckCircle2 } from 'lucide-react';
import { Language, translations, translateDynamicText } from '../lib/i18n';

interface AdvisoryCardsProps {
  data: SensitivityResponse;
  lang: Language;
}

export const AdvisoryCards: React.FC<AdvisoryCardsProps> = ({ data, lang }) => {
  const t = translations[lang];
  const levers = data.ranked_mitigation_levers || [];

  return (
    <div className="bg-slate-900/90 backdrop-blur-md border border-slate-800 rounded-2xl p-6 shadow-2xl space-y-4">
      <div className="border-b border-slate-800 pb-3">
        <h3 className="text-base font-bold text-white flex items-center gap-2">
          <Lightbulb className="w-5 h-5 text-amber-400" />
          <span>{t.advisoryTitle}</span>
        </h3>
        <p className="text-xs text-slate-400">
          {t.advisorySubtitle}
        </p>
      </div>

      {levers.length === 0 ? (
        <div className="bg-emerald-950/20 border border-emerald-500/20 rounded-xl p-4 flex items-center space-x-3 text-emerald-400 text-xs">
          <CheckCircle2 className="w-5 h-5" />
          <span>
            {lang === 'zh-TW'
              ? '最優風險配置：您的各項指標均達到或超越行業安全基準閾值。'
              : 'Optimal Risk Profile: Your metrics meet or exceed all industry benchmark safety thresholds.'}
          </span>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {levers.slice(0, 4).map((act, idx) => (
            <div
              key={idx}
              className="bg-slate-950/80 hover:bg-slate-950 p-4 rounded-xl border border-slate-800 transition-all space-y-2 flex flex-col justify-between group"
            >
              <div className="space-y-1.5">
                <div className="flex justify-between items-center">
                  <span className="text-[10px] font-extrabold px-2 py-0.5 rounded uppercase tracking-wider bg-amber-500/10 text-amber-400 border border-amber-500/30">
                    {lang === 'zh-TW' ? `優先順序 #${idx + 1}` : `Priority #${idx + 1}`}
                  </span>
                  <span className="text-xs font-mono font-bold text-emerald-400 bg-emerald-500/10 px-2 py-0.5 rounded">
                    +{act.survival_probability_gain_pct}% {lang === 'zh-TW' ? '提升' : 'Gain'}
                  </span>
                </div>
                <h4 className="text-sm font-bold text-white group-hover:text-amber-400 transition-colors">
                  {translateDynamicText(act.lever, lang)}
                </h4>
                <p className="text-xs text-slate-400 leading-relaxed">
                  {translateDynamicText(act.description, lang)}
                </p>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};
