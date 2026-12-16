import React, { useEffect, useState } from 'react';
import { api, type TopicItem, type LearningProgressResponse } from '../services/api';
import {
  Award,
  Terminal,
  Activity,
  ArrowRight,
  BookOpen,
  Sparkles,
  HelpCircle,
  Clock,
  Compass,
  CheckCircle,
  Zap,
  Play,
  Flame,
} from 'lucide-react';

interface DashboardProps {
  setActiveTab: (tab: string) => void;
  setSelectedTopicForTutor?: (topic: string) => void;
}

export const Dashboard: React.FC<DashboardProps> = ({ setActiveTab, setSelectedTopicForTutor }) => {
  const [topics, setTopics] = useState<TopicItem[]>([]);
  const [progress, setProgress] = useState<LearningProgressResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchDashboardData = async () => {
      try {
        setLoading(true);
        const [topicsData, progressData] = await Promise.all([
          api.getTopics(),
          api.getLearningProgress('Alex Rivera'),
        ]);
        setTopics(topicsData);
        setProgress(progressData);
        setError(null);
      } catch (err: any) {
        console.error('Failed to load dashboard data:', err);
        setError('Could not connect to backend API. Please make sure the backend server is running on port 8000.');
      } finally {
        setLoading(false);
      }
    };

    fetchDashboardData();
  }, []);

  const handlePracticeTopic = (topicName: string) => {
    if (setSelectedTopicForTutor) {
      setSelectedTopicForTutor(topicName);
    }
    setActiveTab('tutor');
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-[500px]">
        <div className="flex flex-col items-center gap-3">
          <div className="h-8 w-8 animate-spin rounded-full border-2 border-cyan-400 border-t-transparent"></div>
          <p className="text-xs font-mono text-gray-400">Loading student workspace &amp; curriculum...</p>
        </div>
      </div>
    );
  }

  const studentName = progress?.student_name || 'Alex Rivera';
  const totalQuizzes = progress?.total_quizzes ?? 0;
  const avgScore = progress?.average_score ?? 0;
  const totalAnalyses = progress?.total_code_analyses ?? 0;
  const totalRuns = progress?.total_code_runs ?? 0;
  const suggestedTopic = progress?.suggested_topic || 'Variables and Data Types';
  const recommendationReason = progress?.recommendation_reason || 'Start your Python journey with variable fundamentals.';
  const recentActivity = progress?.recent_activity || [];

  // Group topics for connected learning journey
  const getCategoryTheme = (category: string) => {
    switch (category.toLowerCase()) {
      case 'fundamentals':
        return {
          pill: 'bg-cyan-500/10 text-cyan-300 border-cyan-500/20',
          accent: 'border-l-cyan-400',
          dot: 'bg-cyan-400',
          glow: 'group-hover:border-cyan-500/40',
        };
      case 'control flow':
        return {
          pill: 'bg-violet-500/10 text-violet-300 border-violet-500/20',
          accent: 'border-l-violet-400',
          dot: 'bg-violet-400',
          glow: 'group-hover:border-violet-500/40',
        };
      default:
        return {
          pill: 'bg-emerald-500/10 text-emerald-300 border-emerald-500/20',
          accent: 'border-l-emerald-400',
          dot: 'bg-emerald-400',
          glow: 'group-hover:border-emerald-500/40',
        };
    }
  };

  return (
    <div className="space-y-7 max-w-7xl mx-auto">
      {/* Error alert if backend unreachable */}
      {error && (
        <div className="p-4 rounded-xl bg-rose-950/40 border border-rose-500/40 text-rose-200 text-xs flex items-center justify-between">
          <span>{error}</span>
          <button
            onClick={() => window.location.reload()}
            className="px-3 py-1 bg-rose-600 hover:bg-rose-500 rounded text-xs text-white"
          >
            Retry
          </button>
        </div>
      )}

      {/* 1. COMPACT HERO SECTION WITH CUSTOM INLINE SVG / TERMINAL VISUAL */}
      <section className="relative overflow-hidden rounded-2xl bg-gradient-to-br from-[#0c1328] via-[#090f1f] to-[#060913] border border-white/[0.08] shadow-2xl p-5 sm:p-7">
        {/* Subtle decorative glow blurs */}
        <div className="absolute top-0 right-1/4 w-72 h-72 bg-violet-600/10 rounded-full blur-3xl pointer-events-none" />
        <div className="absolute bottom-0 right-0 w-80 h-80 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" />

        <div className="relative z-10 grid grid-cols-1 lg:grid-cols-12 gap-6 items-center">
          {/* Left Text & Actions */}
          <div className="lg:col-span-7 space-y-4">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-mono font-medium bg-gradient-to-r from-violet-500/15 to-cyan-500/15 text-cyan-300 border border-cyan-500/25 shadow-sm">
              <Zap className="h-3 w-3 text-cyan-400 animate-pulse" />
              <span>AI Coding Studio &bull; Active Workspace</span>
            </div>

            <div>
              <h1 className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight leading-tight">
                Welcome back, <span className="bg-gradient-to-r from-white via-cyan-200 to-violet-300 bg-clip-text text-transparent">{studentName}</span>
              </h1>
              <p className="text-xs sm:text-sm text-gray-300 mt-1.5 font-medium leading-relaxed">
                Your next breakthrough starts with one line of code.
              </p>
            </div>

            <p className="text-xs text-gray-400 max-w-xl leading-relaxed">
              Explore step-by-step AI tutoring, analyze syntax with Python Abstract Syntax Trees (AST), and master beginner-to-intermediate concepts with zero guesswork.
            </p>

            {/* Actions + Status Indicator */}
            <div className="pt-1 flex flex-wrap items-center gap-3">
              <button
                onClick={() => handlePracticeTopic(suggestedTopic)}
                className="flex items-center gap-2 px-4 py-2.5 rounded-xl text-xs font-semibold bg-gradient-to-r from-violet-600 via-indigo-600 to-cyan-600 hover:from-violet-500 hover:to-cyan-500 text-white shadow-lg shadow-violet-950/50 hover:shadow-cyan-900/30 transition-all hover:scale-[1.02] cursor-pointer"
              >
                <Sparkles className="h-3.5 w-3.5" />
                <span>Continue Learning</span>
                <ArrowRight className="h-3.5 w-3.5" />
              </button>

              <button
                onClick={() => setActiveTab('codelab')}
                className="flex items-center gap-2 px-4 py-2.5 rounded-xl text-xs font-medium bg-white/[0.05] hover:bg-white/[0.09] text-gray-200 border border-white/[0.1] transition-all hover:scale-[1.02] cursor-pointer"
              >
                <Terminal className="h-3.5 w-3.5 text-cyan-400" />
                <span>Open Code Lab</span>
              </button>

              {/* Learning Status Indicator based on real data */}
              <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-xl bg-black/40 border border-white/[0.06] text-[11px] font-mono text-gray-400">
                <span className="h-2 w-2 rounded-full bg-emerald-400 animate-pulse" />
                <span>
                  {totalQuizzes > 0
                    ? `${totalQuizzes} quiz attempts recorded (${avgScore}% avg)`
                    : 'Curriculum Ready • 8 Topics Active'}
                </span>
              </div>
            </div>
          </div>

          {/* Right Custom Inline SVG / CSS Terminal Visual */}
          <div className="lg:col-span-5 flex justify-center lg:justify-end">
            <div className="w-full max-w-md rounded-xl bg-[#070b16]/95 border border-white/[0.1] shadow-2xl overflow-hidden font-mono text-xs">
              {/* Terminal Window Header */}
              <div className="flex items-center justify-between px-3.5 py-2.5 bg-[#0b1021] border-b border-white/[0.08]">
                <div className="flex items-center gap-1.5">
                  <span className="h-2.5 w-2.5 rounded-full bg-rose-500/80" />
                  <span className="h-2.5 w-2.5 rounded-full bg-amber-500/80" />
                  <span className="h-2.5 w-2.5 rounded-full bg-emerald-500/80" />
                  <span className="ml-2 text-[10px] text-gray-400">tutor_repl.py</span>
                </div>
                <div className="flex items-center gap-1.5 text-[10px] text-cyan-400 bg-cyan-950/40 px-2 py-0.5 rounded border border-cyan-500/20">
                  <span className="h-1.5 w-1.5 rounded-full bg-cyan-400" />
                  <span>AST OK</span>
                </div>
              </div>

              {/* Terminal Code Body */}
              <div className="p-3.5 space-y-1.5 text-[11px] bg-[#070b16]">
                <div className="flex items-center text-gray-500">
                  <span className="w-6 select-none text-gray-600">01</span>
                  <span className="text-violet-400">def</span>
                  <span className="text-cyan-300 ml-1.5">breakthrough</span>
                  <span className="text-gray-300">(topic, student):</span>
                </div>
                <div className="flex items-center text-gray-500">
                  <span className="w-6 select-none text-gray-600">02</span>
                  <span className="ml-3 text-gray-500"># Adaptive rule engine + AI feedback</span>
                </div>
                <div className="flex items-center text-gray-500">
                  <span className="w-6 select-none text-gray-600">03</span>
                  <span className="ml-3 text-gray-300">path =</span>
                  <span className="text-emerald-400 ml-1.5">evaluate_mastery</span>
                  <span className="text-gray-300">(student)</span>
                </div>
                <div className="flex items-center text-gray-500">
                  <span className="w-6 select-none text-gray-600">04</span>
                  <span className="ml-3 text-violet-400">return</span>
                  <span className="text-amber-300 ml-1.5">{`f"Mastering {topic} 🚀"`}</span>
                </div>
                <div className="flex items-center text-gray-500 pt-1 border-t border-white/[0.05]">
                  <span className="w-6 select-none text-gray-600">&gt;&gt;&gt;</span>
                  <span className="text-emerald-400">breakthrough("{suggestedTopic.split(' ')[0]}", "{studentName.split(' ')[0]}")</span>
                </div>
                <div className="flex items-center text-cyan-300 pl-6">
                  <span>=&gt; "Mastering {suggestedTopic.split(' ')[0]} 🚀"</span>
                  <span className="ml-1 inline-block h-3 w-1.5 bg-cyan-400 animate-pulse" />
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* 2. REAL METRICS WITH MORE VISUAL PERSONALITY */}
      <section className="grid grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4">
        {/* Metric 1: Quizzes Completed */}
        <div className="p-4 sm:p-5 rounded-2xl bg-[#090f1f]/80 border border-white/[0.08] hover:border-violet-500/30 transition-all group">
          <div className="flex items-center justify-between mb-3">
            <span className="text-[11px] font-mono uppercase tracking-wider text-gray-400">
              Quizzes Taken
            </span>
            <div className="p-2 rounded-xl bg-violet-500/10 text-violet-400 group-hover:scale-110 transition-transform">
              <Award className="h-4 w-4" />
            </div>
          </div>
          <div className="text-2xl sm:text-3xl font-extrabold text-white font-mono">{totalQuizzes}</div>
          <p className="text-[11px] text-gray-400 mt-1 flex items-center gap-1.5">
            <span className="h-1.5 w-1.5 rounded-full bg-violet-400" />
            {totalQuizzes === 0 ? 'No attempts recorded' : `${totalQuizzes} verified in SQLite`}
          </p>
        </div>

        {/* Metric 2: Average Score */}
        <div className="p-4 sm:p-5 rounded-2xl bg-[#090f1f]/80 border border-white/[0.08] hover:border-emerald-500/30 transition-all group">
          <div className="flex items-center justify-between mb-3">
            <span className="text-[11px] font-mono uppercase tracking-wider text-gray-400">
              Average Score
            </span>
            <div className="p-2 rounded-xl bg-emerald-500/10 text-emerald-400 group-hover:scale-110 transition-transform">
              <CheckCircle className="h-4 w-4" />
            </div>
          </div>
          <div className="text-2xl sm:text-3xl font-extrabold text-white font-mono">
            {avgScore}<span className="text-base text-emerald-400 font-sans">%</span>
          </div>
          <p className="text-[11px] text-gray-400 mt-1 flex items-center gap-1.5">
            <span className="h-1.5 w-1.5 rounded-full bg-emerald-400" />
            {totalQuizzes === 0 ? 'Take quiz to compute' : `High: ${progress?.best_score}%`}
          </p>
        </div>

        {/* Metric 3: Code Executions */}
        <div className="p-4 sm:p-5 rounded-2xl bg-[#090f1f]/80 border border-white/[0.08] hover:border-cyan-500/30 transition-all group">
          <div className="flex items-center justify-between mb-3">
            <span className="text-[11px] font-mono uppercase tracking-wider text-gray-400">
              Code Executions
            </span>
            <div className="p-2 rounded-xl bg-cyan-500/10 text-cyan-400 group-hover:scale-110 transition-transform">
              <Play className="h-4 w-4" />
            </div>
          </div>
          <div className="text-2xl sm:text-3xl font-extrabold text-white font-mono">{totalRuns}</div>
          <p className="text-[11px] text-gray-400 mt-1 flex items-center gap-1.5">
            <span className="h-1.5 w-1.5 rounded-full bg-cyan-400" />
            Subprocess test runs
          </p>
        </div>

        {/* Metric 4: Code Analyses */}
        <div className="p-4 sm:p-5 rounded-2xl bg-[#090f1f]/80 border border-white/[0.08] hover:border-indigo-500/30 transition-all group">
          <div className="flex items-center justify-between mb-3">
            <span className="text-[11px] font-mono uppercase tracking-wider text-gray-400">
              AST Analyses
            </span>
            <div className="p-2 rounded-xl bg-indigo-500/10 text-indigo-400 group-hover:scale-110 transition-transform">
              <Activity className="h-4 w-4" />
            </div>
          </div>
          <div className="text-2xl sm:text-3xl font-extrabold text-white font-mono">{totalAnalyses}</div>
          <p className="text-[11px] text-gray-400 mt-1 flex items-center gap-1.5">
            <span className="h-1.5 w-1.5 rounded-full bg-indigo-400" />
            Syntax &amp; node checks
          </p>
        </div>
      </section>

      {/* 3. RECOMMENDED NEXT STEP: TRANSFORMATIVE ADAPTIVE CARD */}
      <section className="relative overflow-hidden rounded-2xl bg-gradient-to-r from-[#17140e] via-[#0d1424] to-[#0a1020] border border-amber-500/30 p-5 sm:p-6 shadow-xl">
        <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
          <div className="flex items-start gap-4">
            {/* Compass badge with luminous glow */}
            <div className="relative p-3 rounded-xl bg-amber-500/20 text-amber-400 shrink-0 border border-amber-500/30 shadow-md shadow-amber-950/40">
              <Compass className="h-6 w-6" />
              <span className="absolute -top-1 -right-1 flex h-3 w-3">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-amber-400 opacity-75" />
                <span className="relative inline-flex rounded-full h-3 w-3 bg-amber-500" />
              </span>
            </div>

            <div className="space-y-1">
              <div className="flex items-center gap-2 flex-wrap">
                <span className="text-[10px] font-mono font-bold uppercase tracking-wider text-amber-400">
                  Adaptive Rule Recommendation
                </span>
                <span className="px-2 py-0.5 text-[10px] font-semibold rounded bg-amber-500/15 text-amber-300 border border-amber-500/25">
                  Optimal Next Target
                </span>
              </div>
              <h2 className="text-lg font-bold text-white tracking-tight flex items-center gap-2">
                <span>{suggestedTopic}</span>
              </h2>
              <p className="text-xs text-gray-300 max-w-2xl leading-relaxed">
                {recommendationReason}
              </p>
            </div>
          </div>

          <div className="flex items-center gap-2.5 shrink-0 w-full md:w-auto">
            <button
              onClick={() => handlePracticeTopic(suggestedTopic)}
              className="w-full md:w-auto flex items-center justify-center gap-2 px-5 py-2.5 rounded-xl text-xs font-bold bg-amber-500 hover:bg-amber-400 text-gray-950 shadow-lg shadow-amber-950/50 hover:shadow-amber-500/25 transition-all hover:scale-[1.02] cursor-pointer"
            >
              <span>Practice This Topic</span>
              <ArrowRight className="h-3.5 w-3.5" />
            </button>
          </div>
        </div>
      </section>

      {/* 4. LEARNING JOURNEY: 8 PYTHON CURRICULUM TOPICS CONNECTED PATH */}
      <section className="space-y-4">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <div>
            <h2 className="text-base sm:text-lg font-bold text-white flex items-center gap-2">
              <BookOpen className="h-4 w-4 text-cyan-400" />
              <span>Your Learning Path</span>
            </h2>
            <p className="text-xs text-gray-400">
              8 curated topics partitioned into Fundamentals, Control Flow, and Data Structures
            </p>
          </div>

          <div className="flex items-center gap-3 text-[11px] font-mono text-gray-400">
            <span className="flex items-center gap-1.5">
              <span className="h-2 w-2 rounded-full bg-cyan-400" />
              Fundamentals
            </span>
            <span className="flex items-center gap-1.5">
              <span className="h-2 w-2 rounded-full bg-violet-400" />
              Control Flow
            </span>
            <span className="flex items-center gap-1.5">
              <span className="h-2 w-2 rounded-full bg-emerald-400" />
              Data &amp; Errors
            </span>
          </div>
        </div>

        {/* 8 Topics Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5">
          {topics.map((topic, index) => {
            const theme = getCategoryTheme(topic.category);
            const isSuggested = topic.name.toLowerCase() === suggestedTopic.toLowerCase();

            return (
              <div
                key={topic.id}
                onClick={() => handlePracticeTopic(topic.name)}
                className={`group relative p-4 rounded-xl bg-[#090f1f]/80 border border-white/[0.08] ${theme.glow} hover:bg-[#0c1429] transition-all cursor-pointer flex flex-col justify-between`}
              >
                {/* Luminous left accent border */}
                <div className={`absolute left-0 top-3 bottom-3 w-1 rounded-r ${theme.accent}`} />

                <div>
                  <div className="flex items-center justify-between mb-2 pl-2">
                    <span className={`text-[10px] font-mono font-medium px-2 py-0.5 rounded-full border ${theme.pill}`}>
                      {topic.category}
                    </span>
                    <span className="text-[10px] font-mono text-gray-400">
                      Step #{index + 1}
                    </span>
                  </div>

                  <div className="pl-2">
                    <div className="flex items-center gap-1.5">
                      <h3 className="font-semibold text-white text-xs sm:text-sm group-hover:text-cyan-300 transition-colors">
                        {topic.name}
                      </h3>
                      {isSuggested && (
                        <span title="Recommended next step">
                          <Flame className="h-3.5 w-3.5 text-amber-400 shrink-0" />
                        </span>
                      )}
                    </div>
                    <p className="text-[11px] text-gray-400 mt-1.5 line-clamp-2 leading-relaxed">
                      {topic.description}
                    </p>
                  </div>
                </div>

                <div className="mt-4 pt-2.5 border-t border-white/[0.06] pl-2 flex items-center justify-between text-[11px]">
                  <span className="text-gray-400 font-mono text-[10px]">
                    {topic.difficulty}
                  </span>
                  <span className="text-cyan-400 group-hover:text-cyan-300 font-medium flex items-center gap-1">
                    <span>Practice</span>
                    <ArrowRight className="h-3 w-3 group-hover:translate-x-1 transition-transform" />
                  </span>
                </div>
              </div>
            );
          })}
        </div>
      </section>

      {/* 5. RECENT ACTIVITY TIMELINE */}
      <section className="space-y-3">
        <div className="flex items-center justify-between">
          <h2 className="text-base font-bold text-white flex items-center gap-2">
            <Clock className="h-4 w-4 text-violet-400" />
            <span>Recent Activity Feed</span>
          </h2>
          {recentActivity.length > 0 && (
            <button
              onClick={() => setActiveTab('progress')}
              className="text-xs font-mono text-cyan-400 hover:text-cyan-300 transition-colors cursor-pointer"
            >
              Full Analytics &rarr;
            </button>
          )}
        </div>

        {recentActivity.length === 0 ? (
          <div className="p-7 rounded-2xl bg-[#090f1f]/50 border border-dashed border-white/[0.08] text-center">
            <div className="h-9 w-9 mx-auto rounded-xl bg-white/[0.04] flex items-center justify-center text-gray-400 mb-2.5">
              <HelpCircle className="h-4 w-4" />
            </div>
            <h3 className="text-xs font-semibold text-gray-300">No session activity recorded yet</h3>
            <p className="text-[11px] text-gray-400 max-w-sm mx-auto mt-1">
              Actions will automatically appear here when you run code in the Code Lab or submit questions in the Quiz.
            </p>
            <div className="mt-3.5 flex items-center justify-center gap-2.5">
              <button
                onClick={() => setActiveTab('codelab')}
                className="px-3 py-1.5 rounded-lg bg-cyan-600 hover:bg-cyan-500 text-xs font-medium text-white transition-all cursor-pointer"
              >
                Launch Code Lab
              </button>
              <button
                onClick={() => setActiveTab('quiz')}
                className="px-3 py-1.5 rounded-lg bg-white/[0.06] hover:bg-white/[0.1] text-xs font-medium text-gray-300 transition-all cursor-pointer"
              >
                Try Quiz
              </button>
            </div>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-2.5">
            {recentActivity.slice(0, 4).map((act) => (
              <div
                key={act.id}
                className="p-3.5 rounded-xl bg-[#090f1f]/80 border border-white/[0.07] flex items-center justify-between gap-3 hover:border-white/[0.12] transition-all"
              >
                <div className="flex items-center gap-3 min-w-0">
                  <div
                    className={`h-2.5 w-2.5 rounded-full shrink-0 ${
                      act.status === 'success' ? 'bg-emerald-400 ring-2 ring-emerald-950' : 'bg-amber-400 ring-2 ring-amber-950'
                    }`}
                  />
                  <div className="min-w-0">
                    <div className="font-medium text-xs text-gray-200 truncate">{act.title}</div>
                    <div className="text-[11px] text-gray-400 truncate">{act.detail}</div>
                  </div>
                </div>
                <div className="text-[10px] font-mono text-gray-500 shrink-0">{act.timestamp}</div>
              </div>
            ))}
          </div>
        )}
      </section>
    </div>
  );
};
