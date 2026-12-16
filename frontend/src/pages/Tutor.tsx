import React, { useState, useRef, useEffect } from 'react';
import { api, type TutorChatRequest } from '../services/api';
import {
  Sparkles,
  Send,
  Copy,
  Check,
  Terminal,
  RefreshCw,
  Code2,
  Bot,
  Zap,
} from 'lucide-react';

interface TutorProps {
  initialTopic?: string;
  onSendCodeToLab?: (code: string) => void;
  setActiveTab?: (tab: string) => void;
}

interface MessageItem {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  mode?: 'gemini' | 'demo';
  codeExamples?: string[];
  suggestedTopics?: string[];
  timestamp: string;
}

const STARTER_PROMPTS = [
  'Explain how for loops work with range()',
  'What is the difference between = and == in Python?',
  'How do I define a function with default arguments?',
  'Why does accessing my_list[10] raise an IndexError?',
  'Can you show a clean example of list comprehension?',
];

export const Tutor: React.FC<TutorProps> = ({
  initialTopic = 'Variables and Data Types',
  onSendCodeToLab,
  setActiveTab,
}) => {
  const [topic, setTopic] = useState(initialTopic);
  const [experienceLevel, setExperienceLevel] = useState('Beginner');
  const [inputMessage, setInputMessage] = useState('');
  const [loading, setLoading] = useState(false);
  const [copiedCodeIndex, setCopiedCodeIndex] = useState<string | null>(null);

  const [messages, setMessages] = useState<MessageItem[]>([
    {
      id: 'welcome-1',
      role: 'assistant',
      content: `Hello Alex! I'm your **AI Python Programming Tutor**.

I adapt explanations to your experience level (**${experienceLevel}**) and target topic (**${topic}**).

Feel free to ask any question:
- Explain syntax or language concepts
- Clarify error messages and tracebacks
- Request step-by-step examples with explanations
- Paste broken code snippets for walkthroughs`,
      mode: 'demo',
      timestamp: 'Just now',
    },
  ]);

  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, loading]);

  const handleSendMessage = async (msgText?: string) => {
    const textToSend = (msgText || inputMessage).trim();
    if (!textToSend || loading) return;

    const userMsg: MessageItem = {
      id: `user-${Date.now()}`,
      role: 'user',
      content: textToSend,
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    };

    setMessages((prev) => [...prev, userMsg]);
    setInputMessage('');
    setLoading(true);

    try {
      const historyPayload = messages.slice(-6).map((m) => ({
        role: m.role,
        content: m.content,
      }));

      const payload: TutorChatRequest = {
        message: textToSend,
        topic,
        experience_level: experienceLevel,
        student_name: 'Alex Rivera',
        history: historyPayload,
      };

      const res = await api.tutorChat(payload);

      const botMsg: MessageItem = {
        id: `assistant-${Date.now()}`,
        role: 'assistant',
        content: res.response,
        mode: res.mode,
        suggestedTopics: res.suggested_topics,
        codeExamples: res.code_examples,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      };

      setMessages((prev) => [...prev, botMsg]);
    } catch (err: any) {
      console.error('Chat error:', err);
      const errorMsg: MessageItem = {
        id: `error-${Date.now()}`,
        role: 'assistant',
        content: '⚠️ Failed to connect to AI tutor service. Please check that the backend server is running.',
        mode: 'demo',
        timestamp: 'Just now',
      };
      setMessages((prev) => [...prev, errorMsg]);
    } finally {
      setLoading(false);
    }
  };

  const copyToClipboard = (text: string, id: string) => {
    navigator.clipboard.writeText(text);
    setCopiedCodeIndex(id);
    setTimeout(() => setCopiedCodeIndex(null), 2000);
  };

  const handleSendToCodeLab = (code: string) => {
    if (onSendCodeToLab) {
      onSendCodeToLab(code);
    }
    if (setActiveTab) {
      setActiveTab('codelab');
    }
  };

  const renderFormattedContent = (content: string, msgId: string) => {
    // Split by markdown code blocks
    const parts = content.split(/(```[\s\S]*?```)/g);

    return (
      <div className="space-y-3 text-xs sm:text-sm leading-relaxed text-gray-200">
        {parts.map((part, index) => {
          if (part.startsWith('```')) {
            const raw = part.replace(/^```[a-z]*\n?/i, '').replace(/```$/, '');
            const blockId = `${msgId}-code-${index}`;
            return (
              <div
                key={index}
                className="my-3 rounded-xl overflow-hidden border border-white/[0.09] bg-[#070b16] shadow-xl"
              >
                <div className="flex items-center justify-between px-3.5 py-2 bg-[#0b1022] border-b border-white/[0.08] text-[11px] font-mono">
                  <span className="flex items-center gap-1.5 text-cyan-300">
                    <Code2 className="h-3.5 w-3.5 text-cyan-400" />
                    <span>python</span>
                  </span>
                  <div className="flex items-center gap-2">
                    <button
                      onClick={() => copyToClipboard(raw, blockId)}
                      className="flex items-center gap-1 px-2.5 py-1 rounded-md bg-white/[0.04] hover:bg-white/[0.08] text-gray-300 transition-colors cursor-pointer"
                      title="Copy snippet"
                    >
                      {copiedCodeIndex === blockId ? (
                        <>
                          <Check className="h-3 w-3 text-emerald-400" />
                          <span className="text-emerald-400 font-mono text-[10px]">Copied</span>
                        </>
                      ) : (
                        <>
                          <Copy className="h-3 w-3 text-gray-400" />
                          <span className="font-mono text-[10px]">Copy</span>
                        </>
                      )}
                    </button>
                    <button
                      onClick={() => handleSendToCodeLab(raw)}
                      className="flex items-center gap-1 px-2.5 py-1 rounded-md bg-cyan-500/15 hover:bg-cyan-500/25 text-cyan-300 border border-cyan-500/30 transition-colors cursor-pointer"
                      title="Open in Code Lab"
                    >
                      <Terminal className="h-3 w-3 text-cyan-400" />
                      <span className="font-mono text-[10px]">Test in Lab</span>
                    </button>
                  </div>
                </div>
                <pre className="p-4 overflow-x-auto text-xs font-mono text-cyan-100 bg-[#070b16] leading-relaxed">
                  <code>{raw}</code>
                </pre>
              </div>
            );
          }

          // Render normal paragraphs with line break handling and bold parsing
          return (
            <div key={index} className="whitespace-pre-wrap leading-relaxed">
              {part}
            </div>
          );
        })}
      </div>
    );
  };

  return (
    <div className="flex flex-col h-[calc(100vh-125px)] max-w-6xl mx-auto rounded-2xl border border-white/[0.09] bg-[#070c1a]/95 overflow-hidden shadow-2xl">
      {/* Studio Tutor Top Toolbar */}
      <div className="p-3.5 sm:p-4 bg-[#090f20] border-b border-white/[0.08] flex flex-wrap items-center justify-between gap-3">
        <div className="flex items-center gap-3">
          <div className="h-9 w-9 rounded-xl bg-gradient-to-tr from-violet-600 via-indigo-600 to-cyan-500 flex items-center justify-center text-white shadow-md shadow-violet-950/50">
            <Sparkles className="h-4 w-4 text-cyan-200" />
          </div>
          <div>
            <h2 className="text-sm font-bold text-white flex items-center gap-2">
              <span>Adaptive AI Tutor</span>
              <span className="px-1.5 py-0.5 rounded text-[10px] font-mono bg-violet-500/15 text-violet-300 border border-violet-500/25">
                v2.0
              </span>
            </h2>
            <p className="text-[11px] text-gray-400">Contextual pedagogy &amp; step-by-step code explanations</p>
          </div>
        </div>

        {/* Filter Selectors & Reset */}
        <div className="flex items-center gap-2.5 flex-wrap">
          {/* Topic Selector */}
          <div className="flex items-center gap-1.5 text-xs text-gray-400 bg-[#060a16] px-2.5 py-1.5 rounded-xl border border-white/[0.08]">
            <span className="text-gray-500 text-[11px] font-mono">Topic:</span>
            <select
              value={topic}
              onChange={(e) => setTopic(e.target.value)}
              className="bg-transparent text-gray-200 text-xs focus:outline-none cursor-pointer font-medium"
            >
              <option value="Variables and Data Types" className="bg-[#0b1022]">Variables &amp; Types</option>
              <option value="Operators" className="bg-[#0b1022]">Operators &amp; Math</option>
              <option value="Conditions" className="bg-[#0b1022]">Conditions &amp; Branching</option>
              <option value="Loops" className="bg-[#0b1022]">For &amp; While Loops</option>
              <option value="Functions" className="bg-[#0b1022]">Functions &amp; Scope</option>
              <option value="Lists" className="bg-[#0b1022]">Lists &amp; Tuples</option>
              <option value="Strings" className="bg-[#0b1022]">Strings &amp; Text</option>
              <option value="Basic errors" className="bg-[#0b1022]">Errors &amp; Debugging</option>
            </select>
          </div>

          {/* Level Selector */}
          <div className="flex items-center gap-1.5 text-xs text-gray-400 bg-[#060a16] px-2.5 py-1.5 rounded-xl border border-white/[0.08]">
            <span className="text-gray-500 text-[11px] font-mono">Level:</span>
            <select
              value={experienceLevel}
              onChange={(e) => setExperienceLevel(e.target.value)}
              className="bg-transparent text-gray-200 text-xs focus:outline-none cursor-pointer font-medium"
            >
              <option value="Beginner" className="bg-[#0b1022]">Beginner</option>
              <option value="Intermediate" className="bg-[#0b1022]">Intermediate</option>
              <option value="Advanced" className="bg-[#0b1022]">Advanced</option>
            </select>
          </div>

          <button
            onClick={() =>
              setMessages([
                {
                  id: 'reset',
                  role: 'assistant',
                  content: `Conversation refreshed. How can I assist you with **${topic}** today?`,
                  mode: 'demo',
                  timestamp: 'Just now',
                },
              ])
            }
            className="p-2 text-gray-400 hover:text-gray-200 rounded-xl hover:bg-white/[0.06] border border-white/[0.06] transition-colors cursor-pointer"
            title="Reset conversation"
          >
            <RefreshCw className="h-3.5 w-3.5" />
          </button>
        </div>
      </div>

      {/* Suggested Prompt Chips */}
      <div className="px-4 py-2 bg-[#060a14] border-b border-white/[0.06] flex items-center gap-2 overflow-x-auto text-xs scrollbar-none">
        <span className="text-[10px] font-mono font-semibold text-gray-500 uppercase shrink-0 flex items-center gap-1">
          <Zap className="h-3 w-3 text-cyan-400" />
          Suggested:
        </span>
        {STARTER_PROMPTS.map((prompt, idx) => (
          <button
            key={idx}
            onClick={() => handleSendMessage(prompt)}
            className="px-2.5 py-1 rounded-full bg-white/[0.03] hover:bg-violet-600/20 hover:text-cyan-300 text-gray-400 text-[11px] shrink-0 transition-all border border-white/[0.06] hover:border-violet-500/30 cursor-pointer"
          >
            {prompt}
          </button>
        ))}
      </div>

      {/* Messages Scroll Area */}
      <div className="flex-1 overflow-y-auto p-4 sm:p-6 space-y-5 bg-[#060913]/60">
        {messages.map((msg) => (
          <div
            key={msg.id}
            className={`flex gap-3 sm:gap-4 ${
              msg.role === 'user' ? 'justify-end' : 'justify-start'
            }`}
          >
            {/* Avatar for assistant */}
            {msg.role === 'assistant' && (
              <div className="h-8 w-8 rounded-xl bg-gradient-to-tr from-violet-600 to-indigo-600 flex items-center justify-center text-white shrink-0 shadow-lg shadow-violet-950/60 border border-white/10">
                <Bot className="h-4 w-4 text-cyan-300" />
              </div>
            )}

            {/* Bubble */}
            <div
              className={`max-w-[88%] sm:max-w-[78%] rounded-2xl p-4 sm:p-5 shadow-xl transition-all ${
                msg.role === 'user'
                  ? 'bg-gradient-to-br from-violet-600 to-indigo-600 text-white rounded-br-none border border-violet-400/30 shadow-violet-950/40'
                  : 'bg-[#090f1f]/95 border border-white/[0.09] text-gray-200 rounded-bl-none shadow-black/40'
              }`}
            >
              {/* Header inside bubble */}
              <div className="flex items-center justify-between gap-3 mb-2.5 pb-2 border-b border-white/[0.06] text-[11px]">
                <span className="font-semibold text-gray-300 flex items-center gap-1.5">
                  {msg.role === 'user' ? (
                    <>
                      <span>You (Alex)</span>
                    </>
                  ) : (
                    <>
                      <Sparkles className="h-3 w-3 text-cyan-400" />
                      <span>AI Python Tutor</span>
                    </>
                  )}
                </span>
                <div className="flex items-center gap-2">
                  {msg.mode && (
                    <span
                      className={`px-1.5 py-0.5 rounded text-[10px] font-mono font-medium ${
                        msg.mode === 'gemini'
                          ? 'bg-emerald-950/60 text-emerald-300 border border-emerald-500/30'
                          : 'bg-amber-950/60 text-amber-300 border border-amber-500/30'
                      }`}
                    >
                      {msg.mode === 'gemini' ? 'Gemini 2.5 Flash' : 'Demo Engine'}
                    </span>
                  )}
                  <span className="text-gray-500 font-mono text-[10px]">{msg.timestamp}</span>
                </div>
              </div>

              {/* Message Content */}
              {renderFormattedContent(msg.content, msg.id)}

              {/* Follow-up suggestions */}
              {msg.suggestedTopics && msg.suggestedTopics.length > 0 && (
                <div className="mt-4 pt-3 border-t border-white/[0.06] flex flex-wrap items-center gap-2">
                  <span className="text-[10px] font-mono uppercase text-gray-400">Related topics:</span>
                  {msg.suggestedTopics.map((top, idx) => (
                    <button
                      key={idx}
                      onClick={() => handleSendMessage(`Can you explain ${top} with a beginner-friendly code example?`)}
                      className="px-2 py-0.5 rounded-lg text-[11px] bg-white/[0.04] hover:bg-cyan-500/15 hover:text-cyan-300 text-gray-300 border border-white/[0.08] transition-colors cursor-pointer"
                    >
                      {top}
                    </button>
                  ))}
                </div>
              )}
            </div>

            {/* Avatar for user */}
            {msg.role === 'user' && (
              <div className="h-8 w-8 rounded-xl bg-gradient-to-tr from-cyan-600 to-blue-600 flex items-center justify-center text-white shrink-0 shadow-lg shadow-cyan-950/60 border border-white/10 font-mono text-xs font-bold">
                AR
              </div>
            )}
          </div>
        ))}

        {/* Loading Indicator */}
        {loading && (
          <div className="flex gap-3 items-center text-gray-400 text-xs">
            <div className="h-8 w-8 rounded-xl bg-gradient-to-tr from-violet-600 to-indigo-600 flex items-center justify-center text-white shrink-0 border border-white/10 shadow-md">
              <Sparkles className="h-4 w-4 animate-spin text-cyan-300" />
            </div>
            <div className="p-3.5 rounded-2xl bg-[#090f1f] border border-white/[0.08] flex items-center gap-2.5 shadow-lg">
              <div className="h-2 w-2 rounded-full bg-cyan-400 animate-bounce" />
              <div
                className="h-2 w-2 rounded-full bg-violet-400 animate-bounce"
                style={{ animationDelay: '0.15s' }}
              />
              <div
                className="h-2 w-2 rounded-full bg-emerald-400 animate-bounce"
                style={{ animationDelay: '0.3s' }}
              />
              <span className="ml-1 text-gray-400 font-mono text-[11px]">Generating pedagogical explanation...</span>
            </div>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* Chat Input Bar */}
      <div className="p-3.5 sm:p-4 bg-[#090f20] border-t border-white/[0.08]">
        <form
          onSubmit={(e) => {
            e.preventDefault();
            handleSendMessage();
          }}
          className="flex items-center gap-2 max-w-5xl mx-auto"
        >
          <div className="relative flex-1">
            <input
              type="text"
              value={inputMessage}
              onChange={(e) => setInputMessage(e.target.value)}
              placeholder={`Ask about ${topic}, explain tricky syntax, or paste broken code...`}
              className="w-full bg-[#060a16] border border-white/[0.1] rounded-xl px-4 py-3 text-xs sm:text-sm text-gray-100 placeholder-gray-500 focus:outline-none focus:border-cyan-500/50 focus:ring-1 focus:ring-cyan-500/30 transition-all shadow-inner font-sans"
              disabled={loading}
            />
          </div>
          <button
            type="submit"
            disabled={loading || !inputMessage.trim()}
            className="px-4 sm:px-5 py-3 rounded-xl bg-gradient-to-r from-violet-600 to-cyan-600 hover:from-violet-500 hover:to-cyan-500 disabled:opacity-40 disabled:cursor-not-allowed text-white font-medium text-xs sm:text-sm flex items-center gap-2 shadow-lg shadow-violet-950/60 transition-all cursor-pointer"
          >
            <span>Send</span>
            <Send className="h-3.5 w-3.5" />
          </button>
        </form>
      </div>
    </div>
  );
};
