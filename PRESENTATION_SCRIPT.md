# 🎤 Simple Presentation Script & Viva Guide
## Project: AI-Based Adaptive Programming Tutor with Intelligent Code Debugging and Learning Analytics

> **How to use this guide**:  
> Open [`Project_Presentation.pptx`](./Project_Presentation.pptx) in PowerPoint. As you advance through each slide, use the simple spoken words below. Everything is written in plain, friendly English so you can explain it naturally with confidence!

---

### Slide 1: Title Slide (Introduction)

#### What is on the slide:
- **Project Title**: AI-Based Adaptive Programming Tutor with Intelligent Code Debugging and Learning Analytics
- **Degree**: T.Y. B.Sc. (Artificial Intelligence & Machine Learning)
- **Student**: Alex Rivera | **Guide**: Prof. Sonali Vipul Abhang
- **College**: MAEER's MIT Arts, Commerce and Science College, Alandi (D), Pune

#### What to say (Word-for-word spoken script):
> *"Good morning respected teachers and external examiners.*  
> *My name is [Your Name], from Third Year B.Sc. Artificial Intelligence and Machine Learning.*  
> *Today, I am presenting my final year field project titled **'AI-Based Adaptive Programming Tutor with Intelligent Code Debugging and Learning Analytics'**, completed under the guidance of Prof. Sonali Vipul Abhang.*  
> *In this project, I have built a working web platform that acts as a 24/7 personal coding teacher for beginner students who are learning Python."*

---

### Slide 2: The Problem (Why did we build this?)

#### What is on the slide:
- **1. High Lab Student Ratio**: 1 teacher for 40–60 students; students get stuck waiting.
- **2. Cryptic Compiler Errors**: Python's raw `SyntaxError` messages are scary and confusing for novices.
- **3. ChatGPT Spoils Answers**: Gives ready-made code without teaching, causing students to stop thinking.

#### What to say:
> *"Let us first understand the real problem we are solving:*  
> *When beginner students start learning Python in college, three major things happen:*  
> *First, in computer labs, there is only one teacher for forty to sixty students. When a beginner makes a tiny mistake, they often wait twenty minutes with their hand raised.*  
> *Second, when Python encounters a syntax mistake, it throws a long, confusing error message like 'SyntaxError: invalid syntax'. Beginners have no idea that it simply means they forgot a colon ':' at the end of an if statement.*  
> *Third, if students ask generic tools like ChatGPT, it just gives them the entire ready-made code. The student copies and pastes it, but they never learn the underlying logic.*  
> *That is why we decided to build an educational tutor specifically designed to guide students without spoiling the answers."*

---

### Slide 3: Our Solution (What does our system do?)

#### What is on the slide:
- **Dual-Mode AI Tutor**: Explains concepts step-by-step for Beginner, Intermediate, or Advanced tracks.
- **AST Pre-Execution Inspector**: Finds syntax errors *before* the code even runs.
- **Safe Local Subprocess Runner**: Runs code safely with a 5-second automatic timeout.
- **Quizzes & Learning Analytics**: 12 multiple choice questions + real database progress tracking.

#### What to say:
> *"To solve this problem, we created an all-in-one web tutor with four main capabilities:*  
> *1. An **AI Tutor** that explains Python concepts patiently, adjusts to whether the student is a beginner or intermediate, and provides small code examples.*  
> *2. A **Code Inspector** that uses Python's native compiler tree (AST) to check the student's code BEFORE running it, highlighting the exact line and explaining what is wrong.*  
> *3. A **Safe Local Runner** that executes code in an isolated process. If a student accidentally writes an infinite loop like `while True`, our runner automatically stops it in five seconds so the computer never hangs.*  
> *4. A **Quiz and Analytics Engine** that tests 12 concepts across 8 Python topics, saves their scores in a database, and draws charts showing where they need to practice."*

---

### Slide 4: Key Modules & Functional Capabilities

#### What is on the slide:
- **Module 1: Dashboard**: Welcome screen, real stats, curriculum cards, and recommendation.
- **Module 2: AI Tutor**: Chat interface, experience level selector, dual Gemini/Demo mode.
- **Module 3: Code Lab**: Editor with presets, Run, Analyze, Explain, Debug, and Clear buttons.
- **Module 4: Quiz & Stats**: 12 MCQs, instant score gauge, Recharts progress graphs.

#### What to say:
> *"The application is divided into four clean modules:*  
> *In the **Dashboard**, the student sees their real learning statistics—how many quizzes they took, their average score, and what topic to practice next.*  
> *In the **AI Tutor**, they can chat with the assistant about any topic like loops or functions.*  
> *In the **Code Lab**, they write Python code with full editor support, analyze syntax, run their scripts, and review suggested fixes side-by-side.*  
> *And in **Practice & Quiz**, they test their knowledge with multiple-choice questions, and their learning curve is plotted on visual graphs."*

---

### Slide 5: System Architecture & Workflow

#### What is on the slide:
- **UML Diagram on screen**: Use Case Diagram showing Student, FastAPI Backend, AST Engine, Gemini AI, and SQLite Database.
- **3-Tier Structure**: Frontend (React) ➔ Backend API (FastAPI) ➔ Engine & Database (AST + Gemini + SQLite).

#### What to say:
> *"Here is how the system works behind the scenes in a simple 3-tier structure:*  
> *On the front, the student interacts with a fast, modern web interface built with **React** and **Tailwind CSS**.*  
> *When the student clicks 'Run' or 'Analyze', React sends a request to our backend server, which is built using **FastAPI** in Python.*  
> *FastAPI passes the code to our **AST analysis engine** and **subprocess runner**.*  
> *For natural language explanations, FastAPI calls **Google Gemini 2.5 Flash** using an API key.*  
> *All quiz attempts, code runs, and scores are stored locally in a lightweight **SQLite** database."*

---

### Slide 6: Intelligent Code Debugging & AST

#### What is on the slide:
- **Screenshot on screen**: Code Lab highlighting syntax errors with actionable suggestions.
- **Comparison**: Traditional way (crash after running) vs. Our AST Pre-Check (intercept before running).
- **Common traps caught**: Missing colons `:`, single equals `=` in `if`, division by zero.

#### What to say:
> *"This slide shows the most unique feature of our project: **Pre-execution AST Syntax Analysis**.*  
> *Most other tools let the code run, let it crash, and show an ugly error traceback.*  
> *Instead, our system parses the code using Python's Abstract Syntax Tree before running.*  
> *It specifically checks for common beginner traps: Did they forget a colon at the end of a function? Did they write `if x = 10` with a single equals instead of double equals `==`?*  
> *When an error is found, it gives friendly advice like: 'Add a colon at line 2: def calculate_area():'.*  
> *Students can also click 'Debug / Fix' to see the corrected code side-by-side, review it, and click 'Replace Editor Code'."*

---

### Slide 7: Practice Quiz & Database Analytics

#### What is on the slide:
- **Screenshot on screen**: Recharts progress graphs and topic mastery table.
- **12 Questions**: Covering Variables, Operators, Conditions, Loops, Functions, Lists, Strings, and Errors.
- **Real SQLite Persistence**: Attempts, timestamps, and percentages stored in `tutor.db`.
- **Adaptive Recommendation**: Recommends the student's weakest topic automatically.

#### What to say:
> *"Here we see our Assessment and Analytics engine.*  
> *We have twelve built-in multiple-choice questions covering all eight core Python topics.*  
> *Unlike simple demo websites that forget scores when you refresh, our system saves every attempt into an SQLite database.*  
> *Using the Recharts library, we plot two important graphs:*  
> *1. A **Score History Line Chart**, which shows how the student is improving over time.*  
> *2. A **Topic Mastery Bar Chart**, which shows which topics they have mastered and which need more work.*  
> *Based on the lowest quiz score, our algorithm dynamically recommends: 'You scored 50% in Loops. We recommend practicing For and While loops next!'."*

---

### Slide 8: Technology Stack Summary

#### What is on the slide:
- **Frontend**: React 19, TypeScript, Vite, Tailwind CSS v4, Monaco Editor, Recharts, Axios.
- **Backend**: Python 3.13, FastAPI, Pydantic v2, SQLAlchemy, SQLite 3, Python AST, Pytest.
- **AI & Security**: Google Gemini 2.5 Flash + Rule-based fallback engine + 5.0s subprocess timeout.

#### What to say:
> *"To build this platform, we selected modern, reliable, and lightweight technologies:*  
> *On the frontend, we used **React 19** with **TypeScript** and **Tailwind CSS v4** for clean UI, and **Monaco Editor**—which is the same editor engine used by Visual Studio Code.*  
> *On the backend, we used **Python 3.13** and **FastAPI**, which is extremely fast and auto-validates data.*  
> *For the AI, we integrated **Google Gemini 2.5 Flash** for low-latency responses, along with an offline **Rule-Based Engine** that guarantees the project works 100% of the time even without an internet connection.*  
> *We also wrote **ten automated unit tests** using Pytest, and all ten tests pass with flying colors."*

---

### Slide 9: Live Demonstration Walkthrough

#### What is on the slide:
- **Step 1**: Dashboard overview with real student stats.
- **Step 2**: Asking the AI Tutor and testing code with the 'Test in Lab' button.
- **Step 3**: Analyzing syntax errors and applying suggested fixes in Code Lab.
- **Step 4**: Completing the 12-question quiz and seeing the progress graph update.

#### What to say:
> *"During our live testing, we verified four smooth user journeys:*  
> *First, we open the Dashboard and see our student stats and suggested practice topic.*  
> *Second, we open the AI Tutor, ask 'How do while loops work?', receive an easy explanation with code, and click 'Test in Lab' to transfer the code directly to our editor.*  
> *Third, we deliberately write broken code with a missing colon, click 'Analyze Code', and see the AST engine pinpoint the exact line and fix.*  
> *Fourth, we complete the 12-question quiz, score 100%, and see our learning progress graph update immediately with our saved attempt in the database."*

---

### Slide 10: Future Scope & Conclusion

#### What is on the slide:
- **Future Enhancements**: Multi-language support (Java, C++), Cloud Docker sandboxes, College syllabus RAG, Teacher cohort dashboard.
- **Conclusion**: A practical, working AI tutor that gives beginners confidence to write clean Python code.

#### What to say:
> *"In the future, we plan to expand this project by:*  
> *1. Adding compilers for C++ and Java so it can support all college programming subjects.*  
> *2. Using Docker containers for production cloud deployments.*  
> *3. Connecting the AI to college syllabus notes so it can reference specific classroom textbook pages.*  
> *In conclusion, this project is not just a theoretical concept—it is a fully functioning, tested MVP.*  
> *It does not replace teachers; rather, it acts like a patient digital lab assistant that helps students overcome syntax frustration and learn to code with confidence.*  
> *Thank you very much. I am now happy to answer any questions!"*

---

## 💡 Top 5 Examiner Questions & Winning Answers

### Q1: "Why did you use Python AST instead of just running the code directly?"
> **Your Answer**:  
> *"Sir/Madam, when beginner students run code with syntax errors, the Python interpreter terminates abruptly with a raw traceback that is hard for novices to understand. By using Python's native `ast.parse()`, we inspect the syntax tree BEFORE running the code. This allows us to detect missing colons, invalid assignments, and indentation mismatches safely, giving the student a friendly line-by-line explanation."*

### Q2: "What happens if a student writes an infinite loop like `while True: print('hi')`?"
> **Your Answer**:  
> *"We do not run code inside the main server process. Instead, our `CodeRunnerService` executes the code in an isolated subprocess with a strict 5.0-second timeout. If the script runs longer than five seconds, the subprocess is automatically terminated, and a helpful message is shown: 'Execution timed out (5s limit reached). Check for infinite loops'."*

### Q3: "What if the internet drops or the Google Gemini API key is not available?"
> **Your Answer**:  
> *"We built an automatic Dual-Mode architecture. If no Gemini API key is present or the network is unavailable, our backend automatically switches to a built-in educational Rule-Based Engine. It provides rich explanations and debugging suggestions for all core topics without crashing or showing blank screens."*

### Q4: "Where are the student's quiz scores and activities stored?"
> **Your Answer**:  
> *"They are stored locally in an SQLite database file (`backend/tutor.db`) managed through SQLAlchemy ORM. We have dedicated tables for quiz attempts, individual answer choices, code run activities, and chat history. When the student visits the Learning Progress page, the metrics and Recharts graphs are calculated directly from these saved database rows."*

### Q5: "Is this runner safe to deploy publicly on the internet right now?"
> **Your Answer**:  
> *"For this local academic demonstration MVP, the runner is bound to localhost in an isolated subprocess with a 5-second timeout and capped output buffer. However, as documented in our report and UI disclaimer, public multi-user cloud deployment would require full container sandboxing using Docker or Google gVisor to prevent unauthorized system access."*
