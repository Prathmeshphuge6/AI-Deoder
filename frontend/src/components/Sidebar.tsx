import React from 'react';
import {
  LayoutDashboard,
  MessageSquareText,
  Terminal,
  CheckCircle2,
  BarChart3,
  ShieldCheck,
  Code2,
} from 'lucide-react';

interface SidebarProps {
  activeTab: string;
  setActiveTab: (tab: string) => void;
  quizAttemptCount?: number;
}

export const Sidebar: React.FC<SidebarProps> = ({ activeTab, setActiveTab, quizAttemptCount = 0 }) => {
  const navItems = [
    {
      id: 'dashboard',
      label: 'Studio Overview',
      shortLabel: 'Overview',
      icon: LayoutDashboard,
      badge: null,
      accent: 'violet',
    },
    {
      id: 'tutor',
      label: 'AI Tutor Chat',
      shortLabel: 'AI Tutor',
      icon: MessageSquareText,
      badge: 'Interactive',
      accent: 'cyan',
    },
    {
      id: 'codelab',
      label: 'Code Lab & AST',
      shortLabel: 'Code Lab',
      icon: Terminal,
      badge: 'Monaco IDE',
      accent: 'emerald',
    },
    {
      id: 'quiz',
      label: 'Practice & Quizzes',
      shortLabel: 'Quizzes',
      icon: CheckCircle2,
      badge: quizAttemptCount > 0 ? `${quizAttemptCount} tests` : '12 MCQs',
      accent: 'amber',
    },
    {
      id: 'progress',
      label: 'Analytics & Mastery',
      shortLabel: 'Analytics',
      icon: BarChart3,
      badge: 'DB Stats',
      accent: 'violet',
    },
  ];

  return (
    <aside className="w-full lg:w-64 border-b lg:border-b-0 lg:border-r border-white/[0.07] bg-[#070b16]/90 backdrop-blur-xl p-3 sm:p-4 flex flex-col justify-between shrink-0">
      <div className="space-y-5">
        <div>
          <div className="flex items-center justify-between px-2.5 mb-2.5">
            <p className="text-[10px] font-mono font-semibold uppercase tracking-widest text-gray-500">
              Workspace Navigation
            </p>
            <span className="text-[10px] text-cyan-400 font-mono hidden lg:inline">
              Ctrl+P
            </span>
          </div>

          <nav className="flex lg:flex-col gap-1.5 overflow-x-auto pb-1 lg:pb-0 scrollbar-none">
            {navItems.map((item) => {
              const Icon = item.icon;
              const isActive = activeTab === item.id;
              return (
                <button
                  key={item.id}
                  onClick={() => setActiveTab(item.id)}
                  className={`relative flex items-center justify-between px-3 py-2.5 rounded-xl text-xs sm:text-sm font-medium transition-all whitespace-nowrap lg:whitespace-normal w-auto lg:w-full group cursor-pointer ${
                    isActive
                      ? 'bg-gradient-to-r from-violet-600/20 via-indigo-600/15 to-transparent text-white border border-violet-500/35 shadow-lg shadow-violet-950/40'
                      : 'text-gray-400 hover:text-gray-100 hover:bg-white/[0.04] border border-transparent'
                  }`}
                >
                  {/* Left luminous accent line when active */}
                  {isActive && (
                    <span className="hidden lg:block absolute left-0 top-2 bottom-2 w-1 rounded-r-full bg-gradient-to-b from-cyan-400 to-violet-500" />
                  )}

                  <div className="flex items-center gap-2.5 sm:gap-3">
                    <div
                      className={`p-1.5 rounded-lg transition-colors ${
                        isActive
                          ? 'bg-violet-500/20 text-cyan-300'
                          : 'bg-white/[0.03] text-gray-400 group-hover:text-gray-200 group-hover:bg-white/[0.06]'
                      }`}
                    >
                      <Icon className="h-4 w-4" />
                    </div>
                    <span className="hidden sm:inline font-medium">{item.label}</span>
                    <span className="sm:hidden font-medium">{item.shortLabel}</span>
                  </div>

                  {item.badge && (
                    <span
                      className={`hidden lg:inline-flex items-center px-1.5 py-0.5 text-[10px] font-mono rounded-md ${
                        isActive
                          ? 'bg-violet-500/20 text-violet-200 border border-violet-500/30 font-semibold'
                          : 'bg-white/[0.04] text-gray-400 border border-white/[0.06]'
                      }`}
                    >
                      {item.badge}
                    </span>
                  )}
                </button>
              );
            })}
          </nav>
        </div>

        {/* Studio Quick Shortcuts */}
        <div className="hidden lg:block px-2 pt-2 border-t border-white/[0.05]">
          <p className="text-[10px] font-mono font-semibold uppercase tracking-wider text-gray-500 mb-2">
            Engine Environment
          </p>
          <div className="space-y-1.5 text-[11px] text-gray-400">
            <div className="flex items-center justify-between p-2 rounded-lg bg-black/30 border border-white/[0.04]">
              <span className="flex items-center gap-1.5">
                <Code2 className="h-3 w-3 text-cyan-400" />
                Python AST Engine
              </span>
              <span className="text-emerald-400 font-mono text-[10px]">Active</span>
            </div>
            <div className="flex items-center justify-between p-2 rounded-lg bg-black/30 border border-white/[0.04]">
              <span className="flex items-center gap-1.5">
                <ShieldCheck className="h-3 w-3 text-violet-400" />
                Isolation Timeout
              </span>
              <span className="text-gray-300 font-mono text-[10px]">5.0s max</span>
            </div>
          </div>
        </div>
      </div>

      {/* Runner Safety Disclaimer Card */}
      <div className="hidden lg:block mt-6 p-3 rounded-xl bg-gradient-to-b from-[#0c1427] to-[#080d1a] border border-white/[0.08] text-[11px] text-gray-400">
        <div className="flex items-center gap-1.5 font-semibold text-gray-300 mb-1">
          <ShieldCheck className="h-3.5 w-3.5 text-cyan-400" />
          <span>Local Demo Sandbox</span>
        </div>
        <p className="leading-relaxed text-[10px] text-gray-400">
          Executes locally via Python subprocess with 5s timeout &amp; output cap. Production uses containerized sandboxes.
        </p>
      </div>
    </aside>
  );
};
