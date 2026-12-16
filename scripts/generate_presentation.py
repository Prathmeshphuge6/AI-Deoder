import os
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

OUTPUT_PPTX = "Project_Presentation.pptx"

prs = Presentation()
# Set 16:9 Widescreen dimensions
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

blank_slide_layout = prs.slide_layouts[6]

# Theme Colors
BG_COLOR = RGBColor(11, 15, 25)         # #0B0F19 Dark Slate
CARD_BG = RGBColor(17, 24, 39)          # #111827 Dark Card
CARD_BORDER = RGBColor(31, 41, 55)      # #1F2937 Border
TEXT_WHITE = RGBColor(255, 255, 255)    # White
TEXT_GRAY = RGBColor(156, 163, 175)     # #9CA3AF Gray
ACCENT_INDIGO = RGBColor(99, 102, 241)  # #6366F1 Indigo
ACCENT_CYAN = RGBColor(56, 189, 248)    # #38BDF8 Cyan
ACCENT_EMERALD = RGBColor(52, 211, 153) # #34D399 Emerald
ACCENT_AMBER = RGBColor(251, 191, 36)   # #FBBF24 Amber

def apply_background(slide):
    # Add full slide background shape
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = BG_COLOR
    bg.line.fill.background()
    return bg

def add_header(slide, title_text, category_tag="AI PROGRAMMING TUTOR PROJECT"):
    # Category Tag Pill
    tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.5), Inches(0.35))
    tf_tag = tag_box.text_frame
    tf_tag.word_wrap = True
    p_tag = tf_tag.paragraphs[0]
    p_tag.text = category_tag.upper()
    p_tag.font.size = Pt(10)
    p_tag.font.bold = True
    p_tag.font.color.rgb = ACCENT_CYAN

    # Main Slide Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(11.5), Inches(0.8))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE

def create_card(slide, left, top, width, height, title, points, accent_color=ACCENT_INDIGO):
    # Card Background
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1.5)

    # Content
    tb = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.2), width - Inches(0.4), height - Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True

    # Card Title
    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.size = Pt(14)
    p0.font.bold = True
    p0.font.color.rgb = accent_color
    p0.space_after = Pt(8)

    # Bullets
    for pt in points:
        p = tf.add_paragraph()
        p.text = "• " + pt
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_GRAY
        p.space_after = Pt(6)

print("Building Presentation Slides...")

# ==============================================================
# SLIDE 1: TITLE SLIDE
# ==============================================================
s1 = prs.slides.add_slide(blank_slide_layout)
apply_background(s1)

# Center decorative banner
banner = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(1.2), Inches(10.33), Inches(5.1))
banner.fill.solid()
banner.fill.fore_color.rgb = CARD_BG
banner.line.color.rgb = ACCENT_INDIGO
banner.line.width = Pt(2)

tb1 = s1.shapes.add_textbox(Inches(1.8), Inches(1.5), Inches(9.73), Inches(4.5))
tf1 = tb1.text_frame
tf1.word_wrap = True

p1 = tf1.paragraphs[0]
p1.text = "FINAL YEAR FIELD PROJECT PRESENTATION"
p1.alignment = PP_ALIGN.CENTER
p1.font.size = Pt(12)
p1.font.bold = True
p1.font.color.rgb = ACCENT_CYAN
p1.space_after = Pt(14)

p2 = tf1.add_paragraph()
p2.text = "AI-Based Adaptive Programming Tutor with Intelligent Code Debugging and Learning Analytics"
p2.alignment = PP_ALIGN.CENTER
p2.font.size = Pt(24)
p2.font.bold = True
p2.font.color.rgb = TEXT_WHITE
p2.space_after = Pt(12)

p3 = tf1.add_paragraph()
p3.text = "A smart, automated personal tutor that helps beginner students learn Python,\nintercepts syntax traps, fixes errors safely, and tracks mastery with analytics."
p3.alignment = PP_ALIGN.CENTER
p3.font.size = Pt(13)
p3.font.color.rgb = TEXT_GRAY
p3.space_after = Pt(28)

p4 = tf1.add_paragraph()
p4.text = "Student: Alex Rivera (Roll No: 2026-AIML-042)  |  TY B.Sc. (AIML)"
p4.alignment = PP_ALIGN.CENTER
p4.font.size = Pt(12)
p4.font.bold = True
p4.font.color.rgb = ACCENT_EMERALD
p4.space_after = Pt(6)

p5 = tf1.add_paragraph()
p5.text = "Under the Guidance of: Prof. Sonali Vipul Abhang\nMAEER's MIT Arts, Commerce and Science College, Alandi (D), Pune"
p5.alignment = PP_ALIGN.CENTER
p5.font.size = Pt(11)
p5.font.color.rgb = TEXT_GRAY

# ==============================================================
# SLIDE 2: THE PROBLEM (WHY DID WE BUILD THIS?)
# ==============================================================
s2 = prs.slides.add_slide(blank_slide_layout)
apply_background(s2)
add_header(s2, "The Problem: Why Beginners Struggle with Programming", "Background & Motivation")

create_card(s2, Inches(0.8), Inches(1.8), Inches(3.6), Inches(4.8),
            "1. High Lab Student Ratio", [
                "In college labs, 1 teacher oversees 40-60 students.",
                "Students get stuck on tiny errors for 20-30 minutes waiting for teacher assistance.",
                "High frustration leads beginners to lose confidence quickly."
            ], ACCENT_CYAN)

create_card(s2, Inches(4.8), Inches(1.8), Inches(3.6), Inches(4.8),
            "2. Cryptic Compiler Errors", [
                "Python compiler outputs raw, multi-line error traces.",
                "Errors like 'SyntaxError: invalid syntax' do not explain WHAT is wrong or HOW to fix it.",
                "Novices cannot guess that a colon ':' is missing or '=' was used instead of '=='."
            ], ACCENT_AMBER)

create_card(s2, Inches(8.8), Inches(1.8), Inches(3.6), Inches(4.8),
            "3. ChatGPT Spoils Solutions", [
                "Generic chatbots (ChatGPT) give away full copy-paste answers.",
                "Students copy the code without learning the actual logic.",
                "Online judges (LeetCode) only give binary Pass/Fail without teaching."
            ], ACCENT_INDIGO)

# ==============================================================
# SLIDE 3: OUR SOLUTION (PROJECT GOAL & CORE IDEA)
# ==============================================================
s3 = prs.slides.add_slide(blank_slide_layout)
apply_background(s3)
add_header(s3, "Our Solution: A 24/7 Personal AI Programming Mentor", "Core Innovation")

create_card(s3, Inches(0.8), Inches(1.8), Inches(5.6), Inches(2.3),
            "🤖 Dual-Mode AI Tutor", [
                "Friendly tutor that explains Python step-by-step.",
                "Adapts to student level: Beginner, Intermediate, or Advanced.",
                "Includes 'Test in Lab' button to run tutor examples instantly."
            ], ACCENT_INDIGO)

create_card(s3, Inches(6.8), Inches(1.8), Inches(5.6), Inches(2.3),
            "🔍 AST Pre-Execution Inspector", [
                "Checks Python syntax BEFORE code runs using Python AST.",
                "Catches missing colons, invalid conditions, and indentation traps.",
                "Provides friendly line-by-line fix advice."
            ], ACCENT_CYAN)

create_card(s3, Inches(0.8), Inches(4.4), Inches(5.6), Inches(2.3),
            "⚙️ Safe Local Code Runner", [
                "Runs code in an isolated subprocess with 5.0-second timeout.",
                "Infinite loops (while True) are stopped automatically.",
                "Clean console output showing stdout, time, and exit code."
            ], ACCENT_EMERALD)

create_card(s3, Inches(6.8), Inches(4.4), Inches(5.6), Inches(2.3),
            "📊 Quizzes & Learning Analytics", [
                "12 multiple-choice questions covering 8 Python topics.",
                "Stores all attempts and scores in SQLite database.",
                "Recharts graphs show progress and recommend next topic to practice."
            ], ACCENT_AMBER)

# ==============================================================
# SLIDE 4: THE 4 MAJOR MODULES
# ==============================================================
s4 = prs.slides.add_slide(blank_slide_layout)
apply_background(s4)
add_header(s4, "System Modules & Functional Capabilities", "Project Features")

create_card(s4, Inches(0.8), Inches(1.8), Inches(2.7), Inches(4.8),
            "Module 1: Dashboard", [
                "Welcome banner with student name.",
                "Real stats: Quizzes taken, average score %, code runs, AST checks.",
                "Curriculum topic cards.",
                "Adaptive 'Next Topic' recommendation card."
            ], ACCENT_CYAN)

create_card(s4, Inches(3.7), Inches(1.8), Inches(2.7), Inches(4.8),
            "Module 2: AI Tutor", [
                "Interactive chat with role avatars.",
                "Topic & Experience dropdown.",
                "Supports Google Gemini Flash.",
                "100% offline fallback Demo Mode (never breaks during viva).",
                "Formatted code blocks with Copy & Test in Lab actions."
            ], ACCENT_INDIGO)

create_card(s4, Inches(6.6), Inches(1.8), Inches(2.7), Inches(4.8),
            "Module 3: Code Lab", [
                "Monaco Code Editor + presets.",
                "Run, Analyze, Explain, Debug, and Clear buttons.",
                "AST syntax tab with line highlights.",
                "Subprocess runner console.",
                "Reviewable suggested fixes with 'Replace Editor Code' button."
            ], ACCENT_EMERALD)

create_card(s4, Inches(9.5), Inches(1.8), Inches(2.7), Inches(4.8),
            "Module 4: Quiz & Stats", [
                "12 MCQs across 8 topics.",
                "1-question stepper UI.",
                "Instant score gauge & explanations.",
                "Saves attempt to SQLite.",
                "Progress line & bar charts.",
                "Common mistake frequency bars."
            ], ACCENT_AMBER)

# ==============================================================
# SLIDE 5: SYSTEM ARCHITECTURE & WORKFLOW
# ==============================================================
s5 = prs.slides.add_slide(blank_slide_layout)
apply_background(s5)
add_header(s5, "System Architecture: 3-Tier Clean Design", "Technical Architecture")

if os.path.exists("diagrams/use_case_diagram.png"):
    s5.shapes.add_picture("diagrams/use_case_diagram.png", Inches(0.8), Inches(1.8), width=Inches(6.0))

create_card(s5, Inches(7.1), Inches(1.8), Inches(5.4), Inches(4.8),
            "How the Application Works", [
                "1. Presentation Layer (Frontend):",
                "   Built with React 19, TypeScript, and Tailwind CSS v4. Fast, responsive, single-page UI.",
                "2. Application Layer (Backend):",
                "   FastAPI server handles REST endpoints for chat, AST analysis, execution, and quiz grading.",
                "3. AI & Analysis Layer:",
                "   Connects to Google Gemini Flash API for generative advice, and Python ast.parse() for static compile checks.",
                "4. Local Execution & Data Layer:",
                "   Subprocess runner with 5-second timeout, plus SQLite database for saving quiz scores and student activities."
            ], ACCENT_INDIGO)

# ==============================================================
# SLIDE 6: INTELLIGENT CODE DEBUGGING & AST
# ==============================================================
s6 = prs.slides.add_slide(blank_slide_layout)
apply_background(s6)
add_header(s6, "Intelligent Debugging: Pre-Execution AST Analysis", "Compiler Intelligence")

if os.path.exists("output_screens/screen_ast_diagnostics.png"):
    s6.shapes.add_picture("output_screens/screen_ast_diagnostics.png", Inches(0.8), Inches(1.8), width=Inches(5.8))

create_card(s6, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.8),
            "Why AST Analysis is Smarter", [
                "Traditional Way (What other tools do):",
                "   They just run broken code. The Python interpreter crashes and spits out confusing tracebacks.",
                "Our Way (Compiler AST Pre-Check):",
                "   1. ast.parse() inspects code structure BEFORE execution.",
                "   2. Catches missing colons (':') after def, if, for, while.",
                "   3. Catches single '=' assignment inside if conditions.",
                "   4. Detects division by zero literals and infinite loops.",
                "   5. Gives clear advice: 'Add a colon at line 2: def func():'",
                "Reviewable Fixes:",
                "   Students review the proposed fix side-by-side and click 'Replace Editor Code' with full understanding."
            ], ACCENT_CYAN)

# ==============================================================
# SLIDE 7: PRACTICE QUIZ & ADAPTIVE ANALYTICS
# ==============================================================
s7 = prs.slides.add_slide(blank_slide_layout)
apply_background(s7)
add_header(s7, "Practice Quiz & Database-Backed Analytics", "Assessment & Analytics")

if os.path.exists("output_screens/screen_analytics.png"):
    s7.shapes.add_picture("output_screens/screen_analytics.png", Inches(0.8), Inches(1.8), width=Inches(5.8))

create_card(s7, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.8),
            "Empirical Learning Analytics", [
                "12 Built-in Curriculum Questions:",
                "   Covers Variables, Operators, Conditions, Loops, Functions, Lists, Strings, and Errors.",
                "Real Database Persistence:",
                "   Every quiz attempt, score %, and individual answer is saved in SQLite (tutor.db).",
                "Visual Progress Tracking (Recharts):",
                "   • Score Progression Chart: Shows improvement over attempts.",
                "   • Topic Mastery Bars: Highlights strong vs weak topics.",
                "   • Mistake Categories: Tracks common syntax slip-ups.",
                "Adaptive Topic Recommendation:",
                "   Algorithm checks lowest scoring topic and recommends what to practice next with clear reasoning."
            ], ACCENT_AMBER)

# ==============================================================
# SLIDE 8: TECHNOLOGY STACK SUMMARY
# ==============================================================
s8 = prs.slides.add_slide(blank_slide_layout)
apply_background(s8)
add_header(s8, "Technology Stack & Development Tools", "Tools & Technologies")

create_card(s8, Inches(0.8), Inches(1.8), Inches(3.6), Inches(4.8),
            "Frontend Stack", [
                "React 19: Dynamic component UI",
                "TypeScript 6: Full type safety",
                "Vite 8: Instant development & bundling",
                "Tailwind CSS v4: Modern dark-theme styling",
                "Monaco Editor: Embedded code editor",
                "Recharts: Interactive graphs",
                "Axios: REST API client",
                "Lucide React: Clean icons"
            ], ACCENT_CYAN)

create_card(s8, Inches(4.8), Inches(1.8), Inches(3.6), Inches(4.8),
            "Backend Stack", [
                "Python 3.13: Core engine",
                "FastAPI: Fast asynchronous REST API",
                "Pydantic v2: Request validation",
                "SQLAlchemy 2: Relational ORM",
                "SQLite 3: Zero-config local database",
                "Python AST: Native syntax parser",
                "Subprocess: Isolated runner",
                "Pytest: 10 automated test cases"
            ], ACCENT_INDIGO)

create_card(s8, Inches(8.8), Inches(1.8), Inches(3.6), Inches(4.8),
            "AI & Execution", [
                "Google Gemini 2.5 Flash:",
                "   Low latency AI explanations via HTTPS REST endpoint.",
                "Deterministic Demo Engine:",
                "   Rule-based fallback for 100% offline reliability.",
                "Execution Isolation:",
                "   Temporary directory runner with 5.0-second timeout to stop infinite loops."
            ], ACCENT_EMERALD)

# ==============================================================
# SLIDE 9: LIVE DEMONSTRATION & USER JOURNEYS
# ==============================================================
s9 = prs.slides.add_slide(blank_slide_layout)
apply_background(s9)
add_header(s9, "Demonstrated User Journeys (Live MVP Tested)", "Testing & Verification")

create_card(s9, Inches(0.8), Inches(1.8), Inches(5.6), Inches(2.3),
            "Step 1: Dashboard & Recommendations", [
                "Open http://localhost:5173",
                "View real student stats (quizzes taken, avg score, code runs).",
                "See suggested next topic based on weakest quiz score."
            ], ACCENT_CYAN)

create_card(s9, Inches(6.8), Inches(1.8), Inches(5.6), Inches(2.3),
            "Step 2: AI Programming Tutor", [
                "Ask question about loops, functions, or error messages.",
                "Receive friendly, pedagogical explanation.",
                "Click 'Test in Lab' on code snippet to load into editor."
            ], ACCENT_INDIGO)

create_card(s9, Inches(0.8), Inches(4.4), Inches(5.6), Inches(2.3),
            "Step 3: Code Lab & AST Diagnostics", [
                "Paste broken code (e.g., missing colon or single '=' in if).",
                "Click 'Analyze Code' -> AST points to exact line and fix.",
                "Click 'Debug / Fix' -> Review and apply correction."
            ], ACCENT_AMBER)

create_card(s9, Inches(6.8), Inches(4.4), Inches(5.6), Inches(2.3),
            "Step 4: Quiz & Learning Analytics", [
                "Answer 12 multiple choice questions.",
                "Submit -> score stored in SQLite -> review explanations.",
                "Open Learning Progress -> view score progression chart."
            ], ACCENT_EMERALD)

# ==============================================================
# SLIDE 10: FUTURE SCOPE & CONCLUSION
# ==============================================================
s10 = prs.slides.add_slide(blank_slide_layout)
apply_background(s10)
add_header(s10, "Future Scope & Project Conclusion", "Conclusion")

create_card(s10, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8),
            "Future Enhancements", [
                "1. Multi-Language Expansion:",
                "   Add compilers and AST parsers for C++, Java, and JavaScript.",
                "2. Cloud Container Sandboxing:",
                "   Use Docker micro-containers with memory quotas for public multi-user deployment.",
                "3. College Syllabus RAG (AI Memory):",
                "   Upload college lecture notes and textbooks so the AI cites exact college syllabus pages.",
                "4. Teacher Portal:",
                "   Dashboard for professors to see commonly failed topics across the whole class.",
                "5. Gamification:",
                "   Daily coding streaks, achievement badges, and certificates."
            ], ACCENT_CYAN)

create_card(s10, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8),
            "Project Conclusion", [
                "What we achieved:",
                "   • Successfully built a complete, working full-stack AI tutor.",
                "   • Solved the beginner frustration problem with AST compiler diagnostics.",
                "   • Handled execution safety with a 5-second timeout runner.",
                "   • Built real database persistence and visual learning analytics.",
                "Key Takeaway:",
                "   Instead of replacing teachers or spoiling answers, this system acts as a friendly digital lab assistant that guides students to become confident programmers!"
            ], ACCENT_EMERALD)

prs.save(OUTPUT_PPTX)
print(f"Presentation saved successfully to {OUTPUT_PPTX}!")
