import React from 'react';
import {
  AreaChart,
  Area,
  BarChart,
  Bar,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer
} from 'recharts';
import { MonteCarloResponse } from '../lib/types';
import { TrendingDown, Clock } from 'lucide-react';
import { Language, translations } from '../lib/i18n';

interface MonteCarloChartProps {
  data: MonteCarloResponse;
  lang: Language;
}

export const MonteCarloChart: React.FC<MonteCarloChartProps> = ({ data, lang }) => {
  const t = translations[lang];
  const points = data.monthly_timepoints;
  const zeroDist = data.cash_zero_distribution || [];

  return (
    <div className="bg-slate-900/90 backdrop-blur-md border border-slate-800 rounded-2xl p-6 shadow-2xl space-y-6">
      
      {/* Header & Core Output Metrics */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-4">
        <div>
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <TrendingDown className="w-5 h-5 text-indigo-400" />
            <span>{t.monteCarloTitle}</span>
          </h3>
          <p className="text-xs text-slate-400">
            {t.monteCarloSubtitle}
          </p>
        </div>

        {/* 4 Required Core Output Badges */}
        <div className="flex flex-wrap gap-2 text-xs">
          <div className="bg-slate-950 px-3 py-1.5 rounded-xl border border-slate-800 flex items-center gap-1.5">
            <span className="text-slate-400">{t.risk12m}:</span>
            <span className={`font-bold font-mono ${data.insolvency_probability_12m > 30 ? 'text-rose-400' : 'text-emerald-400'}`}>
              {data.insolvency_probability_12m}%
            </span>
          </div>

          <div className="bg-slate-950 px-3 py-1.5 rounded-xl border border-slate-800 flex items-center gap-1.5">
            <span className="text-slate-400">{t.risk24m}:</span>
            <span className={`font-bold font-mono ${data.insolvency_probability_24m > 40 ? 'text-rose-400' : 'text-cyan-400'}`}>
              {data.insolvency_probability_24m}%
            </span>
          </div>

          <div className="bg-slate-950 px-3 py-1.5 rounded-xl border border-slate-800 flex items-center gap-1.5">
            <Clock className="w-3.5 h-3.5 text-amber-400" />
            <span className="text-slate-400">{t.medianRunway}:</span>
            <span className="font-bold font-mono text-amber-400">{data.median_runway_months} {t.months}</span>
          </div>
        </div>
      </div>

      {/* Cash Reserve Envelope Chart (P10, P50, P90) */}
      <div className="space-y-1">
        <h4 className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
          {t.cashEnvelope}
        </h4>
        <div className="h-60 w-full pt-1">
          <ResponsiveContainer width="100%" height="100%">
            <AreaChart data={points} margin={{ top: 10, right: 20, left: 10, bottom: 0 }}>
              <defs>
                <linearGradient id="p90Gradient" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#10b981" stopOpacity={0.3} />
                  <stop offset="95%" stopColor="#10b981" stopOpacity={0.0} />
                </linearGradient>
                <linearGradient id="p50Gradient" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#3b82f6" stopOpacity={0.4} />
                  <stop offset="95%" stopColor="#3b82f6" stopOpacity={0.0} />
                </linearGradient>
              </defs>

              <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" vertical={false} />
              <XAxis dataKey="month" stroke="#64748b" fontSize={11} tickFormatter={(m) => `${lang === 'zh-TW' ? '第' : 'Mo'} ${m}${lang === 'zh-TW' ? '月' : ''}`} />
              <YAxis
                stroke="#64748b"
                fontSize={11}
                tickFormatter={(val) => `$${(val / 1000).toFixed(0)}k`}
              />
              <Tooltip
                contentStyle={{
                  backgroundColor: '#090d16',
                  borderColor: '#1e293b',
                  borderRadius: '0.75rem',
                  color: '#fff',
                  fontSize: '0.75rem'
                }}
                formatter={(val: any, name: string) => [
                  `$${Number(val).toLocaleString()}`,
                  name === 'p90_cash'
                    ? (lang === 'zh-TW' ? 'P90（樂觀情境）' : 'P90 (Optimistic)')
                    : name === 'p50_cash'
                    ? (lang === 'zh-TW' ? 'P50（中位數）' : 'P50 (Median)')
                    : (lang === 'zh-TW' ? 'P10（下行風險）' : 'P10 (Downside Risk)')
                ]}
              />
              <Legend
                verticalAlign="top"
                height={30}
                formatter={(val) => (
                  <span className="text-xs text-slate-300 font-medium">
                    {val === 'p90_cash'
                      ? (lang === 'zh-TW' ? 'P90（樂觀）' : 'P90 (Optimistic)')
                      : val === 'p50_cash'
                      ? (lang === 'zh-TW' ? 'P50（中位數）' : 'P50 (Median)')
                      : (lang === 'zh-TW' ? 'P10（保守下行）' : 'P10 (Conservative Downside)')}
                  </span>
                )}
              />

              <Area type="monotone" dataKey="p90_cash" stroke="#10b981" strokeWidth={2} fill="url(#p90Gradient)" />
              <Area type="monotone" dataKey="p50_cash" stroke="#3b82f6" strokeWidth={3} fill="url(#p50Gradient)" />
              <Line type="monotone" dataKey="p10_cash" stroke="#f43f5e" strokeWidth={2} strokeDasharray="3 3" dot={false} />
            </AreaChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Cash Zero Distribution Graph */}
      <div className="space-y-1 pt-2 border-t border-slate-800">
        <h4 className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
          {t.cashZeroDist}
        </h4>
        <div className="h-40 w-full pt-1">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={zeroDist} margin={{ top: 10, right: 20, left: -10, bottom: 0 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" vertical={false} />
              <XAxis dataKey="month" stroke="#64748b" fontSize={11} tickFormatter={(m) => `${lang === 'zh-TW' ? '第' : 'Mo'} ${m}${lang === 'zh-TW' ? '月' : ''}`} />
              <YAxis stroke="#64748b" fontSize={11} />
              <Tooltip
                contentStyle={{
                  backgroundColor: '#090d16',
                  borderColor: '#1e293b',
                  borderRadius: '0.75rem',
                  color: '#fff',
                  fontSize: '0.75rem'
                }}
                formatter={(val: any) => [`${val} ${lang === 'zh-TW' ? '次模擬' : 'runs'}`, lang === 'zh-TW' ? '現金耗盡次數' : 'Exhaustion Count']}
              />
              <Bar dataKey="exhausted_count" fill="#f43f5e" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
};
