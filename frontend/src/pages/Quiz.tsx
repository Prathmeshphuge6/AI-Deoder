import React, { useState, useEffect } from 'react';
import { api, type QuizQuestionItem, type QuizSubmitResponse } from '../services/api';
import {
  CheckCircle2,
  XCircle,
  Award,
  RotateCcw,
  ChevronRight,
  ChevronLeft,
  BookOpen,
  BarChart3,
  HelpCircle,
} from 'lucide-react';

interface QuizProps {
  setActiveTab?: (tab: string) => void;
  onQuizCompleted?: () => void;
}

export const Quiz: React.FC<QuizProps> = ({ setActiveTab, onQuizCompleted }) => {
  const [questions, setQuestions] = useState<QuizQuestionItem[]>([]);
  const [currentIndex, setCurrentIndex] = useState(0);
  const [answers, setAnswers] = useState<Record<number, number>>({});
  const [isSubmitted, setIsSubmitted] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [result, setResult] = useState<QuizSubmitResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadQuestions();
  }, []);

  const loadQuestions = async () => {
    try {
      setLoading(true);
      const data = await api.getQuizQuestions();
      setQuestions(data);
      setError(null);
    } catch (err: any) {
      console.error(err);
      setError('Could not load quiz questions from backend API.');
    } finally {
      setLoading(false);
    }
  };

  const currentQ = questions[currentIndex];
  const totalQuestions = questions.length;
  const answeredCount = Object.keys(answers).length;

  const handleSelectOption = (optionIndex: number) => {
    if (isSubmitted || !currentQ) return;
    setAnswers((prev) => ({
      ...prev,
      [currentQ.id]: optionIndex,
    }));
  };

  const handleNext = () => {
    if (currentIndex < totalQuestions - 1) {
      setCurrentIndex((prev) => prev + 1);
    }
  };

  const handlePrev = () => {
    if (currentIndex > 0) {
      setCurrentIndex((prev) => prev - 1);
    }
  };

  const handleSubmit = async () => {
    try {
      setSubmitting(true);
      const res = await api.submitQuiz(answers, 'Alex Rivera');
      setResult(res);
      setIsSubmitted(true);
      if (onQuizCompleted) {
        onQuizCompleted();
      }
    } catch (err: any) {
      console.error('Quiz submit failed:', err);
      alert('Failed to submit quiz. Please ensure the backend server is reachable.');
    } finally {
      setSubmitting(false);
    }
  };

  const handleRetry = () => {
    setAnswers({});
    setIsSubmitted(false);
    setResult(null);
    setCurrentIndex(0);
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-[400px]">
        <div className="flex flex-col items-center gap-3">
          <div className="h-8 w-8 animate-spin rounded-full border-2 border-cyan-400 border-t-transparent" />
          <p className="text-xs font-mono text-gray-400">Loading curriculum questions...</p>
        </div>
      </div>
    );
  }

  if (error || questions.length === 0) {
    return (
      <div className="p-8 rounded-2xl bg-[#090f1f] border border-white/[0.08] text-center max-w-lg mx-auto">
        <p className="text-sm text-rose-300">{error || 'No questions available.'}</p>
        <button
          onClick={loadQuestions}
          className="mt-4 px-4 py-2 rounded-xl bg-violet-600 hover:bg-violet-500 text-xs text-white cursor-pointer"
        >
          Retry Loading
        </button>
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      {/* Quiz Top Header */}
      <div className="p-5 sm:p-6 rounded-2xl bg-gradient-to-r from-[#0c1429] via-[#090f1f] to-[#070b16] border border-white/[0.08] flex flex-col sm:flex-row sm:items-center justify-between gap-4 shadow-xl">
        <div className="space-y-1">
          <div className="inline-flex items-center gap-2 px-2.5 py-0.5 rounded-full text-[10px] font-mono font-semibold bg-violet-500/15 text-violet-300 border border-violet-500/25">
            <HelpCircle className="h-3 w-3 text-cyan-400" />
            <span>Curriculum Knowledge Check</span>
          </div>
          <h1 className="text-xl sm:text-2xl font-bold text-white tracking-tight">Python Mastery Assessment</h1>
          <p className="text-xs text-gray-400">
            12 multiple-choice questions evaluated with SQLite persistence and automated topic mastery scoring
          </p>
        </div>

        {isSubmitted && (
          <button
            onClick={handleRetry}
            className="flex items-center gap-2 px-4 py-2 rounded-xl bg-violet-600 hover:bg-violet-500 text-xs font-semibold text-white shadow-lg shadow-violet-950/60 transition-all cursor-pointer shrink-0"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            <span>Retake Assessment</span>
          </button>
        )}
      </div>

      {!isSubmitted ? (
        /* QUIZ ACTIVE VIEW (ONE QUESTION AT A TIME) */
        <div className="rounded-2xl border border-white/[0.09] bg-[#070c1a]/95 overflow-hidden shadow-2xl">
          {/* Progress Header & Jump Bar */}
          <div className="p-4 sm:p-5 bg-[#090f20] border-b border-white/[0.08] space-y-3">
            <div className="flex items-center justify-between text-xs font-mono">
              <span className="font-semibold text-gray-200">
                Question {currentIndex + 1} of {totalQuestions}
              </span>
              <span className="text-cyan-400">
                {answeredCount} of {totalQuestions} answered
              </span>
            </div>

            {/* Stepper progress bar */}
            <div className="w-full h-2 rounded-full bg-black/50 overflow-hidden border border-white/[0.05]">
              <div
                className="h-full bg-gradient-to-r from-violet-500 via-indigo-500 to-cyan-400 transition-all duration-300"
                style={{ width: `${((currentIndex + 1) / totalQuestions) * 100}%` }}
              />
            </div>

            {/* Quick jump pills */}
            <div className="flex items-center gap-1.5 overflow-x-auto py-1 scrollbar-none">
              {questions.map((q, idx) => {
                const isAnswered = answers[q.id] !== undefined;
                const isCurrent = idx === currentIndex;
                return (
                  <button
                    key={q.id}
                    onClick={() => setCurrentIndex(idx)}
                    className={`h-7 w-7 rounded-lg text-xs font-mono font-semibold transition-all shrink-0 cursor-pointer ${
                      isCurrent
                        ? 'bg-gradient-to-tr from-violet-600 to-cyan-600 text-white shadow-md shadow-violet-950/50 ring-2 ring-cyan-400/50'
                        : isAnswered
                        ? 'bg-emerald-950/60 text-emerald-300 border border-emerald-500/40'
                        : 'bg-white/[0.04] text-gray-400 hover:bg-white/[0.08] border border-white/[0.05]'
                    }`}
                  >
                    {idx + 1}
                  </button>
                );
              })}
            </div>
          </div>

          {/* Question Body */}
          <div className="p-6 sm:p-8 space-y-6">
            <div className="flex items-center gap-2">
              <span className="px-2.5 py-0.5 rounded text-[11px] font-mono font-semibold bg-cyan-500/10 text-cyan-300 border border-cyan-500/25">
                {currentQ.topic}
              </span>
              <span className="px-2.5 py-0.5 rounded text-[11px] font-mono text-gray-400 bg-white/[0.04] border border-white/[0.06]">
                Difficulty: {currentQ.difficulty}
              </span>
            </div>

            <h2 className="text-base sm:text-lg font-medium text-white leading-relaxed font-sans">
              {currentQ.question}
            </h2>

            {/* Answer Options Radio Cards */}
            <div className="space-y-3">
              {currentQ.options.map((option, optIdx) => {
                const isSelected = answers[currentQ.id] === optIdx;
                return (
                  <div
                    key={optIdx}
                    onClick={() => handleSelectOption(optIdx)}
                    className={`p-4 rounded-xl border text-xs sm:text-sm cursor-pointer transition-all flex items-center justify-between ${
                      isSelected
                        ? 'bg-gradient-to-r from-violet-600/20 via-indigo-600/15 to-cyan-500/10 border-cyan-500/60 text-white shadow-lg shadow-violet-950/40'
                        : 'bg-[#090e1d]/70 border-white/[0.08] text-gray-300 hover:border-white/[0.18] hover:bg-[#0c1429]'
                    }`}
                  >
                    <div className="flex items-center gap-3.5">
                      <div
                        className={`h-5 w-5 rounded-full border flex items-center justify-center shrink-0 transition-colors ${
                          isSelected
                            ? 'border-cyan-400 bg-cyan-500 text-gray-950'
                            : 'border-gray-600 bg-transparent'
                        }`}
                      >
                        {isSelected && <span className="h-2 w-2 rounded-full bg-gray-950" />}
                      </div>
                      <span className="font-mono text-xs sm:text-sm">{option}</span>
                    </div>

                    <span className="text-[10px] text-gray-400 font-mono hidden sm:inline">
                      Choice {String.fromCharCode(65 + optIdx)}
                    </span>
                  </div>
                );
              })}
            </div>
          </div>

          {/* Footer Navigation Bar */}
          <div className="p-4 bg-[#090f20] border-t border-white/[0.08] flex items-center justify-between gap-3">
            <button
              onClick={handlePrev}
              disabled={currentIndex === 0}
              className="flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-semibold bg-white/[0.05] hover:bg-white/[0.09] disabled:opacity-30 disabled:cursor-not-allowed text-gray-300 transition-colors cursor-pointer"
            >
              <ChevronLeft className="h-4 w-4" />
              <span>Previous</span>
            </button>

            <div className="flex items-center gap-2">
              {currentIndex < totalQuestions - 1 ? (
                <button
                  onClick={handleNext}
                  className="flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-semibold bg-gradient-to-r from-violet-600 to-indigo-600 hover:from-violet-500 hover:to-indigo-500 text-white shadow-md shadow-violet-950/60 transition-all cursor-pointer"
                >
                  <span>Next Question</span>
                  <ChevronRight className="h-4 w-4" />
                </button>
              ) : (
                <button
                  onClick={handleSubmit}
                  disabled={submitting || answeredCount === 0}
                  className="flex items-center gap-1.5 px-5 py-2 rounded-xl text-xs font-bold bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-500 hover:to-teal-500 disabled:opacity-50 text-white shadow-lg shadow-emerald-950/60 transition-all cursor-pointer"
                >
                  <Award className="h-4 w-4" />
                  <span>{submitting ? 'Evaluating Answers...' : 'Submit Assessment'}</span>
                </button>
              )}
            </div>
          </div>
        </div>
      ) : (
        /* QUIZ RESULTS AND EXPLANATIONS VIEW */
        result && (
          <div className="space-y-6">
            {/* Score Summary Card */}
            <div className="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#0c1328] via-[#090f1f] to-[#070b16] border border-white/[0.09] text-center space-y-4 shadow-2xl">
              <div className="inline-flex p-3 rounded-2xl bg-gradient-to-tr from-violet-600/20 to-cyan-500/20 border border-cyan-500/30 text-cyan-300 mb-1 shadow-lg shadow-violet-950/40">
                <Award className="h-10 w-10 text-cyan-300" />
              </div>

              <div>
                <span className="text-[10px] font-mono uppercase tracking-widest text-cyan-400 block mb-1">
                  Results Computed &amp; Saved
                </span>
                <div className="text-4xl sm:text-5xl font-extrabold text-white font-mono">
                  {result.score} / {result.total_questions}
                </div>
                <div className="text-xl font-bold text-emerald-400 mt-1 font-mono">
                  {result.percentage}% Accuracy
                </div>
              </div>

              <p className="text-xs sm:text-sm text-gray-300 max-w-md mx-auto leading-relaxed">
                {result.percentage >= 80
                  ? 'Outstanding performance! You have demonstrated solid foundational comprehension.'
                  : result.percentage >= 60
                  ? 'Good job! A solid score. Review the educational explanations below to reinforce tricky topics.'
                  : 'Good effort! Review the questions and detailed logic walkthroughs below to strengthen your understanding.'}
              </p>

              <div className="pt-2 flex flex-wrap items-center justify-center gap-3">
                <button
                  onClick={handleRetry}
                  className="flex items-center gap-2 px-4 py-2.5 rounded-xl bg-violet-600 hover:bg-violet-500 text-xs font-semibold text-white shadow-lg shadow-violet-950/60 transition-all cursor-pointer"
                >
                  <RotateCcw className="h-3.5 w-3.5" />
                  <span>Retake Quiz</span>
                </button>

                {setActiveTab && (
                  <button
                    onClick={() => setActiveTab('progress')}
                    className="flex items-center gap-2 px-4 py-2.5 rounded-xl bg-white/[0.05] hover:bg-white/[0.09] text-xs font-semibold text-gray-200 border border-white/[0.09] transition-all cursor-pointer"
                  >
                    <BarChart3 className="h-3.5 w-3.5 text-cyan-400" />
                    <span>View Analytics Dashboard</span>
                  </button>
                )}
              </div>
            </div>

            {/* Topic Breakdown Grid */}
            <div className="space-y-3">
              <h2 className="text-xs font-mono font-bold text-gray-300 uppercase tracking-wider">
                Topic Mastery Breakdown
              </h2>
              <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
                {Object.entries(result.topic_breakdown).map(([tName, stat]) => (
                  <div
                    key={tName}
                    className="p-3.5 rounded-xl bg-[#090f1f] border border-white/[0.07] space-y-1"
                  >
                    <span className="text-[11px] font-semibold text-gray-400 block truncate">
                      {tName}
                    </span>
                    <div className="text-lg font-bold text-white font-mono">
                      {stat.correct}/{stat.total}
                    </div>
                    <div
                      className={`text-[11px] font-mono font-bold ${
                        stat.accuracy >= 75
                          ? 'text-emerald-400'
                          : stat.accuracy >= 50
                          ? 'text-amber-400'
                          : 'text-rose-400'
                      }`}
                    >
                      {stat.accuracy}% accuracy
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Detailed Question Review List */}
            <div className="space-y-4">
              <h2 className="text-xs font-mono font-bold text-gray-300 uppercase tracking-wider flex items-center gap-2">
                <BookOpen className="h-4 w-4 text-cyan-400" />
                <span>Comprehensive Question Review ({result.results.length} Items)</span>
              </h2>

              <div className="space-y-4">
                {result.results.map((qResult, idx) => (
                  <div
                    key={qResult.question_id}
                    className={`p-5 rounded-2xl border text-xs sm:text-sm space-y-3.5 transition-all ${
                      qResult.is_correct
                        ? 'bg-[#090f1f]/90 border-emerald-500/30'
                        : 'bg-[#090f1f]/90 border-rose-500/30'
                    }`}
                  >
                    {/* Header */}
                    <div className="flex items-center justify-between text-xs font-mono">
                      <div className="flex items-center gap-2">
                        {qResult.is_correct ? (
                          <div className="flex items-center gap-1.5 font-bold text-emerald-400">
                            <CheckCircle2 className="h-4 w-4" />
                            <span>Correct</span>
                          </div>
                        ) : (
                          <div className="flex items-center gap-1.5 font-bold text-rose-400">
                            <XCircle className="h-4 w-4" />
                            <span>Incorrect</span>
                          </div>
                        )}
                        <span className="text-gray-600">•</span>
                        <span className="text-gray-400">{qResult.topic}</span>
                      </div>
                      <span className="text-[11px] text-gray-500">Q{idx + 1}</span>
                    </div>

                    {/* Question text */}
                    <p className="font-semibold text-white leading-relaxed">{qResult.question}</p>

                    {/* Options list */}
                    <div className="space-y-2 pt-1">
                      {qResult.options.map((opt, oIdx) => {
                        const isChosen = qResult.selected_option === oIdx;
                        const isCorrectOption = qResult.correct_option === oIdx;

                        let style = 'bg-[#060a16] border-white/[0.05] text-gray-400';
                        if (isCorrectOption) {
                          style = 'bg-emerald-950/40 border-emerald-500/40 text-emerald-200 font-semibold';
                        } else if (isChosen && !isCorrectOption) {
                          style = 'bg-rose-950/40 border-rose-500/40 text-rose-200';
                        }

                        return (
                          <div
                            key={oIdx}
                            className={`p-3 rounded-xl border text-xs flex items-center justify-between ${style}`}
                          >
                            <span className="font-mono">{opt}</span>
                            <div className="flex items-center gap-2 text-[11px] font-mono">
                              {isChosen && (
                                <span className="text-gray-400">
                                  (Selected)
                                </span>
                              )}
                              {isCorrectOption && (
                                <span className="text-emerald-400 font-bold">
                                  ✓ Correct answer
                                </span>
                              )}
                            </div>
                          </div>
                        );
                      })}
                    </div>

                    {/* Educational explanation card */}
                    <div className="p-3.5 rounded-xl bg-black/40 border border-white/[0.06] text-xs text-gray-300 leading-relaxed">
                      <span className="font-semibold text-cyan-300 block mb-1 font-mono text-[11px]">
                        Educational Explanation:
                      </span>
                      {qResult.explanation}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )
      )}
    </div>
  );
};
