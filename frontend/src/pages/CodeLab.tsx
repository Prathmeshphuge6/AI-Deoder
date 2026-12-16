import React, { useState } from 'react';
import {
  api,
  type CodeAnalyzeResponse,
  type CodeRunResponse,
  type CodeExplainResponse,
  type CodeDebugResponse,
} from '../services/api';
import { CodeEditor } from '../components/CodeEditor';
import {
  Play,
  Activity,
  Sparkles,
  Bug,
  Trash2,
  Terminal,
  CheckCircle2,
  XCircle,
  FileCode,
  ShieldAlert,
  ArrowRight,
  Copy,
  Check,
} from 'lucide-react';

interface CodeLabProps {
  initialCode?: string;
  onCodeChange?: (code: string) => void;
}

const DEFAULT_STARTER_CODE = `# Welcome to PyStudio Code Lab & Debugger
# Write or paste Python code here, then click Run or Analyze!

def calculate_grades(scores):
    grade_report = {}
    for student, score in scores.items():
        if score >= 90:
            grade = "A"
        elif score >= 80:
            grade = "B"
        elif score >= 70:
            grade = "C"
        else:
            grade = "Needs Practice"
        grade_report[student] = grade
    return grade_report

roster = {"Alex": 92, "Sam": 78, "Taylor": 85, "Jordan": 64}
results = calculate_grades(roster)

print("Grade Report:")
for name, grade in results.items():
    print(f"- {name}: {grade}")
`;

export const CodeLab: React.FC<CodeLabProps> = ({ initialCode, onCodeChange }) => {
  const [code, setCode] = useState(initialCode || DEFAULT_STARTER_CODE);
  const [activeTab, setActiveTab] = useState<'console' | 'ast' | 'debug' | 'explain'>('console');
  const [loadingAction, setLoadingAction] = useState<string | null>(null);

  // Results state
  const [runResult, setRunResult] = useState<CodeRunResponse | null>(null);
  const [analysisResult, setAnalysisResult] = useState<CodeAnalyzeResponse | null>(null);
  const [debugResult, setDebugResult] = useState<CodeDebugResponse | null>(null);
  const [explainResult, setExplainResult] = useState<CodeExplainResponse | null>(null);
  const [copiedFix, setCopiedFix] = useState(false);

  const handleCodeChange = (newCode: string) => {
    setCode(newCode);
    if (onCodeChange) {
      onCodeChange(newCode);
    }
  };

  // Run Code
  const handleRunCode = async () => {
    setLoadingAction('run');
    setActiveTab('console');
    try {
      const res = await api.runCode(code);
      setRunResult(res);
    } catch (err: any) {
      setRunResult({
        stdout: '',
        stderr: err.response?.data?.detail || err.message || 'Execution failed',
        exit_code: -1,
        execution_time_ms: 0,
        warning: '⚠️ Execution error occurred while contacting backend service.',
      });
    } finally {
      setLoadingAction(null);
    }
  };

  // Analyze Code
  const handleAnalyzeCode = async () => {
    setLoadingAction('analyze');
    setActiveTab('ast');
    try {
      const res = await api.analyzeCode(code);
      setAnalysisResult(res);
    } catch (err: any) {
      console.error(err);
    } finally {
      setLoadingAction(null);
    }
  };

  // Debug Code
  const handleDebugCode = async () => {
    setLoadingAction('debug');
    setActiveTab('debug');
    try {
      const errorCtx = runResult?.stderr || undefined;
      const res = await api.debugCode(code, errorCtx);
      setDebugResult(res);
    } catch (err: any) {
      console.error(err);
    } finally {
      setLoadingAction(null);
    }
  };

  // Explain Code
  const handleExplainCode = async () => {
    setLoadingAction('explain');
    setActiveTab('explain');
    try {
      const res = await api.explainCode(code);
      setExplainResult(res);
    } catch (err: any) {
      console.error(err);
    } finally {
      setLoadingAction(null);
    }
  };

  // Clear Output
  const handleClearOutput = () => {
    setRunResult(null);
    setAnalysisResult(null);
    setDebugResult(null);
    setExplainResult(null);
  };

  // Apply suggested fix to editor
  const handleApplyFix = () => {
    if (debugResult?.suggested_fix) {
      handleCodeChange(debugResult.suggested_fix);
      setActiveTab('console');
    }
  };

  return (
    <div className="space-y-5 max-w-7xl mx-auto">
      {/* Studio Header Toolbar */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-4 rounded-2xl bg-[#090f1f]/90 border border-white/[0.08] shadow-xl">
        <div className="flex items-center gap-3">
          <div className="h-9 w-9 rounded-xl bg-gradient-to-tr from-cyan-600 via-indigo-600 to-violet-600 flex items-center justify-center text-white shadow-md shadow-cyan-950/50">
            <Terminal className="h-4 w-4" />
          </div>
          <div>
            <h1 className="text-base sm:text-lg font-bold text-white flex items-center gap-2">
              <span>Code Lab &amp; AST Diagnostics</span>
              <span className="px-1.5 py-0.5 rounded text-[10px] font-mono bg-cyan-500/10 text-cyan-300 border border-cyan-500/20">
                Py 3.10+
              </span>
            </h1>
            <p className="text-[11px] text-gray-400">
              Isolated subprocess execution, Abstract Syntax Tree inspection, and rule-guided fixes
            </p>
          </div>
        </div>

        {/* Action Buttons Toolbar with distinct primary and secondary accents */}
        <div className="flex items-center gap-2 flex-wrap">
          {/* PRIMARY: Run Code */}
          <button
            onClick={handleRunCode}
            disabled={loadingAction !== null}
            className="flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-bold bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-500 hover:to-teal-500 text-white shadow-lg shadow-emerald-950/60 hover:shadow-emerald-600/30 disabled:opacity-50 transition-all hover:scale-[1.02] cursor-pointer"
          >
            <Play className={`h-3.5 w-3.5 fill-current ${loadingAction === 'run' ? 'animate-spin' : ''}`} />
            <span>{loadingAction === 'run' ? 'Running...' : 'Run Code'}</span>
          </button>

          {/* SECONDARY: Analyze AST */}
          <button
            onClick={handleAnalyzeCode}
            disabled={loadingAction !== null}
            className="flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-semibold bg-cyan-600/20 hover:bg-cyan-600/30 text-cyan-300 border border-cyan-500/30 disabled:opacity-50 transition-all hover:scale-[1.02] cursor-pointer"
          >
            <Activity className={`h-3.5 w-3.5 ${loadingAction === 'analyze' ? 'animate-spin' : ''}`} />
            <span>{loadingAction === 'analyze' ? 'Analyzing...' : 'Analyze AST'}</span>
          </button>

          {/* SECONDARY: Debug / Fix */}
          <button
            onClick={handleDebugCode}
            disabled={loadingAction !== null}
            className="flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-semibold bg-amber-600/20 hover:bg-amber-600/30 text-amber-300 border border-amber-500/30 disabled:opacity-50 transition-all hover:scale-[1.02] cursor-pointer"
          >
            <Bug className={`h-3.5 w-3.5 ${loadingAction === 'debug' ? 'animate-spin' : ''}`} />
            <span>{loadingAction === 'debug' ? 'Diagnosing...' : 'Debug / Fix'}</span>
          </button>

          {/* SECONDARY: Explain */}
          <button
            onClick={handleExplainCode}
            disabled={loadingAction !== null}
            className="flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-semibold bg-violet-600/20 hover:bg-violet-600/30 text-violet-300 border border-violet-500/30 disabled:opacity-50 transition-all hover:scale-[1.02] cursor-pointer"
          >
            <Sparkles className={`h-3.5 w-3.5 ${loadingAction === 'explain' ? 'animate-spin' : ''}`} />
            <span>{loadingAction === 'explain' ? 'Explaining...' : 'Explain'}</span>
          </button>

          {/* CLEAR */}
          <button
            onClick={handleClearOutput}
            className="flex items-center gap-1 px-2.5 py-2 rounded-xl text-xs font-medium text-gray-400 hover:text-gray-200 hover:bg-white/[0.05] transition-colors cursor-pointer"
            title="Clear all outputs"
          >
            <Trash2 className="h-3.5 w-3.5" />
            <span className="hidden sm:inline">Clear</span>
          </button>
        </div>
      </div>

      {/* Main Split-Pane IDE Layout */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-5">
        {/* Left Column: Editor Surface */}
        <div className="lg:col-span-7">
          <CodeEditor
            code={code}
            onChange={handleCodeChange}
            height="540px"
          />
        </div>

        {/* Right Column: Tabbed Diagnostics & Console Panel */}
        <div className="lg:col-span-5 flex flex-col rounded-2xl border border-white/[0.09] bg-[#070b16] overflow-hidden shadow-2xl h-[610px]">
          {/* Tabbed Header */}
          <div className="flex items-center border-b border-white/[0.08] bg-[#0a0f20] text-xs px-2 pt-2 gap-1 overflow-x-auto scrollbar-none">
            <button
              onClick={() => setActiveTab('console')}
              className={`flex items-center gap-1.5 px-3.5 py-2 rounded-t-lg font-mono text-xs font-medium transition-all cursor-pointer ${
                activeTab === 'console'
                  ? 'bg-[#070b16] text-cyan-300 border-t-2 border-cyan-400'
                  : 'text-gray-400 hover:text-gray-200 hover:bg-white/[0.03]'
              }`}
            >
              <Terminal className="h-3.5 w-3.5" />
              <span>Console</span>
              {runResult && (
                <span
                  className={`h-2 w-2 rounded-full ${
                    runResult.exit_code === 0 ? 'bg-emerald-400' : 'bg-rose-500'
                  }`}
                />
              )}
            </button>

            <button
              onClick={() => setActiveTab('ast')}
              className={`flex items-center gap-1.5 px-3.5 py-2 rounded-t-lg font-mono text-xs font-medium transition-all cursor-pointer ${
                activeTab === 'ast'
                  ? 'bg-[#070b16] text-cyan-300 border-t-2 border-cyan-400'
                  : 'text-gray-400 hover:text-gray-200 hover:bg-white/[0.03]'
              }`}
            >
              <Activity className="h-3.5 w-3.5" />
              <span>AST &amp; Syntax</span>
              {analysisResult && (
                <span
                  className={`h-2 w-2 rounded-full ${
                    analysisResult.is_valid ? 'bg-emerald-400' : 'bg-rose-500'
                  }`}
                />
              )}
            </button>

            <button
              onClick={() => setActiveTab('debug')}
              className={`flex items-center gap-1.5 px-3.5 py-2 rounded-t-lg font-mono text-xs font-medium transition-all cursor-pointer ${
                activeTab === 'debug'
                  ? 'bg-[#070b16] text-cyan-300 border-t-2 border-cyan-400'
                  : 'text-gray-400 hover:text-gray-200 hover:bg-white/[0.03]'
              }`}
            >
              <Bug className="h-3.5 w-3.5" />
              <span>Debug / Fix</span>
              {debugResult && <span className="h-2 w-2 rounded-full bg-amber-400" />}
            </button>

            <button
              onClick={() => setActiveTab('explain')}
              className={`flex items-center gap-1.5 px-3.5 py-2 rounded-t-lg font-mono text-xs font-medium transition-all cursor-pointer ${
                activeTab === 'explain'
                  ? 'bg-[#070b16] text-cyan-300 border-t-2 border-cyan-400'
                  : 'text-gray-400 hover:text-gray-200 hover:bg-white/[0.03]'
              }`}
            >
              <Sparkles className="h-3.5 w-3.5" />
              <span>Explanation</span>
            </button>
          </div>

          {/* Tab Content Body */}
          <div className="flex-1 overflow-y-auto p-4 space-y-4 bg-[#070b16]">
            {/* 1. CONSOLE TAB */}
            {activeTab === 'console' && (
              <div className="space-y-4">
                {/* Sandbox Warning Notice */}
                <div className="p-3 rounded-xl bg-amber-950/30 border border-amber-500/25 text-[11px] text-amber-300 flex items-start gap-2.5">
                  <ShieldAlert className="h-4 w-4 text-amber-400 shrink-0 mt-0.5" />
                  <div>
                    <span className="font-semibold block font-mono text-[10px] uppercase">
                      Local Demo Subprocess Runner
                    </span>
                    Executed in an isolated Python process with a 5s execution timeout. Docker containerization required for public multi-tenant deployments.
                  </div>
                </div>

                {runResult ? (
                  <div className="space-y-3 font-mono text-xs">
                    {/* Execution metadata bar */}
                    <div className="flex items-center justify-between text-[11px] text-gray-400 bg-[#090f20] px-3 py-1.5 rounded-lg border border-white/[0.06]">
                      <div className="flex items-center gap-2">
                        <span>Exit code:</span>
                        <span
                          className={`font-bold ${
                            runResult.exit_code === 0 ? 'text-emerald-400' : 'text-rose-400'
                          }`}
                        >
                          {runResult.exit_code}
                        </span>
                      </div>
                      <div className="text-gray-400">
                        <span>Time: {runResult.execution_time_ms} ms</span>
                      </div>
                    </div>

                    {/* Standard Output */}
                    {runResult.stdout && (
                      <div className="p-3.5 rounded-xl bg-black/60 border border-white/[0.08] shadow-inner">
                        <span className="text-[10px] uppercase font-bold text-gray-400 block mb-1">
                          Standard Output:
                        </span>
                        <pre className="text-emerald-300 whitespace-pre-wrap font-mono leading-relaxed text-xs">
                          {runResult.stdout}
                        </pre>
                      </div>
                    )}

                    {/* Standard Error / Traceback */}
                    {runResult.stderr && (
                      <div className="p-3.5 rounded-xl bg-rose-950/30 border border-rose-500/30 shadow-inner">
                        <span className="text-[10px] uppercase font-bold text-rose-400 block mb-1">
                          Standard Error / Traceback:
                        </span>
                        <pre className="text-rose-300 whitespace-pre-wrap font-mono leading-relaxed text-xs">
                          {runResult.stderr}
                        </pre>
                      </div>
                    )}

                    {!runResult.stdout && !runResult.stderr && (
                      <div className="p-4 rounded-xl bg-white/[0.02] border border-white/[0.06] text-center text-gray-400 text-xs">
                        Process terminated with code 0 (no characters printed).
                      </div>
                    )}
                  </div>
                ) : (
                  <div className="flex flex-col items-center justify-center h-64 text-center text-gray-400 text-xs">
                    <Terminal className="h-8 w-8 text-gray-500 mb-2" />
                    <p className="font-medium text-gray-300">Terminal Ready</p>
                    <p className="text-[11px] text-gray-500 max-w-xs mt-1">
                      Click <strong className="text-emerald-400">Run Code</strong> to execute your Python script in the local runner.
                    </p>
                  </div>
                )}
              </div>
            )}

            {/* 2. AST & SYNTAX TAB */}
            {activeTab === 'ast' && (
              <div className="space-y-4">
                {analysisResult ? (
                  <div className="space-y-4">
                    {/* Status header */}
                    <div
                      className={`p-3.5 rounded-xl border flex items-center gap-3 ${
                        analysisResult.is_valid
                          ? 'bg-emerald-950/30 border-emerald-500/30 text-emerald-300'
                          : 'bg-rose-950/30 border-rose-500/30 text-rose-300'
                      }`}
                    >
                      {analysisResult.is_valid ? (
                        <CheckCircle2 className="h-5 w-5 text-emerald-400 shrink-0" />
                      ) : (
                        <XCircle className="h-5 w-5 text-rose-400 shrink-0" />
                      )}
                      <div>
                        <div className="font-bold text-xs sm:text-sm">
                          {analysisResult.is_valid
                            ? 'Python AST Syntax Check Passed'
                            : 'Syntax / Compilation Errors Detected'}
                        </div>
                        <div className="text-[11px] opacity-80">
                          {analysisResult.is_valid
                            ? 'Abstract Syntax Tree parsed cleanly with zero grammar violations.'
                            : `${analysisResult.errors.length} error(s) preventing AST compilation.`}
                        </div>
                      </div>
                    </div>

                    {/* AST Structural Metrics */}
                    {analysisResult.is_valid && (
                      <div className="p-3.5 rounded-xl bg-[#090f20] border border-white/[0.08] space-y-2.5">
                        <span className="text-[10px] font-mono font-bold text-cyan-400 uppercase tracking-wider block">
                          AST Structural Metrics
                        </span>
                        <div className="grid grid-cols-2 gap-2 text-xs">
                          <div className="p-2 rounded-lg bg-black/40 border border-white/[0.06]">
                            <span className="text-gray-400 text-[11px]">Functions:</span>{' '}
                            <span className="font-semibold text-white font-mono">
                              {analysisResult.ast_summary.functions_defined.length > 0
                                ? analysisResult.ast_summary.functions_defined.join(', ')
                                : 'None'}
                            </span>
                          </div>
                          <div className="p-2 rounded-lg bg-black/40 border border-white/[0.06]">
                            <span className="text-gray-400 text-[11px]">Loops:</span>{' '}
                            <span className="font-semibold text-white font-mono">
                              {analysisResult.ast_summary.loops_count}
                            </span>
                          </div>
                          <div className="p-2 rounded-lg bg-black/40 border border-white/[0.06]">
                            <span className="text-gray-400 text-[11px]">Conditionals:</span>{' '}
                            <span className="font-semibold text-white font-mono">
                              {analysisResult.ast_summary.conditionals_count}
                            </span>
                          </div>
                          <div className="p-2 rounded-lg bg-black/40 border border-white/[0.06]">
                            <span className="text-gray-400 text-[11px]">Total AST Nodes:</span>{' '}
                            <span className="font-semibold text-white font-mono">
                              {analysisResult.ast_summary.nodes_count}
                            </span>
                          </div>
                        </div>
                      </div>
                    )}

                    {/* Syntax Errors List */}
                    {analysisResult.errors.length > 0 && (
                      <div className="space-y-2">
                        <span className="text-[10px] font-mono font-bold text-rose-400 uppercase tracking-wider block">
                          Syntax Diagnostics ({analysisResult.errors.length})
                        </span>
                        {analysisResult.errors.map((err, idx) => (
                          <div
                            key={idx}
                            className="p-3.5 rounded-xl bg-rose-950/25 border border-rose-500/30 text-xs space-y-2"
                          >
                            <div className="flex items-center justify-between font-semibold text-rose-300">
                              <span>{err.error_type}</span>
                              <span className="font-mono text-[11px] bg-rose-900/60 px-2 py-0.5 rounded border border-rose-500/30">
                                Line {err.line ?? '?'}, Col {err.column ?? '?'}
                              </span>
                            </div>
                            <p className="text-gray-200">{err.message}</p>
                            <div className="p-2.5 rounded-lg bg-rose-950/40 text-[11px] text-rose-200 border border-rose-500/20">
                              <span className="font-semibold text-rose-300">Educational Hint: </span>
                              {err.suggestion}
                            </div>
                          </div>
                        ))}
                      </div>
                    )}

                    {/* Beginner Traps / Semantic Warnings */}
                    {analysisResult.warnings.length > 0 && (
                      <div className="space-y-2">
                        <span className="text-[10px] font-mono font-bold text-amber-400 uppercase tracking-wider block">
                          Semantic Hints &amp; Style Warnings
                        </span>
                        {analysisResult.warnings.map((warn, idx) => (
                          <div
                            key={idx}
                            className="p-3 rounded-xl bg-amber-950/20 border border-amber-500/25 text-xs space-y-1"
                          >
                            <div className="flex items-center justify-between font-semibold text-amber-300">
                              <span>{warn.error_type}</span>
                              <span className="text-[10px] font-mono text-gray-400">Line {warn.line}</span>
                            </div>
                            <p className="text-gray-300 text-[11px]">{warn.message}</p>
                            <p className="text-amber-200 text-[11px] font-medium">{warn.suggestion}</p>
                          </div>
                        ))}
                      </div>
                    )}
                  </div>
                ) : (
                  <div className="flex flex-col items-center justify-center h-64 text-center text-gray-400 text-xs">
                    <Activity className="h-8 w-8 text-gray-500 mb-2" />
                    <p className="font-medium text-gray-300">AST Analysis Ready</p>
                    <p className="text-[11px] text-gray-500 max-w-xs mt-1">
                      Click <strong className="text-cyan-400">Analyze AST</strong> to inspect code structure and catch syntax pitfalls without executing.
                    </p>
                  </div>
                )}
              </div>
            )}

            {/* 3. DEBUG & SUGGEST FIX TAB */}
            {activeTab === 'debug' && (
              <div className="space-y-4">
                {debugResult ? (
                  <div className="space-y-4 text-xs">
                    {/* Diagnosis Card */}
                    <div className="p-3.5 rounded-xl bg-[#090f20] border border-white/[0.08] space-y-2.5">
                      <div className="flex items-center justify-between">
                        <span className="font-bold text-amber-400 flex items-center gap-1.5 font-mono">
                          <Bug className="h-4 w-4" />
                          {debugResult.bug_type}
                        </span>
                        <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-white/[0.05] text-gray-300 border border-white/[0.08]">
                          {debugResult.mode === 'gemini' ? 'Gemini AI' : 'Rule Engine'}
                        </span>
                      </div>
                      <p className="text-gray-200 leading-relaxed">{debugResult.analysis}</p>
                      <div className="p-2.5 rounded-lg bg-black/40 border border-white/[0.06] text-gray-300 text-[11px]">
                        <span className="font-semibold text-cyan-300 block mb-0.5">Why this fix works:</span>
                        {debugResult.explanation}
                      </div>
                    </div>

                    {/* Suggested Fix Code Preview with Review & Apply Button */}
                    <div className="rounded-xl overflow-hidden border border-white/[0.09] bg-[#070b16]">
                      <div className="flex items-center justify-between px-3 py-2 bg-[#0b1022] border-b border-white/[0.08] text-[11px] font-mono">
                        <span className="font-bold text-emerald-400 flex items-center gap-1">
                          <FileCode className="h-3.5 w-3.5" />
                          Proposed Solution
                        </span>
                        <button
                          onClick={() => {
                            navigator.clipboard.writeText(debugResult.suggested_fix);
                            setCopiedFix(true);
                            setTimeout(() => setCopiedFix(false), 2000);
                          }}
                          className="flex items-center gap-1 px-2 py-0.5 rounded bg-white/[0.04] hover:bg-white/[0.08] text-gray-300 cursor-pointer"
                        >
                          {copiedFix ? <Check className="h-3 w-3 text-emerald-400" /> : <Copy className="h-3 w-3" />}
                          <span>{copiedFix ? 'Copied' : 'Copy'}</span>
                        </button>
                      </div>

                      <pre className="p-3.5 overflow-x-auto font-mono text-xs text-cyan-100 max-h-56 leading-relaxed bg-[#070b16]">
                        <code>{debugResult.suggested_fix}</code>
                      </pre>

                      <div className="p-3 bg-[#0a0f20] border-t border-white/[0.08] flex items-center justify-between gap-3">
                        <span className="text-[11px] text-gray-400 font-mono">
                          Review before applying:
                        </span>
                        <button
                          onClick={handleApplyFix}
                          className="flex items-center gap-1.5 px-3.5 py-1.5 rounded-xl bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-500 hover:to-teal-500 text-white font-semibold text-xs shadow-md shadow-emerald-950/60 transition-all cursor-pointer"
                        >
                          <span>Replace Editor Code</span>
                          <ArrowRight className="h-3.5 w-3.5" />
                        </button>
                      </div>
                    </div>
                  </div>
                ) : (
                  <div className="flex flex-col items-center justify-center h-64 text-center text-gray-400 text-xs">
                    <Bug className="h-8 w-8 text-gray-500 mb-2" />
                    <p className="font-medium text-gray-300">Intelligent Debugger Ready</p>
                    <p className="text-[11px] text-gray-500 max-w-xs mt-1">
                      Click <strong className="text-amber-400">Debug / Fix</strong> to identify common traps (missing colons, `=` vs `==`, zero division) and view proposed repairs.
                    </p>
                  </div>
                )}
              </div>
            )}

            {/* 4. EXPLANATION TAB */}
            {activeTab === 'explain' && (
              <div className="space-y-4 text-xs">
                {explainResult ? (
                  <div className="space-y-3">
                    <div className="flex items-center justify-between text-[11px] text-gray-400 font-mono">
                      <span className="font-semibold text-violet-400 flex items-center gap-1">
                        <Sparkles className="h-3.5 w-3.5" />
                        Code Logic Walkthrough
                      </span>
                      <span className="px-2 py-0.5 rounded bg-white/[0.04]">
                        {explainResult.mode === 'gemini' ? 'Gemini 2.5 Flash' : 'Demo Engine'}
                      </span>
                    </div>

                    <div className="p-4 rounded-xl bg-[#090f20] border border-white/[0.08] whitespace-pre-wrap leading-relaxed text-gray-200">
                      {explainResult.explanation}
                    </div>

                    {explainResult.breakdown && explainResult.breakdown.length > 0 && (
                      <div className="space-y-2">
                        {explainResult.breakdown.map((sec, idx) => (
                          <div
                            key={idx}
                            className="p-3 rounded-xl bg-black/40 border border-white/[0.06]"
                          >
                            <span className="font-bold text-cyan-300 block mb-1">
                              {sec.section}
                            </span>
                            <p className="text-gray-300 text-[11px] leading-relaxed">
                              {sec.text}
                            </p>
                          </div>
                        ))}
                      </div>
                    )}
                  </div>
                ) : (
                  <div className="flex flex-col items-center justify-center h-64 text-center text-gray-400 text-xs">
                    <Sparkles className="h-8 w-8 text-gray-500 mb-2" />
                    <p className="font-medium text-gray-300">Pedagogical Walkthrough Ready</p>
                    <p className="text-[11px] text-gray-500 max-w-xs mt-1">
                      Click <strong className="text-violet-400">Explain</strong> to generate beginner-friendly step-by-step logic breakdown.
                    </p>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
