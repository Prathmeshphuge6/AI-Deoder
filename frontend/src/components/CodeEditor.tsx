import React, { useState } from 'react';
import Editor from '@monaco-editor/react';
import { BookOpen, Code2 } from 'lucide-react';

interface CodeEditorProps {
  code: string;
  onChange: (val: string) => void;
  height?: string;
  onSelectPreset?: (code: string) => void;
}

export const CODE_PRESETS = [
  {
    name: '1. Clean Loop & Calculation',
    code: `# Calculate squares of even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = []

for n in numbers:
    if n % 2 == 0:
        squares.append(n ** 2)

print(f"Original numbers: {numbers}")
print(f"Even squares: {squares}")
print(f"Sum of squares: {sum(squares)}")
`,
  },
  {
    name: '2. Syntax Trap: Missing Colon',
    code: `# This snippet contains a syntax error for testing
def calculate_area(width, height)
    return width * height

result = calculate_area(10, 5)
print(f"Area: {result}")
`,
  },
  {
    name: '3. Logical Bug: Single Equals in If',
    code: `# Common beginner mistake: using = instead of ==
user_score = 85

if user_score = 100:
    print("Perfect score!")
else:
    print(f"Your score is {user_score}")
`,
  },
  {
    name: '4. Runtime Bug: Division by Zero',
    code: `# Demonstrates runtime exception handling
def compute_ratio(total, count):
    return total / count

students = 24
teams = 0

print("Calculating team sizes...")
ratio = compute_ratio(students, teams)
print(f"Team size: {ratio}")
`,
  },
  {
    name: '5. Functions & List Operations',
    code: `# Modular Python with functions and string methods
def format_names(names_list):
    cleaned = []
    for raw_name in names_list:
        clean = raw_name.strip().capitalize()
        cleaned.append(clean)
    return sorted(cleaned)

raw_data = ["  alice ", "BOB", "  charlie", "david  "]
formatted = format_names(raw_data)
print("Formatted student roster:")
for idx, name in enumerate(formatted, start=1):
    print(f"{idx}. {name}")
`,
  },
];

export const CodeEditor: React.FC<CodeEditorProps> = ({
  code,
  onChange,
  height = '480px',
  onSelectPreset,
}) => {
  const [useFallbackTextarea, setUseFallbackTextarea] = useState(false);

  const handlePresetChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    const selected = CODE_PRESETS.find((p) => p.name === e.target.value);
    if (selected) {
      onChange(selected.code);
      if (onSelectPreset) {
        onSelectPreset(selected.code);
      }
    }
  };

  return (
    <div className="flex flex-col rounded-2xl overflow-hidden border border-white/[0.09] bg-[#070b16] shadow-2xl">
      {/* Editor Header Bar */}
      <div className="flex flex-wrap items-center justify-between gap-2 px-4 py-2.5 bg-[#0a0f20] border-b border-white/[0.08] text-xs">
        <div className="flex items-center gap-2">
          <div className="flex items-center gap-1.5">
            <span className="h-2.5 w-2.5 rounded-full bg-rose-500/80 inline-block" />
            <span className="h-2.5 w-2.5 rounded-full bg-amber-500/80 inline-block" />
            <span className="h-2.5 w-2.5 rounded-full bg-emerald-500/80 inline-block" />
          </div>
          <span className="text-gray-300 font-mono text-[11px] ml-2 flex items-center gap-1.5">
            <Code2 className="h-3.5 w-3.5 text-cyan-400" />
            <span className="font-semibold text-white">main.py</span>
            <span className="px-1.5 py-0.2 rounded text-[10px] bg-white/[0.04] text-gray-400 border border-white/[0.06]">
              Python 3.10+
            </span>
          </span>
        </div>

        {/* Preset Selector */}
        <div className="flex items-center gap-2">
          <span className="text-gray-400 text-[11px] flex items-center gap-1 font-mono">
            <BookOpen className="h-3 w-3 text-cyan-400" />
            <span>Preset:</span>
          </span>
          <select
            onChange={handlePresetChange}
            defaultValue=""
            className="bg-[#060a16] text-gray-200 border border-white/[0.1] rounded-lg px-2.5 py-1 text-xs focus:outline-none focus:border-cyan-500/40 cursor-pointer font-sans"
          >
            <option value="" disabled>
              Load template code...
            </option>
            {CODE_PRESETS.map((p) => (
              <option key={p.name} value={p.name} className="bg-[#0a0f20]">
                {p.name}
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Editor Surface */}
      <div className="relative" style={{ height }}>
        {!useFallbackTextarea ? (
          <Editor
            height="100%"
            language="python"
            theme="vs-dark"
            value={code}
            onChange={(val) => onChange(val || '')}
            options={{
              minimap: { enabled: false },
              fontSize: 13,
              fontFamily: "'JetBrains Mono', 'Fira Code', Consolas, monospace",
              scrollBeyondLastLine: false,
              automaticLayout: true,
              tabSize: 4,
              insertSpaces: true,
              wordWrap: 'on',
              lineNumbers: 'on',
              padding: { top: 12, bottom: 12 },
              renderLineHighlight: 'line',
              roundedSelection: true,
            }}
            loading={
              <div className="flex items-center justify-center h-full text-xs font-mono text-gray-400 bg-[#070b16]">
                Initializing Monaco Editor...
              </div>
            }
          />
        ) : (
          <textarea
            value={code}
            onChange={(e) => onChange(e.target.value)}
            className="w-full h-full p-4 bg-[#070b16] text-gray-100 font-mono text-xs resize-none focus:outline-none focus:ring-1 focus:ring-cyan-500 leading-relaxed"
            spellCheck={false}
          />
        )}
      </div>

      {/* Editor Footer Bar */}
      <div className="flex items-center justify-between px-4 py-2 bg-[#0a0f20] border-t border-white/[0.08] text-[11px] text-gray-400 font-mono">
        <div className="flex items-center gap-3 text-gray-400">
          <span className="flex items-center gap-1">
            <span className="h-1.5 w-1.5 rounded-full bg-cyan-400" />
            UTF-8
          </span>
          <span>Tab: 4</span>
          <span>Python</span>
        </div>
        <div className="flex items-center gap-2">
          <span>{code.split('\n').length} lines</span>
          <span>•</span>
          <span>{code.length} chars</span>
          <button
            onClick={() => setUseFallbackTextarea(!useFallbackTextarea)}
            className="text-[10px] text-cyan-400 hover:underline ml-2 cursor-pointer"
          >
            {useFallbackTextarea ? 'Switch to Monaco' : 'Textarea Mode'}
          </button>
        </div>
      </div>
    </div>
  );
};
