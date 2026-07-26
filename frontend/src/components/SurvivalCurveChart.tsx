import React from 'react';
import {
  AreaChart,
  Area,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer
} from 'recharts';
import { ActuarialResponse } from '../lib/types';
import { Activity } from 'lucide-react';
import { Language, translations } from '../lib/i18n';

interface SurvivalCurveChartProps {
  data: ActuarialResponse;
  lang: Language;
  region?: string;
}

export const SurvivalCurveChart: React.FC<SurvivalCurveChartProps> = ({ data, lang, region }) => {
  const t = translations[lang];
  const chartPoints = data.curve_points;
  const weibullParams = data.weibull_parameters;

  return (
    <div className="bg-slate-900/90 backdrop-blur-md border border-slate-800 rounded-2xl p-6 shadow-2xl space-y-4">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-3">
        <div>
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <Activity className="w-5 h-5 text-cyan-400" />
            <span>{t.macroSurvivalTitle}</span>
          </h3>
          <p className="text-xs text-slate-400">
            {lang === 'zh-TW'
              ? `比較企業軌跡與 ${data.name_zh || data.industry_name} 產業基準線（第 1-10 年）`
              : `Comparing custom business trajectory vs. ${data.industry_name} baseline (Years 1-10)`}
          </p>
        </div>

        {/* Key Weibull Parameters Badge */}
        <div className="flex items-center space-x-2 text-xs bg-slate-950 px-3 py-1.5 rounded-lg border border-slate-800 self-start sm:self-auto">
          <span className="text-slate-400">{t.weibullShape}: <strong>{weibullParams.shape_k}</strong></span>
          <span className="text-slate-600">|</span>
          <span className="text-slate-400">{t.weibullScale}: <strong>{weibullParams.adjusted_lambda}</strong></span>
        </div>
      </div>

      {/* Recharts Area Chart */}
      <div className="h-72 w-full pt-2">
        <ResponsiveContainer width="100%" height="100%">
          <AreaChart data={chartPoints} margin={{ top: 10, right: 20, left: -10, bottom: 0 }}>
            <defs>
              <linearGradient id="customCurveGradient" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#06b6d4" stopOpacity={0.4} />
                <stop offset="95%" stopColor="#06b6d4" stopOpacity={0.0} />
              </linearGradient>
              <linearGradient id="boundsGradient" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#6366f1" stopOpacity={0.2} />
                <stop offset="95%" stopColor="#6366f1" stopOpacity={0.0} />
              </linearGradient>
            </defs>

            <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" vertical={false} />
            <XAxis
              dataKey="time_years"
              stroke="#64748b"
              fontSize={11}
              tickFormatter={(v) => `Yr ${v}`}
            />
            <YAxis
              stroke="#64748b"
              fontSize={11}
              domain={[0, 100]}
              tickFormatter={(v) => `${v}%`}
            />
            <Tooltip
              contentStyle={{
                backgroundColor: '#090d16',
                borderColor: '#1e293b',
                borderRadius: '0.75rem',
                color: '#fff',
                fontSize: '0.75rem',
                boxShadow: '0 20px 25px -5px rgba(0, 0, 0, 0.5)'
              }}
              formatter={(val: any, name: string) => [
                `${val}%`,
                name === 'custom_business'
                  ? t.customProjection
                  : name === 'macro_baseline'
                  ? t.sectorBaseline
                  : name
              ]}
            />
            <Legend
              verticalAlign="top"
              height={36}
              formatter={(value) => (
                <span className="text-xs text-slate-300 font-medium">
                  {value === 'custom_business'
                    ? t.customProjection
                    : value === 'macro_baseline'
                    ? t.sectorBaseline
                    : value}
                </span>
              )}
            />

            {/* Weibull Upper/Lower confidence band */}
            <Area
              type="monotone"
              dataKey="upper_bound"
              stroke="none"
              fill="url(#boundsGradient)"
            />
            
            {/* Custom Business Survival Curve */}
            <Area
              type="monotone"
              dataKey="custom_business"
              stroke="#06b6d4"
              strokeWidth={3}
              fill="url(#customCurveGradient)"
              dot={false}
              activeDot={{ r: 6, stroke: '#38bdf8', strokeWidth: 2 }}
            />

            {/* Macro Baseline Line */}
            <Line
              type="monotone"
              dataKey="macro_baseline"
              stroke="#94a3b8"
              strokeWidth={2}
              strokeDasharray="4 4"
              dot={false}
            />
          </AreaChart>
        </ResponsiveContainer>
      </div>

      {/* Yearly Survival Comparison Table */}
      <div className="overflow-x-auto pt-2 border-t border-slate-800">
        <table className="w-full text-left text-xs">
          <thead>
            <tr className="text-slate-400 border-b border-slate-800/80">
              <th className="py-2 px-2">{t.timeHorizon}</th>
              <th className="py-2 px-2 text-slate-400">{t.sectorBaseline}</th>
              <th className="py-2 px-2 text-cyan-400">{t.customProjection}</th>
              <th className="py-2 px-2 text-right">{t.relativeDelta}</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800/50">
            {data.yearly_comparison.slice(0, 5).map((row) => (
              <tr key={row.year} className="hover:bg-slate-800/20">
                <td className="py-2 px-2 font-medium text-slate-300">{lang === 'zh-TW' ? '第' : 'Year'} {row.year} {lang === 'zh-TW' ? '年' : ''}</td>
                <td className="py-2 px-2 text-slate-400">{row.macro_baseline_survival_pct}%</td>
                <td className="py-2 px-2 font-bold text-cyan-400">{row.custom_business_survival_pct}%</td>
                <td className="py-2 px-2 text-right">
                  <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                    row.delta_pct >= 0 ? 'bg-emerald-500/10 text-emerald-400' : 'bg-rose-500/10 text-rose-400'
                  }`}>
                    {row.delta_pct >= 0 ? `+${row.delta_pct}%` : `${row.delta_pct}%`}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};
