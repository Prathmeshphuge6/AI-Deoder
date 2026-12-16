import React from 'react';
import type { HealthStatus } from '../services/api';
import {
  ShieldAlert,
  Cpu,
  Layers,
  ChevronRight,
  Code2,
} from 'lucide-react';

interface NavbarProps {
  health: HealthStatus | null;
  activeTab: string;
  setActiveTab: (tab: string) => void;
}

export const Navbar: React.FC<NavbarProps> = ({ health, activeTab, setActiveTab }) => {
  const getBreadcrumbLabel = (tab: string) => {
    switch (tab) {
      case 'dashboard':
        return 'Overview';
      case 'tutor':
        return 'AI Tutor & Pedagogy';
      case 'codelab':
        return 'Code Lab & Diagnostics';
      case 'quiz':
        return 'Assessment & Practice';
      case 'progress':
        return 'Learning Analytics';
      default:
        return 'Workspace';
    }
  };

  return (
    <header className="sticky top-0 z-40 w-full border-b border-white/[0.08] bg-[#060913]/90 backdrop-blur-xl px-4 sm:px-6 py-2.5 transition-all">
      <div className="flex items-center justify-between max-w-7xl mx-auto">
        {/* Brand & Breadcrumbs */}
        <div className="flex items-center gap-3">
          <button
            onClick={() => setActiveTab('dashboard')}
            className="flex items-center gap-2.5 text-left group focus:outline-none"
          >
            {/* Luminous Brand Icon */}
            <div className="relative h-9 w-9 rounded-xl bg-gradient-to-br from-violet-600 via-indigo-600 to-cyan-500 p-[1px] shadow-lg shadow-violet-950/50 group-hover:shadow-violet-600/30 transition-shadow">
              <div className="h-full w-full rounded-[11px] bg-[#090e1d] flex items-center justify-center">
                <Cpu className="h-4 w-4 text-cyan-400 group-hover:text-white transition-colors" />
              </div>
              <div className="absolute -top-0.5 -right-0.5 h-2 w-2 rounded-full bg-cyan-400 animate-ping opacity-75" />
            </div>

            <div>
              <div className="flex items-center gap-2">
                <span className="font-bold text-sm sm:text-base text-white tracking-tight flex items-center gap-1.5">
                  PyStudio <span className="text-cyan-400 font-mono text-xs font-normal">AI</span>
                </span>
                <span className="hidden sm:inline-flex items-center px-1.5 py-0.5 rounded text-[10px] font-mono font-medium bg-violet-500/10 text-violet-300 border border-violet-500/20">
                  v2.0
                </span>
              </div>
              <p className="text-[10px] text-gray-400 hidden md:block tracking-wide">
                Adaptive Programming Tutor & AST Diagnostics
              </p>
            </div>
          </button>

          {/* Breadcrumb separator */}
          <div className="hidden lg:flex items-center gap-1.5 text-xs text-gray-500 pl-3 border-l border-white/[0.08]">
            <Layers className="h-3.5 w-3.5 text-gray-500" />
            <ChevronRight className="h-3 w-3 text-gray-600" />
            <span className="text-gray-300 font-medium">{getBreadcrumbLabel(activeTab)}</span>
          </div>
        </div>

        {/* Center / Right controls */}
        <div className="flex items-center gap-2.5 sm:gap-4">
          {/* AI Model Engine Status Indicator */}
          {health ? (
            health.gemini_configured ? (
              <div
                className="flex items-center gap-2 px-2.5 sm:px-3 py-1 rounded-full text-xs font-medium bg-emerald-950/40 text-emerald-300 border border-emerald-500/30 shadow-sm shadow-emerald-950/50"
                title={`Connected to LLM: ${health.ai_model}`}
              >
                <span className="relative flex h-2 w-2">
                  <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
                  <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-400"></span>
                </span>
                <span className="hidden sm:inline font-mono text-[11px] text-emerald-300">
                  Gemini Flash 2.5
                </span>
                <span className="sm:hidden font-mono text-[10px]">Gemini</span>
              </div>
            ) : (
              <div
                className="flex items-center gap-2 px-2.5 sm:px-3 py-1 rounded-full text-xs font-medium bg-amber-950/40 text-amber-300 border border-amber-500/30 shadow-sm"
                title="Running in local rule-based demo engine. Configure GEMINI_API_KEY in backend/.env for live cloud LLM."
              >
                <span className="h-2 w-2 rounded-full bg-amber-400"></span>
                <span className="hidden sm:inline font-mono text-[11px]">
                  Smart Demo Engine
                </span>
                <span className="sm:hidden font-mono text-[10px]">Demo</span>
              </div>
            )
          ) : (
            <div className="flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs text-rose-400 bg-rose-950/40 border border-rose-500/30">
              <ShieldAlert className="h-3.5 w-3.5" />
              <span className="text-[11px] font-mono">Offline</span>
            </div>
          )}

          {/* Quick Launch Code Lab */}
          {activeTab !== 'codelab' && (
            <button
              onClick={() => setActiveTab('codelab')}
              className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-medium bg-cyan-500/10 hover:bg-cyan-500/20 text-cyan-300 border border-cyan-500/30 transition-all hover:scale-[1.02] cursor-pointer shadow-sm shadow-cyan-950/40"
            >
              <Code2 className="h-3.5 w-3.5 text-cyan-400" />
              <span className="hidden sm:inline">Launch Editor</span>
            </button>
          )}

          {/* Student Profile Pill */}
          <div className="flex items-center gap-2.5 pl-2.5 sm:pl-3 border-l border-white/[0.08]">
            <div className="relative">
              <div className="h-7 w-7 sm:h-8 sm:w-8 rounded-lg bg-gradient-to-tr from-violet-600 to-indigo-600 flex items-center justify-center text-white text-xs font-bold shadow-md shadow-violet-950/50 border border-white/10 font-mono">
                AR
              </div>
              <div className="absolute -bottom-0.5 -right-0.5 h-2 w-2 rounded-full bg-emerald-400 ring-2 ring-[#060913]" />
            </div>
            <div className="hidden md:block text-left text-xs">
              <div className="font-semibold text-gray-200 leading-tight">Alex Rivera</div>
              <div className="text-gray-400 text-[10px] font-mono">Python Core Track</div>
            </div>
          </div>
        </div>
      </div>
    </header>
  );
};
