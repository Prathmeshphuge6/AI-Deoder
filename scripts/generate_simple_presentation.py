import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

OUTPUT_SIMPLE_PPTX = "Simple_Presentation.pptx"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Theme Colors
BG_COLOR = RGBColor(15, 23, 42)         # Deep Navy (#0F172A)
CARD_BG = RGBColor(30, 41, 59)          # Card Slate (#1E293B)
TEXT_WHITE = RGBColor(255, 255, 255)
TEXT_MUTED = RGBColor(203, 213, 225)    # Light gray text
ACCENT_CYAN = RGBColor(56, 189, 248)    # Cyan
ACCENT_GREEN = RGBColor(74, 222, 128)   # Green
ACCENT_YELLOW = RGBColor(250, 204, 21)  # Yellow

def set_bg(slide):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = BG_COLOR
    bg.line.fill.background()

def add_simple_slide(title, subtitle, bullets, accent=ACCENT_CYAN):
    slide = prs.slides.add_slide(blank_layout)
    set_bg(slide)

    # Subtitle / Tag
    tb_sub = slide.shapes.add_textbox(Inches(1.2), Inches(0.8), Inches(11.0), Inches(0.5))
    p_sub = tb_sub.text_frame.paragraphs[0]
    p_sub.text = subtitle.upper()
    p_sub.font.size = Pt(13)
    p_sub.font.bold = True
    p_sub.font.color.rgb = accent

    # Title
    tb_title = slide.shapes.add_textbox(Inches(1.2), Inches(1.3), Inches(11.0), Inches(0.9))
    p_title = tb_title.text_frame.paragraphs[0]
    p_title.text = title
    p_title.font.size = Pt(28)
    p_title.font.bold = True
    p_title.font.color.rgb = TEXT_WHITE

    # Bullets Container Card
    top_pos = 2.4
    card_height = 4.4
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(top_pos), Inches(10.9), Inches(card_height))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = RGBColor(51, 65, 85)
    card.line.width = Pt(1.5)

    tb_content = slide.shapes.add_textbox(Inches(1.6), Inches(top_pos + 0.3), Inches(10.1), Inches(card_height - 0.6))
    tf = tb_content.text_frame
    tf.word_wrap = True

    for idx, (b_title, b_desc) in enumerate(bullets):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(20)
        
        # Bullet title
        r1 = p.add_run()
        r1.text = f"✔  {b_title}: "
        r1.font.bold = True
        r1.font.size = Pt(18)
        r1.font.color.rgb = accent

        # Bullet description
        r2 = p.add_run()
        r2.text = b_desc
        r2.font.size = Pt(17)
        r2.font.color.rgb = TEXT_MUTED

    return slide

# ==============================================================
# SLIDE 1: SIMPLE TITLE SLIDE
# ==============================================================
s1 = prs.slides.add_slide(blank_layout)
set_bg(s1)

tb = s1.shapes.add_textbox(Inches(1.5), Inches(1.8), Inches(10.33), Inches(4.5))
tf = tb.text_frame
tf.word_wrap = True

p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
p.text = "FIELD PROJECT PRESENTATION"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = ACCENT_CYAN
p.space_after = Pt(18)

p2 = tf.add_paragraph()
p2.alignment = PP_ALIGN.CENTER
p2.text = "AI-Based Adaptive Programming Tutor\n& Code Debugger"
p2.font.size = Pt(34)
p2.font.bold = True
p2.font.color.rgb = TEXT_WHITE
p2.space_after = Pt(24)

p3 = tf.add_paragraph()
p3.alignment = PP_ALIGN.CENTER
p3.text = "A simple web app that helps beginners learn Python without fear."
p3.font.size = Pt(18)
p3.font.color.rgb = TEXT_MUTED
p3.space_after = Pt(32)

p4 = tf.add_paragraph()
p4.alignment = PP_ALIGN.CENTER
p4.text = "Student: Alex Rivera  |  TY B.Sc. (AIML)  |  Guide: Prof. Sonali Vipul Abhang"
p4.font.size = Pt(14)
p4.font.bold = True
p4.font.color.rgb = ACCENT_GREEN

# ==============================================================
# SLIDE 2: THE PROBLEM (WHY THIS PROJECT?)
# ==============================================================
add_simple_slide(
    title="The Problem for Beginner Students",
    subtitle="Why Did We Build This?",
    bullets=[
        ("Teachers Cannot Sit with Everyone", "In college labs, 1 teacher has 50+ students. Beginners wait a long time for small doubts."),
        ("Errors are Confusing", "Python error messages are technical and scary. Beginners don't know what is wrong."),
        ("ChatGPT Gives Full Answers", "Students copy-paste without understanding the logic.")
    ],
    accent=ACCENT_YELLOW
)

# ==============================================================
# SLIDE 3: THE SOLUTION (WHAT DOES IT DO?)
# ==============================================================
add_simple_slide(
    title="Our Solution: A Personal AI Tutor",
    subtitle="What Does This App Do?",
    bullets=[
        ("Explains Like a Teacher", "Friendly AI chatbot that explains Python step-by-step for beginners."),
        ("Finds Mistakes Before Running", "Checks syntax errors (like missing colons) before the code even runs."),
        ("Safe Code Runner", "Runs Python code in a safe window. If there is an infinite loop, it stops in 5 seconds.")
    ],
    accent=ACCENT_CYAN
)

# ==============================================================
# SLIDE 4: KEY FEATURES (HOW IT HELPS)
# ==============================================================
add_simple_slide(
    title="Main Features of the Application",
    subtitle="Key Features",
    bullets=[
        ("1. AI Chat Tutor", "Ask any question about loops, functions, or errors. Get simple examples."),
        ("2. Code Lab & Debugger", "Write Python code, click 'Analyze' or 'Run', and see suggested fixes."),
        ("3. Practice Quiz & Analytics", "12 simple questions. Saves your scores and shows graphs of your progress.")
    ],
    accent=ACCENT_GREEN
)

# ==============================================================
# SLIDE 5: TECHNOLOGIES USED
# ==============================================================
add_simple_slide(
    title="Simple Technologies Used",
    subtitle="Tech Stack",
    bullets=[
        ("Frontend (Website)", "React + Tailwind CSS (makes the website look clean and modern)."),
        ("Backend (Logic)", "Python + FastAPI (handles code analysis and running the scripts)."),
        ("AI & Database", "Google Gemini AI (for smart explanations) + SQLite (saves quiz scores).")
    ],
    accent=ACCENT_CYAN
)

# ==============================================================
# SLIDE 6: HOW IT WORKS (SIMPLE FLOW)
# ==============================================================
add_simple_slide(
    title="How a Student Uses the App",
    subtitle="Student Workflow",
    bullets=[
        ("Step 1: Ask or Learn", "Student chats with the AI tutor to understand a Python topic (e.g. For Loops)."),
        ("Step 2: Practice Code", "Student writes code in the Code Lab. The app checks syntax and runs the code safely."),
        ("Step 3: Test & Improve", "Student takes a 12-question quiz. The app shows their score and suggests what to study next.")
    ],
    accent=ACCENT_YELLOW
)

# ==============================================================
# SLIDE 7: CONCLUSION
# ==============================================================
add_simple_slide(
    title="Conclusion & Future Scope",
    subtitle="Summary",
    bullets=[
        ("What We Made", "A working MVP that helps students learn Python with confidence and zero fear of errors."),
        ("Future Scope", "Add more languages like C++ and Java, and add college lecture notes to the AI."),
        ("Final Takeaway", "It acts like a friendly 24/7 lab assistant for every student!")
    ],
    accent=ACCENT_GREEN
)

prs.save(OUTPUT_SIMPLE_PPTX)
print(f"Simple presentation created successfully: {OUTPUT_SIMPLE_PPTX}")
