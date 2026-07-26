import React from 'react';
import { ShieldCheck, Download, Activity, Sparkles, Sliders, TrendingUp } from 'lucide-react';
import { Language, translations } from '../lib/i18n';

interface HeaderProps {
  onExport: () => void;
  isCalculating: boolean;
  lang: Language;
  onLanguageChange: (lang: Language) => void;
  activeTab: 'ideation' | 'calculator';
  onTabChange: (tab: 'ideation' | 'calculator') => void;
}

export const Header: React.FC<HeaderProps> = ({
  onExport,
  isCalculating,
  lang,
  onLanguageChange,
  activeTab,
  onTabChange
}) => {
  const t = translations[lang];

  return (
    <header className="sticky top-0 z-50 backdrop-blur-md bg-[#0B0E11]/90 border-b border-[#2B313A]">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
        
        {/* Brand & Binance Logo Accent */}
        <div className="flex items-center space-x-3">
          <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-[#F0B90B] via-amber-500 to-yellow-600 flex items-center justify-center shadow-lg shadow-[#F0B90B]/20">
            <TrendingUp className="w-6 h-6 text-slate-950 stroke-[2.5]" />
          </div>
          <div>
            <div className="flex items-center space-x-2">
              <span className="text-lg sm:text-xl font-extrabold tracking-tight text-white">
                {t.appTitle}
              </span>
              <span className="px-2 py-0.5 text-[10px] font-bold font-mono rounded bg-[#F0B90B]/10 text-[#F0B90B] border border-[#F0B90B]/30">
                PRO v2.0
              </span>
            </div>
            <p className="text-xs text-slate-400 font-medium hidden sm:block">
              {t.appSubtitle}
            </p>
          </div>
        </div>

        {/* Binance Style Tab Navigation Controls */}
        <div className="flex bg-[#181A20] p-1 rounded-xl border border-[#2B313A]">
          <button
            type="button"
            onClick={() => onTabChange('ideation')}
            className={`px-3.5 py-1.5 text-xs font-bold rounded-lg transition-all flex items-center gap-1.5 ${
              activeTab === 'ideation'
                ? 'bg-[#F0B90B] text-slate-950 shadow-md font-extrabold'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            <Sparkles className="w-3.5 h-3.5" />
            <span>{t.tabIdeation}</span>
          </button>

          <button
            type="button"
            onClick={() => onTabChange('calculator')}
            className={`px-3.5 py-1.5 text-xs font-bold rounded-lg transition-all flex items-center gap-1.5 ${
              activeTab === 'calculator'
                ? 'bg-[#F0B90B] text-slate-950 shadow-md font-extrabold'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            <Sliders className="w-3.5 h-3.5" />
            <span>{t.tabCalculator}</span>
          </button>
        </div>

        {/* Status Indicators & Language Switcher & Export */}
        <div className="flex items-center space-x-3">
          
          {/* Language Switcher */}
          <div className="flex bg-[#181A20] p-1 rounded-xl border border-[#2B313A]">
            <button
              onClick={() => onLanguageChange('en')}
              className={`px-2.5 py-1 text-xs font-bold rounded-lg transition-all flex items-center gap-1 ${
                lang === 'en'
                  ? 'bg-[#2B313A] text-[#F0B90B] font-extrabold'
                  : 'text-slate-400 hover:text-white'
              }`}
            >
              <span>EN</span>
            </button>
            <button
              onClick={() => onLanguageChange('zh-TW')}
              className={`px-2.5 py-1 text-xs font-bold rounded-lg transition-all flex items-center gap-1 ${
                lang === 'zh-TW'
                  ? 'bg-[#2B313A] text-[#F0B90B] font-extrabold'
                  : 'text-slate-400 hover:text-white'
              }`}
            >
              <span>繁體中文</span>
            </button>
          </div>

          <div className="hidden lg:flex items-center space-x-2 px-3 py-1.5 rounded-lg bg-[#0ECB81]/10 border border-[#0ECB81]/20 text-[#0ECB81] text-xs font-medium">
            <ShieldCheck className="w-4 h-4" />
            <span>{t.privacyBadge}</span>
          </div>

          <button
            onClick={onExport}
            disabled={isCalculating}
            className="flex items-center space-x-1.5 px-3.5 py-2 rounded-lg bg-[#F0B90B] hover:bg-[#FCD535] text-slate-950 font-bold text-xs sm:text-sm shadow-lg shadow-[#F0B90B]/20 transition-all active:scale-95 disabled:opacity-50"
          >
            <Download className="w-4 h-4 text-slate-950" />
            <span className="hidden sm:inline text-slate-950 font-extrabold">{t.exportReport}</span>
          </button>
        </div>
      </div>
    </header>
  );
};
