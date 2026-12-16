import os
import re
from typing import List, Dict, Any, Tuple
import httpx
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

DEFAULT_MODEL = "gemini-2.5-flash"


class AIService:

    @staticmethod
    def get_api_key() -> str:
        return os.getenv("GEMINI_API_KEY", "").strip()

    @staticmethod
    def get_model() -> str:
        return os.getenv("GEMINI_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL

    @staticmethod
    def is_gemini_active() -> bool:
        key = AIService.get_api_key()
        return bool(key and key != "your_gemini_api_key_here")

    @classmethod
    async def chat_tutor(
        cls,
        message: str,
        topic: str = "General Python",
        experience_level: str = "Beginner",
        history: List[Dict[str, str]] = None
    ) -> Dict[str, Any]:
        """Tutor chat endpoint logic using Gemini or rule-based Demo Mode."""
        api_key = cls.get_api_key()
        model = cls.get_model()

        if cls.is_gemini_active():
            try:
                system_instruction = (
                    f"You are an encouraging, expert Python programming tutor helping a {experience_level} student "
                    f"focusing on '{topic}'. Provide clear, pedagogical explanations, breakdown concepts step-by-step, "
                    f"and provide short, illustrative Python code examples. Keep explanations engaging and easy to understand."
                )

                contents = []
                if history:
                    for item in history[-6:]:
                        role = "user" if item.get("role") == "user" else "model"
                        contents.append({"role": role, "parts": [{"text": item.get("content", "")}]})
                
                # Add current message
                contents.append({"role": "user", "parts": [{"text": f"Topic: {topic}\nLevel: {experience_level}\nQuestion: {message}"}]})

                url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
                payload = {
                    "contents": contents,
                    "systemInstruction": {"parts": [{"text": system_instruction}]},
                    "generationConfig": {"temperature": 0.7, "maxOutputTokens": 1024}
                }

                async with httpx.AsyncClient(timeout=20.0) as client:
                    resp = await client.post(url, json=payload)
                    if resp.status_code == 200:
                        data = resp.json()
                        candidates = data.get("candidates", [])
                        if candidates and "content" in candidates[0]:
                            parts = candidates[0]["content"].get("parts", [])
                            if parts:
                                text = parts[0].get("text", "")
                                return {
                                    "response": text,
                                    "mode": "gemini",
                                    "suggested_topics": cls._extract_suggested_topics(message, topic),
                                    "code_examples": cls._extract_code_snippets(text)
                                }
            except Exception as e:
                # If Gemini request fails, fall back to demo mode with note
                demo_res = cls._demo_tutor_response(message, topic, experience_level)
                demo_res["response"] = (
                    f"⚠️ [Gemini API call failed: {str(e)}]\n\n"
                    f"Switched to Demo Mode:\n\n{demo_res['response']}"
                )
                return demo_res

        # Demo mode when no API key configured
        return cls._demo_tutor_response(message, topic, experience_level)

    @classmethod
    async def explain_code(
        cls,
        code: str,
        topic: str = "General",
        level: str = "Beginner"
    ) -> Dict[str, Any]:
        """Explain Python code snippet."""
        api_key = cls.get_api_key()
        model = cls.get_model()

        if cls.is_gemini_active():
            try:
                prompt = (
                    f"Please explain the following Python code for a {level} programmer.\n\n"
                    f"Code:\n```python\n{code}\n```\n\n"
                    f"Provide:\n1. A clear high-level summary of what the code does.\n"
                    f"2. A breakdown of key lines and concepts.\n"
                    f"3. Practical tips or improvements."
                )
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
                payload = {
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"temperature": 0.4, "maxOutputTokens": 1024}
                }
                async with httpx.AsyncClient(timeout=20.0) as client:
                    resp = await client.post(url, json=payload)
                    if resp.status_code == 200:
                        data = resp.json()
                        text = data["candidates"][0]["content"]["parts"][0]["text"]
                        return {
                            "explanation": text,
                            "breakdown": [
                                {"section": "Summary", "text": "AI generated explanation based on live Gemini model analysis."},
                                {"section": "Full Analysis", "text": text}
                            ],
                            "mode": "gemini"
                        }
            except Exception:
                pass

        # Demo mode code explanation
        return cls._demo_explain_code(code)

    @classmethod
    async def debug_code(
        cls,
        code: str,
        error_context: str = None
    ) -> Dict[str, Any]:
        """Debug and suggest a fix for code."""
        api_key = cls.get_api_key()
        model = cls.get_model()

        if cls.is_gemini_active():
            try:
                prompt = (
                    f"You are an expert Python debugging assistant. Find any bugs, syntax errors, or logical flaws in this code.\n\n"
                    f"Code:\n```python\n{code}\n```\n\n"
                    f"Error context (if any): {error_context or 'None reported'}\n\n"
                    f"Provide your answer formatted with:\n"
                    f"BUG_TYPE: <concise bug category>\n"
                    f"ANALYSIS: <explanation of what went wrong and why>\n"
                    f"CORRECTED_CODE:\n```python\n<full corrected code>\n```\n"
                    f"EXPLANATION: <how the fix addresses the issue>"
                )
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
                payload = {
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"temperature": 0.2, "maxOutputTokens": 1024}
                }
                async with httpx.AsyncClient(timeout=20.0) as client:
                    resp = await client.post(url, json=payload)
                    if resp.status_code == 200:
                        data = resp.json()
                        raw_text = data["candidates"][0]["content"]["parts"][0]["text"]
                        return cls._parse_gemini_debug_response(raw_text, code)
            except Exception:
                pass

        # Demo mode debugging
        return cls._demo_debug_code(code, error_context)

    # --- Rule-Based Demo Mode Generators ---

    @classmethod
    def _demo_tutor_response(cls, message: str, topic: str, level: str) -> Dict[str, Any]:
        msg_lower = message.lower()
        badge = "💡 [DEMO MODE: Rule-based tutor response (Configure GEMINI_API_KEY in backend/.env for generative responses)]\n\n"

        if "for loop" in msg_lower or "loop" in msg_lower or "while" in msg_lower:
            text = (
                f"{badge}### Mastering Loops in Python ({level} Level)\n\n"
                "In Python, loops let you repeat actions without copy-pasting code.\n\n"
                "#### 1. The `for` Loop (Best for iterating over sequences)\n"
                "Use a `for` loop when you have a known collection, list, or number of iterations (using `range()`):\n\n"
                "```python\n"
                "# Iterate over numbers 0 to 4\n"
                "for i in range(5):\n"
                "    print(f'Iteration: {i}')\n\n"
                "# Iterate over items in a list\n"
                "fruits = ['apple', 'banana', 'cherry']\n"
                "for fruit in fruits:\n"
                "    print(f'Delicious {fruit}')\n"
                "```\n\n"
                "#### 2. The `while` Loop (Repeats while a condition is True)\n"
                "Use `while` when you need to loop until a condition changes:\n\n"
                "```python\n"
                "counter = 0\n"
                "while counter < 3:\n"
                "    print(f'Count is {counter}')\n"
                "    counter += 1  # Crucial: update condition to avoid infinite loops!\n"
                "```\n\n"
                "**Common Beginner Pitfall:** Forgetting to update your counter variable, causing an infinite loop!"
            )
            snippets = [
                "for i in range(5):\n    print(i)",
                "fruits = ['apple', 'banana', 'cherry']\nfor f in fruits:\n    print(f)"
            ]
        elif "function" in msg_lower or "def" in msg_lower or "return" in msg_lower:
            text = (
                f"{badge}### Understanding Functions in Python\n\n"
                "Functions are reusable blocks of code that take inputs, perform operations, and return results.\n\n"
                "#### Syntax Blueprint:\n"
                "```python\n"
                "def function_name(parameter1, parameter2):\n"
                "    # Code to execute\n"
                "    result = parameter1 + parameter2\n"
                "    return result\n"
                "```\n\n"
                "#### Working Example:\n"
                "```python\n"
                "def calculate_discount(price, discount_percent=10):\n"
                "    discount_amount = price * (discount_percent / 100)\n"
                "    return price - discount_amount\n\n"
                "final_price = calculate_discount(100, 20)\n"
                "print(f'Final Price: ${final_price}')  # Output: $80.0\n"
                "```\n\n"
                "**Key Rules:**\n"
                "1. Always remember the colon `:` after `def name():`\n"
                "2. Indent the function body by 4 spaces.\n"
                "3. Use `return` to pass values back to caller."
            )
            snippets = [
                "def greet(name):\n    return f'Hello, {name}!'\n\nprint(greet('Coder'))"
            ]
        elif "list" in msg_lower or "array" in msg_lower or "append" in msg_lower:
            text = (
                f"{badge}### Working with Python Lists\n\n"
                "Lists in Python are ordered, mutable sequences enclosed in square brackets `[]`.\n\n"
                "#### Essential Operations:\n"
                "```python\n"
                "scores = [85, 92, 78, 90]\n\n"
                "# 1. Adding items\n"
                "scores.append(95)\n\n"
                "# 2. Accessing by index (0-based)\n"
                "first = scores[0]   # 85\n"
                "last = scores[-1]   # 95 (negative index counts from end)\n\n"
                "# 3. Slicing lists\n"
                "top_two = scores[:2] # [85, 92]\n\n"
                "# 4. Built-in functions\n"
                "print(f'Total: {sum(scores)}, Highest: {max(scores)}, Length: {len(scores)}')\n"
                "```\n\n"
                "**Watch out for IndexError:** Attempting to access an index that doesn't exist (e.g. `scores[10]`) raises `IndexError`!"
            )
            snippets = [
                "nums = [1, 2, 3]\nnums.append(4)\nprint(nums)"
            ]
        elif "if" in msg_lower or "condition" in msg_lower or "else" in msg_lower:
            text = (
                f"{badge}### Conditional Logic: `if`, `elif`, and `else`\n\n"
                "Conditions allow your program to make decisions.\n\n"
                "```python\n"
                "score = 85\n\n"
                "if score >= 90:\n"
                "    print('Grade: A')\n"
                "elif score >= 80:\n"
                "    print('Grade: B')\n"
                "elif score >= 70:\n"
                "    print('Grade: C')\n"
                "else:\n"
                "    print('Grade: Keep practicing!')\n"
                "```\n\n"
                "**Crucial Syntax Tip:**\n"
                "- Use `==` for comparison: `if x == 5:`\n"
                "- Do NOT use single `=` (assignment): `if x = 5:` is a `SyntaxError`!"
            )
            snippets = [
                "x = 10\nif x > 5:\n    print('Greater than 5')\nelse:\n    print('5 or less')"
            ]
        elif "error" in msg_lower or "debug" in msg_lower or "syntaxerror" in msg_lower:
            text = (
                f"{badge}### Common Python Errors & How to Fix Them\n\n"
                "1. **SyntaxError: invalid syntax**\n"
                "   - Check for missing colons `:` at line ends (`def`, `if`, `for`).\n"
                "   - Check for unclosed brackets `()`, `[]`, or quotes `'` / `\"`.\n\n"
                "2. **IndentationError: unexpected indent**\n"
                "   - Ensure 4 spaces per indentation level. Don't mix tabs and spaces.\n\n"
                "3. **NameError: name 'x' is not defined**\n"
                "   - Variable 'x' was accessed before assignment or misspelled.\n\n"
                "4. **TypeError: can only concatenate str to str**\n"
                "   - Trying to add string + number: `\"Age: \" + 20` -> Fix with f-strings: `f\"Age: {20}\"`."
            )
            snippets = [
                "# Safe f-string printing\nage = 20\nprint(f'Age: {age}')"
            ]
        else:
            text = (
                f"{badge}### Python Tutor Guide: {topic}\n\n"
                f"Great question! When learning **{topic}** as a {level}:\n\n"
                "1. **Break the problem into small steps:** Write comments outlining what you want to achieve before coding.\n"
                "2. **Test small pieces in the Code Lab:** Run simple print statements to verify variable states.\n"
                "3. **Read error tracebacks bottom-up:** The last line tells you the exact exception type and line number!\n\n"
                "Here is an example demonstrating clean Python structure:\n\n"
                "```python\n"
                "# Example illustrating Python syntax\n"
                "def demonstrate_concept(items):\n"
                "    print('Processing items...')\n"
                "    for idx, item in enumerate(items, start=1):\n"
                "        print(f'{idx}. {item}')\n"
                "    return len(items)\n\n"
                "total = demonstrate_concept(['Variables', 'Loops', 'Functions'])\n"
                "print(f'Completed {total} topics!')\n"
                "```\n\n"
                "Feel free to ask about specific syntax, errors, or copy this snippet to the **Code Lab** to experiment!"
            )
            snippets = [
                "print('Hello from Python!')"
            ]

        return {
            "response": text,
            "mode": "demo",
            "suggested_topics": cls._extract_suggested_topics(message, topic),
            "code_examples": snippets
        }

    @classmethod
    def _demo_explain_code(cls, code: str) -> Dict[str, Any]:
        lines = [l.strip() for l in code.split("\n") if l.strip()]
        has_functions = any(l.startswith("def ") for l in lines)
        has_loops = any(l.startswith("for ") or l.startswith("while ") for l in lines)
        has_conditions = any(l.startswith("if ") or l.startswith("elif ") for l in lines)
        has_prints = any("print(" in l for l in lines)

        summary_parts = []
        if has_functions:
            summary_parts.append("defines custom functions for modular code execution")
        if has_loops:
            summary_parts.append("iterates over data using loops")
        if has_conditions:
            summary_parts.append("uses conditional branching to make decisions")
        if has_prints:
            summary_parts.append("outputs results to console")

        high_level = (
            "This script " + (", ".join(summary_parts) if summary_parts else "executes sequential Python statements") + "."
        )

        breakdown = [
            {"section": "Overview", "text": high_level},
            {"section": "Structure", "text": f"The program consists of {len(lines)} non-empty lines of code."},
            {"section": "Execution Flow", "text": "Python executes top-to-bottom. Any functions defined must be called explicitly with arguments to run."}
        ]

        full_explanation = (
            f"💡 [DEMO MODE: Rule-based Code Explanation]\n\n"
            f"### High-Level Summary\n{high_level}\n\n"
            f"### Detailed Breakdown\n"
            f"- **Line count:** {len(lines)} active lines.\n"
            f"- **Functions present:** {'Yes' if has_functions else 'None detected'}.\n"
            f"- **Iteration (loops):** {'Yes' if has_loops else 'None detected'}.\n"
            f"- **Decision logic:** {'Yes' if has_conditions else 'None detected'}.\n\n"
            f"### Educational Tip\n"
            f"To inspect how variables change throughout execution, try adding `print(f'Variable name: {{val}}')` at key checkpoints, or use the Analyze Code tool to inspect syntax."
        )

        return {
            "explanation": full_explanation,
            "breakdown": breakdown,
            "mode": "demo"
        }

    @classmethod
    def _demo_debug_code(cls, code: str, error_context: str = None) -> Dict[str, Any]:
        lines = code.split("\n")
        fixed_lines = list(lines)
        bug_type = "Syntax / Logic Check"
        analysis = "Analysis evaluated against common beginner patterns."
        explanation = "Check the suggested corrections below."

        # Check missing colon
        found_colon_bug = False
        for i, line in enumerate(lines):
            stripped = line.strip()
            for kw in ["if", "elif", "else", "for", "while", "def", "class"]:
                if re.match(rf"^{kw}\b", stripped) and not stripped.endswith(":") and not stripped.startswith("#"):
                    fixed_lines[i] = line + ":"
                    bug_type = "Missing Colon ':'"
                    analysis = f"Line {i+1} starts block statement '{kw}' but lacks a trailing colon ':'."
                    explanation = f"In Python, block headers like '{kw}' must terminate with a colon ':' to begin an indented block."
                    found_colon_bug = True
                    break
            if found_colon_bug:
                break

        # Check single equals in if
        if not found_colon_bug:
            for i, line in enumerate(lines):
                if re.search(r"\bif\s+[^=!<>]+\s*=\s*[^=]", line):
                    fixed_lines[i] = re.sub(r"(\bif\s+[^=!<>]+\s*)=\s*([^=])", r"\1== \2", line)
                    bug_type = "Assignment '=' in Condition"
                    analysis = f"Line {i+1} uses a single '=' assignment operator instead of '==' equality comparison."
                    explanation = "A single '=' assigns a value to a variable, whereas '==' compares two values. Conditional statements require comparison operators."
                    found_colon_bug = True
                    break

        # Check division by zero
        if not found_colon_bug:
            for i, line in enumerate(lines):
                if re.search(r"/\s*0(?!\.)", line):
                    fixed_lines[i] = re.sub(r"/\s*0", "/ 1  # Fixed: changed denominator from 0 to 1", line)
                    bug_type = "ZeroDivisionError"
                    analysis = f"Line {i+1} attempts to divide by literal 0."
                    explanation = "Dividing by zero is mathematically undefined and raises ZeroDivisionError in Python. Ensure denominators are non-zero."
                    found_colon_bug = True
                    break

        # Check print without parentheses (Python 2 style)
        if not found_colon_bug:
            for i, line in enumerate(lines):
                if re.match(r"^\s*print\s+['\"].*['\"]", line):
                    fixed_lines[i] = re.sub(r"print\s+(.*)", r"print(\1)", line)
                    bug_type = "Python 2 Print Statement"
                    analysis = f"Line {i+1} calls print without parentheses."
                    explanation = "In Python 3, `print()` is a function requiring parentheses: `print('message')`."
                    found_colon_bug = True
                    break

        if not found_colon_bug:
            bug_type = "Code Review & Formatting"
            analysis = "No obvious syntax error pattern matched. Checked line endings and formatting."
            explanation = "Ensure variable names match exact casing and variables are declared before reference."

        suggested_code = "\n".join(fixed_lines)

        return {
            "analysis": f"💡 [DEMO MODE] {analysis}",
            "bug_type": bug_type,
            "suggested_fix": suggested_code,
            "explanation": explanation,
            "mode": "demo"
        }

    @staticmethod
    def _parse_gemini_debug_response(raw_text: str, original_code: str) -> Dict[str, Any]:
        bug_type = "Issue Identified by AI"
        analysis = raw_text
        suggested_fix = original_code
        explanation = "See analysis for detailed explanation."

        # Extract code block if present
        code_match = re.search(r"```python\s*(.*?)\s*```", raw_text, re.DOTALL)
        if code_match:
            suggested_fix = code_match.group(1).strip()

        # Extract bug type if formatted
        bug_match = re.search(r"BUG_TYPE:\s*(.+)", raw_text, re.IGNORECASE)
        if bug_match:
            bug_type = bug_match.group(1).strip()

        analysis_match = re.search(r"ANALYSIS:\s*(.+?)(?=CORRECTED_CODE|EXPLANATION|$)", raw_text, re.DOTALL | re.IGNORECASE)
        if analysis_match:
            analysis = analysis_match.group(1).strip()

        expl_match = re.search(r"EXPLANATION:\s*(.+)", raw_text, re.DOTALL | re.IGNORECASE)
        if expl_match:
            explanation = expl_match.group(1).strip()

        return {
            "analysis": analysis,
            "bug_type": bug_type,
            "suggested_fix": suggested_fix,
            "explanation": explanation,
            "mode": "gemini"
        }

    @staticmethod
    def _extract_suggested_topics(message: str, current_topic: str) -> List[str]:
        topics = [
            "Variables and Data Types",
            "Operators and Expressions",
            "Conditional Statements",
            "For and While Loops",
            "Functions and Scope",
            "Lists and Collections",
            "Strings and Text Processing",
            "Error Handling and Debugging"
        ]
        # return 3 related topics excluding current
        return [t for t in topics if t != current_topic][:3]

    @staticmethod
    def _extract_code_snippets(text: str) -> List[str]:
        snippets = re.findall(r"```(?:python)?\s*(.*?)\s*```", text, re.DOTALL)
        return [s.strip() for s in snippets if s.strip()]
