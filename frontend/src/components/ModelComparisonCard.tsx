import React from 'react';
import { PredictResponse } from '../lib/types';
import { Cpu, Award, BarChart3, CheckCircle2 } from 'lucide-react';
import { Language, translations } from '../lib/i18n';

interface ModelComparisonCardProps {
  data: PredictResponse;
  lang: Language;
}

export const ModelComparisonCard: React.FC<ModelComparisonCardProps> = ({ data, lang }) => {
  const t = translations[lang];
  const breakdown = data.model_breakdown;

  if (!breakdown) return null;

  const modelsList = [
    { key: 'xgboost', info: breakdown.xgboost, badgeColor: 'bg-cyan-500/10 text-cyan-400 border-cyan-500/30', barColor: 'bg-cyan-500' },
    { key: 'random_forest', info: breakdown.random_forest, badgeColor: 'bg-emerald-500/10 text-emerald-400 border-emerald-500/30', barColor: 'bg-emerald-500' },
    { key: 'gradient_boosting', info: breakdown.gradient_boosting, badgeColor: 'bg-indigo-500/10 text-indigo-400 border-indigo-500/30', barColor: 'bg-indigo-500' },
    { key: 'logistic_regression', info: breakdown.logistic_regression, badgeColor: 'bg-slate-500/10 text-slate-300 border-slate-500/30', barColor: 'bg-slate-400' }
  ];

  return (
    <div className="bg-slate-900/90 backdrop-blur-md border border-slate-800 rounded-2xl p-6 shadow-2xl space-y-5">
      {/* Header */}
      <div className="flex items-center justify-between border-b border-slate-800 pb-3">
        <div>
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <Cpu className="w-5 h-5 text-cyan-400" />
            <span>{t.modelComparisonTitle}</span>
          </h3>
          <p className="text-xs text-slate-400 mt-0.5">
            {t.modelComparisonSubtitle}
          </p>
        </div>

        <div className="hidden sm:flex items-center gap-1.5 bg-slate-950 px-3 py-1.5 rounded-xl border border-slate-800 text-xs">
          <Award className="w-4 h-4 text-emerald-400" />
          <span className="text-slate-300 font-medium">
            {lang === 'zh-TW' ? '最佳基準模型：隨機森林 (85% 精準度)' : 'Benchmark Model: Random Forest (85% Acc)'}
          </span>
        </div>
      </div>

      {/* Models Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {modelsList.map(({ key, info, badgeColor, barColor }) => (
          <div
            key={key}
            className="bg-slate-950/80 p-4 rounded-xl border border-slate-800/80 space-y-3 hover:border-slate-700 transition-all"
          >
            <div className="flex justify-between items-start">
              <div>
                <h4 className="text-sm font-bold text-white flex items-center gap-1.5">
                  <span>{info.model_name}</span>
                </h4>
                <div className="flex items-center gap-3 text-[11px] text-slate-400 mt-1">
                  <span>{lang === 'zh-TW' ? '測試精準度' : 'Accuracy'}: <strong className="text-slate-200 font-mono">{(info.accuracy * 100).toFixed(0)}%</strong></span>
                  <span>F1-Score: <strong className="text-slate-200 font-mono">{(info.f1_score * 100).toFixed(0)}%</strong></span>
                </div>
              </div>

              <div className={`px-2.5 py-1 rounded-lg border text-xs font-bold font-mono ${badgeColor}`}>
                {info.score} / 100
              </div>
            </div>

            {/* Score Progress Bar */}
            <div className="space-y-1">
              <div className="flex justify-between text-[10px] text-slate-400">
                <span>{lang === 'zh-TW' ? '預測生存可行性分數' : 'Predicted Viability Score'}</span>
                <span className="font-mono">{info.score}%</span>
              </div>
              <div className="w-full h-2 bg-slate-900 rounded-full overflow-hidden border border-slate-800">
                <div
                  className={`h-full ${barColor} transition-all duration-500 rounded-full`}
                  style={{ width: `${Math.min(100, Math.max(5, info.score))}%` }}
                />
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
