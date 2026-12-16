# AI-Based Adaptive Programming Tutor with Intelligent Code Debugging and Learning Analytics

A full-stack, demonstrable MVP of an adaptive educational web platform designed to help students master Python programming through personalized AI guidance, AST-based syntax analysis, isolated local code execution, interactive quizzes, and persistent learning analytics.

---

## 🚀 Key Highlights & Architectural Features

### 1. AI Programming Tutor (Dual Mode)
- **Live Google Gemini Support**: Connects to configurable Gemini Flash models (e.g., `gemini-2.5-flash` or `gemini-1.5-flash`) via an API key configured in `backend/.env`.
- **Intelligent Demo Mode Fallback**: If no API key is provided, the platform automatically switches to an educational rule-based assistance engine. All demo mode responses are clearly labeled as demo mode so students always know the AI source.
- **Pedagogical Adaptability**: Tailors explanations to chosen student experience levels (**Beginner**, **Intermediate**, **Advanced**) and curriculum topics.
- **One-Click Code Lab Testing**: Every code block generated in the tutor includes a "Test in Lab" button to immediately run and analyze it.

### 2. Code Lab & Intelligent Debugger
- **AST & Compilation Diagnostics**: Uses Python's native `ast.parse()` and `compile()` checks to detect syntax errors with line numbers, columns, and beginner-friendly actionable advice.
- **Beginner Mistake Traps**: Pre-checks for missing colons (`:`), single equals (`=`) in conditionals, division by zero, infinite loops (`while True`), and built-in name shadowing.
- **Reviewable Bug Repairs**: Generates side-by-side suggested fixes with an explicit "Replace Editor Code" button so students inspect corrections before replacing their code.
- **Local Demo Runner**: Executes Python scripts in an isolated child subprocess with a 5.0-second timeout, capped output, and clean error catching.
  > ⚠️ **Important Security Note**: The execution runner is labeled as **localhost demo only**. It runs in an isolated subprocess for development testing, but is **not** a secure multi-tenant sandbox. Public production deployment requires Docker containerization or gVisor sandboxing.

### 3. Practice & Interactive Quiz
- **12 Built-in MCQs** covering all 8 curriculum domains:
  1. Variables & Data Types
  2. Operators & Expressions
  3. Conditions & Branching
  4. Loops (`for` & `while`)
  5. Functions & Scope
  6. Lists & Collections
  7. Strings & Text Processing
  8. Basic Errors & Debugging
- **One-Question-at-a-Time Stepper**: Intuitive progress bar, option selection, instant scoring, question-by-question breakdown with educational explanations, and a **Retry Quiz** button.
- **SQLite Persistence**: Stores attempt timestamps, scores, percentages, and topic breakdowns in `tutor.db`.

### 4. Learning Analytics & Adaptive Recommendations
- **Real Metrics**: Calculates true statistics (attempts, average score, best score, code runs, and AST analyses) directly from stored database rows.
- **Recharts Data Visualizations**:
  - Score progression line chart over time.
  - Topic accuracy breakdown bar chart.
- **Common Mistake Categories**: Aggregates logged error types (`SyntaxError`, `IndentationError`, `ZeroDivisionError`, `Missing Colon ':'`, etc.) with frequency bars.
- **Rule-Based Next Topic Recommendation**: Recommends the student's next practice topic based on lowest quiz accuracy and common coding errors with transparent reasoning.

---

## 🛠️ Technology Stack

| Layer | Technologies |
|---|---|
| **Frontend** | React 19, TypeScript, Vite, Tailwind CSS v4, Monaco Editor (with fallback textarea), Axios, Recharts, Lucide Icons |
| **Backend** | Python 3.13, FastAPI, Pydantic v2, SQLAlchemy, SQLite, Python AST & Compile |
| **AI Integration** | Google Gemini REST API (`gemini-2.5-flash`), Rule-Based Educational Fallback Engine |
| **Database** | SQLite (`backend/tutor.db`), auto-initialized on startup |

---

## 📋 System Prerequisites

- **Windows 10/11**
- **Python 3.10+** (Python 3.13 supported)
- **Node.js v18+** & **npm**

---

## 💻 Quick Start & Windows Setup

### Step 1: Clone or Navigate to the Workspace
```powershell
cd "d:\AI decoder"
```

---

### Step 2: Backend Setup & Launch

1. Create and activate a Python virtual environment:
```powershell
python -m venv backend/venv
.\backend\venv\Scripts\Activate.ps1
```

2. Install backend dependencies:
```powershell
pip install -r backend/requirements.txt
```

3. (Optional) Configure Google Gemini in `backend/.env`:
```powershell
Copy-Item backend/.env.example backend/.env
```
Open `backend/.env` and insert your Gemini API key:
```env
PORT=8000
HOST=127.0.0.1
GEMINI_API_KEY=AIzaSy...your_actual_key_here
GEMINI_MODEL=gemini-2.5-flash
CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```
*(If left empty, the application seamlessly runs in Demo Mode with full rule-based assistance.)*

4. Run the backend tests to verify health, AST analysis, and quiz scoring:
```powershell
.\backend\venv\Scripts\pytest -o pythonpath=backend backend/tests
```

5. Start the FastAPI backend server:
```powershell
.\backend\venv\Scripts\python -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8000 --reload
```
The API is now live at: `http://127.0.0.1:8000`
- Interactive API Docs: `http://127.0.0.1:8000/docs`
- Health Endpoint: `http://127.0.0.1:8000/health`

---

### Step 3: Frontend Setup & Launch

Open a new PowerShell terminal and run:

1. Navigate to the `frontend` folder:
```powershell
cd "d:\AI decoder\frontend"
```

2. Install dependencies:
```powershell
npm install --legacy-peer-deps
```

3. Start the Vite development server:
```powershell
npm run dev
```
The web application is now live at: `http://localhost:5173`

---

## 🧪 Testing User Journeys

1. **Dashboard Overview**:
   - Open `http://localhost:5173`.
   - Observe real student metrics, curriculum cards, and empty state handling.
2. **AI Programming Tutor**:
   - Navigate to **AI Tutor**.
   - Select "Loops" or "Functions", and ask: *"How do for loops work with range?"*
   - Receive pedagogical explanations with code blocks. Click **Test in Lab** on any snippet.
3. **Code Lab AST Syntax Analysis**:
   - Select preset *"2. Syntax Trap: Missing Colon"*.
   - Click **Analyze Code**; view line number, column, and actionable fix advice in the AST tab.
4. **Local Subprocess Execution**:
   - Select preset *"1. Clean Loop & Calculation"*.
   - Click **Run Code**; view stdout, runtime in milliseconds, and the localhost demo disclaimer.
5. **Intelligent Debugging & Suggested Fix**:
   - Select preset *"3. Logical Bug: Single Equals in If"*.
   - Click **Debug / Fix**; review the proposed correction in the preview panel, then click **Replace Editor Code**.
6. **Quiz & Persistence**:
   - Navigate to **Practice & Quiz**.
   - Answer the 12 questions and click **Submit Quiz**.
   - View your score gauge, topic accuracy breakdown, and question explanations.
7. **Learning Analytics**:
   - Navigate to **Learning Progress**.
   - Observe your score history plotted on the Recharts graph, topic accuracy bars, mistake categories, and dynamic rule-based recommendations.

---

## 📁 Project Structure

```
AI decoder/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app, CORS, lifespan, routes
│   │   ├── database.py          # SQLite engine & session management
│   │   ├── models.py            # Quiz attempts, code activity, chat history
│   │   ├── schemas.py           # Pydantic v2 request/response schemas
│   │   ├── routes/
│   │   │   ├── tutor.py         # /topics & /tutor/chat
│   │   │   ├── code.py          # /code/analyze, /code/run, /code/explain, /code/debug
│   │   │   ├── quiz.py          # /quiz/questions & /quiz/submit
│   │   │   └── progress.py      # /progress
│   │   └── services/
│   │       ├── ai_service.py    # Gemini Flash REST API + Demo Mode engine
│   │       ├── code_analysis.py # AST parser & beginner lint rules
│   │       ├── code_runner.py   # Subprocess runner with 5s timeout & cap
│   │       └── quiz_service.py  # 12 MCQs, scoring & explanations
│   ├── tests/
│   │   ├── test_health.py       # Health check, topics, tutor chat, code explain
│   │   ├── test_code_analysis.py# AST syntax errors, runner execution, debug
│   │   └── test_quiz.py         # Quiz evaluation & progress persistence
│   ├── requirements.txt
│   ├── .env.example
│   └── tutor.db                 # SQLite database (auto-generated)
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.tsx       # Header with AI status badge & user pill
│   │   │   ├── Sidebar.tsx      # Navigation links with live badges
│   │   │   └── CodeEditor.tsx   # Monaco Editor with textarea fallback & presets
│   │   ├── pages/
│   │   │   ├── Dashboard.tsx    # KPIs, curriculum, recommendation, recent activity
│   │   │   ├── Tutor.tsx        # Chat interface with code extraction & pills
│   │   │   ├── CodeLab.tsx      # Code editor, terminal, AST tabs & debug fixes
│   │   │   ├── Quiz.tsx         # 1-question stepper, instant score & review
│   │   │   └── Progress.tsx     # Recharts score history, topics, error categories
│   │   ├── services/
│   │   │   └── api.ts           # Axios client & TypeScript interfaces
│   │   ├── App.tsx              # Tab switcher & state management
│   │   ├── main.tsx
│   │   └── index.css            # Tailwind CSS v4 styling & dark theme tokens
│   ├── package.json
│   ├── vite.config.ts
│   └── index.html
└── README.md
```
