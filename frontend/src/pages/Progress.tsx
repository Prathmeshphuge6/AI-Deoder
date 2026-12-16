import React, { useState, useEffect } from 'react';
import { api, type LearningProgressResponse } from '../services/api';
import {
  ResponsiveContainer,
  LineChart,
  Line,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
} from 'recharts';
import {
  TrendingUp,
  AlertTriangle,
  Compass,
  ArrowRight,
  Layers,
  CheckCircle2,
  HelpCircle,
  RefreshCw,
  Sparkles,
} from 'lucide-react';

interface ProgressProps {
  setActiveTab?: (tab: string) => void;
  setSelectedTopicForTutor?: (topic: string) => void;
}

export const Progress: React.FC<ProgressProps> = ({ setActiveTab, setSelectedTopicForTutor }) => {
  const [data, setData] = useState<LearningProgressResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchProgress();
  }, []);

  const fetchProgress = async () => {
    try {
      setLoading(true);
      const res = await api.getLearningProgress('Alex Rivera');
      setData(res);
      setError(null);
    } catch (err: any) {
      console.error(err);
      setError('Could not retrieve learning progress analytics.');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-[400px]">
        <div className="flex flex-col items-center gap-3">
          <div className="h-8 w-8 animate-spin rounded-full border-2 border-cyan-400 border-t-transparent" />
          <p className="text-xs font-mono text-gray-400">Computing analytics from database records...</p>
        </div>
      </div>
    );
  }

  if (error || !data) {
    return (
      <div className="p-8 rounded-2xl bg-[#090f1f] border border-white/[0.08] text-center max-w-lg mx-auto">
        <p className="text-sm text-rose-300">{error || 'No analytics data available.'}</p>
        <button
          onClick={fetchProgress}
          className="mt-4 px-4 py-2 rounded-xl bg-violet-600 hover:bg-violet-500 text-xs text-white cursor-pointer"
        >
          Retry
        </button>
      </div>
    );
  }

  // Format chart data for score history
  const chartScoreHistory = data.quiz_history.map((item, index) => ({
    name: `Attempt #${index + 1}`,
    score: item.percentage,
    date: item.created_at,
  }));

  // Format chart data for topic performance
  const chartTopicPerformance = data.topic_performances.map((item) => ({
    topic: item.topic.length > 12 ? item.topic.substring(0, 10) + '..' : item.topic,
    accuracy: item.accuracy_percentage,
    attempts: item.attempts,
  }));

  const handlePracticeSuggestedTopic = (topicName: string) => {
    if (setSelectedTopicForTutor) {
      setSelectedTopicForTutor(topicName);
    }
    if (setActiveTab) {
      setActiveTab('tutor');
    }
  };

  return (
    <div className="space-y-7 max-w-7xl mx-auto">
      {/* Header Banner */}
      <div className="p-5 sm:p-7 rounded-2xl bg-gradient-to-r from-[#0c1429] via-[#090f1f] to-[#070b16] border border-white/[0.08] shadow-xl">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div className="space-y-1">
            <div className="inline-flex items-center gap-2 px-2.5 py-0.5 rounded-full text-[10px] font-mono font-semibold bg-cyan-500/15 text-cyan-300 border border-cyan-500/25">
              <Sparkles className="h-3 w-3" />
              <span>SQLite Verified Learning Analytics</span>
            </div>
            <h1 className="text-xl sm:text-2xl font-bold text-white tracking-tight">Student Mastery &amp; Progress</h1>
            <p className="text-xs text-gray-400">
              Evaluated from verified database records: {data.total_quizzes} quiz attempts, {data.total_code_analyses} AST analyses, and {data.total_code_runs} code executions.
            </p>
          </div>

          <button
            onClick={fetchProgress}
            className="flex items-center gap-2 px-3.5 py-2 rounded-xl bg-white/[0.05] hover:bg-white/[0.09] text-gray-200 text-xs font-semibold border border-white/[0.08] transition-colors cursor-pointer shrink-0"
          >
            <RefreshCw className="h-3.5 w-3.5 text-cyan-400" />
            <span>Refresh Analytics</span>
          </button>
        </div>
      </div>

      {/* KPI Cards Row */}
      <div className="grid grid-cols-2 lg:grid-cols-5 gap-3 sm:gap-4">
        <div className="p-4 rounded-xl bg-[#090f1f]/80 border border-white/[0.08]">
          <span className="text-[10px] font-mono font-semibold uppercase text-gray-400 block mb-1">
            Quizzes Taken
          </span>
          <div className="text-2xl font-bold text-white font-mono">{data.total_quizzes}</div>
          <span className="text-[10px] text-gray-400">Recorded attempts</span>
        </div>

        <div className="p-4 rounded-xl bg-[#090f1f]/80 border border-white/[0.08]">
          <span className="text-[10px] font-mono font-semibold uppercase text-gray-400 block mb-1">
            Average Score
          </span>
          <div className="text-2xl font-bold text-emerald-400 font-mono">{data.average_score}%</div>
          <span className="text-[10px] text-gray-400">Calculated across attempts</span>
        </div>

        <div className="p-4 rounded-xl bg-[#090f1f]/80 border border-white/[0.08]">
          <span className="text-[10px] font-mono font-semibold uppercase text-gray-400 block mb-1">
            Best Score
          </span>
          <div className="text-2xl font-bold text-violet-400 font-mono">{data.best_score}%</div>
          <span className="text-[10px] text-gray-400">Highest performance</span>
        </div>

        <div className="p-4 rounded-xl bg-[#090f1f]/80 border border-white/[0.08]">
          <span className="text-[10px] font-mono font-semibold uppercase text-gray-400 block mb-1">
            AST Analyses
          </span>
          <div className="text-2xl font-bold text-cyan-400 font-mono">{data.total_code_analyses}</div>
          <span className="text-[10px] text-gray-400">Syntax checks performed</span>
        </div>

        <div className="p-4 rounded-xl bg-[#090f1f]/80 border border-white/[0.08] col-span-2 lg:col-span-1">
          <span className="text-[10px] font-mono font-semibold uppercase text-gray-400 block mb-1">
            Code Executions
          </span>
          <div className="text-2xl font-bold text-teal-400 font-mono">{data.total_code_runs}</div>
          <span className="text-[10px] text-gray-400">Local runner runs</span>
        </div>
      </div>

      {/* Rule-Based Suggested Topic Recommendation */}
      <div className="p-5 sm:p-6 rounded-2xl bg-gradient-to-r from-amber-950/20 via-[#090f1f] to-indigo-950/20 border border-amber-500/30 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 shadow-xl">
        <div className="flex items-start gap-3.5">
          <div className="p-3 rounded-xl bg-amber-500/20 text-amber-400 shrink-0 border border-amber-500/30">
            <Compass className="h-6 w-6" />
          </div>
          <div>
            <div className="flex items-center gap-2 mb-1">
              <span className="text-[10px] font-mono font-bold uppercase tracking-wider text-amber-400">
                Rule-Based Adaptive Recommendation
              </span>
              <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-amber-500/20 text-amber-300">
                Dynamic
              </span>
            </div>
            <h2 className="text-base sm:text-lg font-bold text-white">{data.suggested_topic}</h2>
            <p className="text-xs text-gray-300 mt-1 max-w-2xl leading-relaxed">{data.recommendation_reason}</p>
          </div>
        </div>

        <button
          onClick={() => handlePracticeSuggestedTopic(data.suggested_topic)}
          className="flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-semibold bg-amber-500 hover:bg-amber-400 text-gray-950 shadow-md shadow-amber-950/50 transition-all cursor-pointer shrink-0"
        >
          <span>Practice Topic</span>
          <ArrowRight className="h-3.5 w-3.5" />
        </button>
      </div>

      {/* Visual Analytics Charts Section */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-5 sm:gap-6">
        {/* Score History Chart */}
        <div className="p-5 sm:p-6 rounded-2xl bg-[#090f1f]/80 border border-white/[0.08] space-y-4 shadow-xl">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2 font-bold text-white text-sm">
              <TrendingUp className="h-4 w-4 text-cyan-400" />
              <span>Quiz Score Progression</span>
            </div>
            <span className="text-[11px] font-mono text-gray-400">Score (%) vs Attempts</span>
          </div>

          {chartScoreHistory.length > 0 ? (
            <div className="h-64 w-full pt-4">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={chartScoreHistory}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#1f293d" />
                  <XAxis dataKey="name" stroke="#64748b" fontSize={11} />
                  <YAxis domain={[0, 100]} stroke="#64748b" fontSize={11} unit="%" />
                  <Tooltip
                    contentStyle={{
                      backgroundColor: '#0c1328',
                      borderColor: 'rgba(255,255,255,0.1)',
                      borderRadius: '12px',
                      fontSize: '12px',
                      color: '#f8fafc',
                    }}
                  />
                  <Line
                    type="monotone"
                    dataKey="score"
                    stroke="#06b6d4"
                    strokeWidth={3}
                    dot={{ fill: '#06b6d4', r: 5 }}
                    activeDot={{ r: 7 }}
                  />
                </LineChart>
              </ResponsiveContainer>
            </div>
          ) : (
            <div className="h-64 flex flex-col items-center justify-center text-center text-gray-400 text-xs">
              <HelpCircle className="h-8 w-8 text-gray-500 mb-2" />
              <span>No quiz score records yet</span>
              <p className="text-[11px] text-gray-500 mt-1">Complete a quiz to plot your score trajectory.</p>
            </div>
          )}
        </div>

        {/* Topic Accuracy Bar Chart */}
        <div className="p-5 sm:p-6 rounded-2xl bg-[#090f1f]/80 border border-white/[0.08] space-y-4 shadow-xl">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2 font-bold text-white text-sm">
              <Layers className="h-4 w-4 text-violet-400" />
              <span>Topic Accuracy Breakdown</span>
            </div>
            <span className="text-[11px] font-mono text-gray-400">Accuracy (%) per Topic</span>
          </div>

          {data.total_quizzes > 0 ? (
            <div className="h-64 w-full pt-4">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={chartTopicPerformance}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#1f293d" />
                  <XAxis dataKey="topic" stroke="#64748b" fontSize={10} />
                  <YAxis domain={[0, 100]} stroke="#64748b" fontSize={11} unit="%" />
                  <Tooltip
                    contentStyle={{
                      backgroundColor: '#0c1328',
                      borderColor: 'rgba(255,255,255,0.1)',
                      borderRadius: '12px',
                      fontSize: '12px',
                      color: '#f8fafc',
                    }}
                  />
                  <Bar dataKey="accuracy" fill="#8b5cf6" radius={[6, 6, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          ) : (
            <div className="h-64 flex flex-col items-center justify-center text-center text-gray-400 text-xs">
              <HelpCircle className="h-8 w-8 text-gray-500 mb-2" />
              <span>No topic attempts logged</span>
              <p className="text-[11px] text-gray-500 mt-1">Take the Python quiz to assess topic mastery.</p>
            </div>
          )}
        </div>
      </div>

      {/* Two Column Grid: Common Mistakes & Topic Mastery Table */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-5 sm:gap-6">
        {/* Left Column: Common Mistake Categories */}
        <div className="lg:col-span-5 p-5 sm:p-6 rounded-2xl bg-[#090f1f]/80 border border-white/[0.08] space-y-4 shadow-xl">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2 font-bold text-white text-sm">
              <AlertTriangle className="h-4 w-4 text-amber-400" />
              <span>Common Mistake Categories</span>
            </div>
            <span className="text-[10px] font-mono text-gray-400">Error Traps</span>
          </div>

          {data.common_mistakes.length === 0 ? (
            <div className="p-8 text-center text-gray-400 text-xs">
              <span>No errors logged yet. Clean coding!</span>
            </div>
          ) : (
            <div className="space-y-3">
              {data.common_mistakes.map((mis, idx) => (
                <div key={idx} className="p-3.5 rounded-xl bg-black/40 border border-white/[0.06] space-y-2">
                  <div className="flex items-center justify-between text-xs">
                    <span className="font-semibold text-amber-300">{mis.category}</span>
                    <span className="text-[11px] text-gray-400 font-mono">
                      {mis.count} occurrence(s) ({mis.percentage}%)
                    </span>
                  </div>
                  {/* Frequency progress bar */}
                  <div className="w-full h-1.5 rounded-full bg-gray-800 overflow-hidden">
                    <div
                      className="h-full bg-gradient-to-r from-amber-500 to-amber-300 rounded-full"
                      style={{ width: `${Math.min(mis.percentage, 100)}%` }}
                    />
                  </div>
                  <p className="text-[11px] text-gray-400">{mis.description}</p>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Right Column: Topics Performance Table */}
        <div className="lg:col-span-7 p-5 sm:p-6 rounded-2xl bg-[#090f1f]/80 border border-white/[0.08] space-y-4 shadow-xl">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2 font-bold text-white text-sm">
              <CheckCircle2 className="h-4 w-4 text-emerald-400" />
              <span>Curriculum Topics Status</span>
            </div>
            <span className="text-[10px] font-mono text-gray-400">Evaluated from SQLite</span>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs">
              <thead className="text-[10px] font-mono text-gray-400 uppercase bg-black/30 border-b border-white/[0.06]">
                <tr>
                  <th className="py-2.5 px-3 font-semibold">Topic</th>
                  <th className="py-2.5 px-3 font-semibold">Attempts</th>
                  <th className="py-2.5 px-3 font-semibold">Correct</th>
                  <th className="py-2.5 px-3 font-semibold">Accuracy</th>
                  <th className="py-2.5 px-3 font-semibold">Status</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-white/[0.05]">
                {data.topic_performances.map((top, idx) => (
                  <tr key={idx} className="hover:bg-white/[0.02] transition-colors">
                    <td className="py-3 px-3 font-medium text-white">{top.topic}</td>
                    <td className="py-3 px-3 text-gray-300 font-mono">{top.attempts}</td>
                    <td className="py-3 px-3 text-gray-300 font-mono">{top.correct}</td>
                    <td className="py-3 px-3 font-mono font-bold text-cyan-300">
                      {top.accuracy_percentage}%
                    </td>
                    <td className="py-3 px-3">
                      <span
                        className={`px-2 py-0.5 rounded text-[10px] font-mono font-semibold ${
                          top.status === 'Mastered'
                            ? 'bg-emerald-950/70 text-emerald-300 border border-emerald-500/40'
                            : top.status === 'Proficient'
                            ? 'bg-blue-950/70 text-blue-300 border border-blue-500/40'
                            : top.status === 'Developing'
                            ? 'bg-amber-950/70 text-amber-300 border border-amber-500/40'
                            : top.status === 'Needs Practice'
                            ? 'bg-rose-950/70 text-rose-300 border border-rose-500/40'
                            : 'bg-white/[0.05] text-gray-400 border border-white/[0.07]'
                        }`}
                      >
                        {top.status}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
};
