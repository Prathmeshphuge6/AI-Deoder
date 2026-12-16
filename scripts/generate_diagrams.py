import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs("diagrams", exist_ok=True)
os.makedirs("output_screens", exist_ok=True)

# -------------------------------------------------------------
# 1. ER DIAGRAM
# -------------------------------------------------------------
def create_er_diagram():
    fig, ax = plt.subplots(figsize=(12, 8), dpi=300)
    ax.set_facecolor('#f8fafc')
    fig.patch.set_facecolor('#ffffff')

    def draw_entity(x, y, title, attrs, w=3.0, h=2.0):
        # Header box
        rect_h = patches.FancyBboxPatch((x, y + h - 0.45), w, 0.45, boxstyle="round,pad=0.02,rounding_size=0.08",
                                        facecolor='#1e293b', edgecolor='#0f172a', linewidth=1.5)
        ax.add_patch(rect_h)
        ax.text(x + w/2, y + h - 0.22, title, color='#ffffff', weight='bold', fontsize=11, ha='center', va='center')

        # Body box
        rect_b = patches.FancyBboxPatch((x, y), w, h - 0.45, boxstyle="round,pad=0.02,rounding_size=0.08",
                                        facecolor='#ffffff', edgecolor='#cbd5e1', linewidth=1.5)
        ax.add_patch(rect_b)

        # Attributes text
        line_y = y + h - 0.7
        for attr, is_pk, is_fk in attrs:
            prefix = "[PK] " if is_pk else ("[FK] " if is_fk else "  •  ")
            color = "#b91c1c" if is_pk else ("#2563eb" if is_fk else "#334155")
            ax.text(x + 0.15, line_y, prefix + attr, color=color, fontsize=8.5, va='center', family='monospace')
            line_y -= 0.25

    # Entities
    draw_entity(0.5, 5.0, "USER / STUDENT", [
        ("id", True, False),
        ("student_name", False, False),
        ("track", False, False),
        ("created_at", False, False)
    ], w=2.8, h=1.8)

    draw_entity(4.5, 5.0, "QUIZ_ATTEMPT", [
        ("id", True, False),
        ("student_name", False, False),
        ("score", False, False),
        ("total_questions", False, False),
        ("percentage", False, False),
        ("topic_breakdown", False, False),
        ("created_at", False, False)
    ], w=3.0, h=2.5)

    draw_entity(8.5, 5.0, "QUIZ_ANSWER_RECORD", [
        ("id", True, False),
        ("attempt_id", False, True),
        ("question_id", False, False),
        ("topic", False, False),
        ("selected_option", False, False),
        ("correct_option", False, False),
        ("is_correct", False, False)
    ], w=3.2, h=2.5)

    draw_entity(1.5, 1.2, "CHAT_MESSAGE", [
        ("id", True, False),
        ("student_name", False, False),
        ("topic", False, False),
        ("experience_level", False, False),
        ("role", False, False),
        ("content", False, False),
        ("ai_mode", False, False)
    ], w=3.0, h=2.5)

    draw_entity(6.5, 1.2, "CODE_ACTIVITY", [
        ("id", True, False),
        ("student_name", False, False),
        ("activity_type", False, False),
        ("code_snippet", False, False),
        ("is_valid", False, False),
        ("exit_code", False, False),
        ("error_type", False, False),
        ("execution_time_ms", False, False)
    ], w=3.2, h=2.7)

    # Relationship Arrows
    def draw_arrow(x1, y1, x2, y2, label="1:N"):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color="#475569", lw=1.5, ls="--"))
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        ax.text(mid_x, mid_y + 0.15, label, fontsize=8, color="#0f172a", weight="bold",
                bbox=dict(boxstyle="square,pad=0.2", facecolor="#e2e8f0", edgecolor="none"))

    draw_arrow(3.3, 5.9, 4.5, 5.9, "1 : N")
    draw_arrow(7.5, 5.9, 8.5, 5.9, "1 : N")
    draw_arrow(1.9, 5.0, 3.0, 3.7, "1 : N")
    draw_arrow(3.3, 5.2, 6.5, 3.7, "1 : N")

    ax.set_xlim(0, 12)
    ax.set_ylim(0.5, 8.2)
    ax.axis('off')
    ax.set_title("Entity-Relationship (ER) Diagram: AI Programming Tutor Database",
                 fontsize=14, weight='bold', pad=15, color='#0f172a')

    plt.tight_layout()
    plt.savefig("diagrams/er_diagram.png", dpi=300)
    plt.close()
    print("ER Diagram generated.")

# -------------------------------------------------------------
# 2. USE CASE DIAGRAM
# -------------------------------------------------------------
def create_use_case_diagram():
    fig, ax = plt.subplots(figsize=(12, 8), dpi=300)
    ax.set_facecolor('#ffffff')
    fig.patch.set_facecolor('#ffffff')

    # System Boundary Box
    rect = patches.FancyBboxPatch((3.0, 0.5), 6.2, 7.0, boxstyle="square,pad=0.1",
                                  facecolor='#f8fafc', edgecolor='#64748b', linewidth=2)
    ax.add_patch(rect)
    ax.text(6.1, 7.25, "System Boundary: AI Adaptive Programming Tutor", fontsize=12,
            weight='bold', ha='center', color='#0f172a')

    # Actors
    def draw_actor(x, y, name):
        # Head
        circle = patches.Circle((x, y + 0.5), 0.22, facecolor='#ffffff', edgecolor='#1e293b', linewidth=2)
        ax.add_patch(circle)
        # Body
        ax.plot([x, x], [y + 0.28, y - 0.2], color='#1e293b', linewidth=2)
        # Arms
        ax.plot([x - 0.35, x + 0.35], [y + 0.1, y + 0.1], color='#1e293b', linewidth=2)
        # Legs
        ax.plot([x, x - 0.25], [y - 0.2, y - 0.6], color='#1e293b', linewidth=2)
        ax.plot([x, x + 0.25], [y - 0.2, y - 0.6], color='#1e293b', linewidth=2)
        # Label
        ax.text(x, y - 0.85, name, fontsize=10, weight='bold', ha='center', color='#0f172a')

    draw_actor(1.5, 4.0, "Student / Learner")
    draw_actor(10.5, 5.0, "Gemini Flash AI\n(External Provider)")
    draw_actor(10.5, 2.0, "Subprocess Runner\n& AST Engine")

    # Use cases
    use_cases = [
        (6.1, 6.5, "UC-1: Select Topic & Experience Track"),
        (6.1, 5.7, "UC-2: Ask Programming Tutor Question"),
        (6.1, 4.9, "UC-3: AST Static Syntax Analysis"),
        (6.1, 4.1, "UC-4: Run Python Code in Isolated Subprocess"),
        (6.1, 3.3, "UC-5: Review Diagnostics & Suggested Fixes"),
        (6.1, 2.5, "UC-6: Attempt Curriculum Multiple-Choice Quiz"),
        (6.1, 1.7, "UC-7: Evaluate Quiz & Persist Answers"),
        (6.1, 0.9, "UC-8: View Learning Analytics & Recommendations")
    ]

    for (cx, cy, label) in use_cases:
        ellipse = patches.Ellipse((cx, cy), 4.2, 0.55, facecolor='#e0e7ff', edgecolor='#4338ca', linewidth=1.5)
        ax.add_patch(ellipse)
        ax.text(cx, cy, label, fontsize=8.5, weight='semibold', ha='center', va='center', color='#1e1b4b')

        # Connect Actor Student to all use cases
        ax.plot([1.8, cx - 2.0], [4.0, cy], color='#64748b', linewidth=1.2)

    # Connect Gemini AI to UC-2 & UC-5
    ax.plot([10.2, 8.2], [5.0, 5.7], color='#64748b', linewidth=1.2, ls="--")
    ax.plot([10.2, 8.2], [5.0, 3.3], color='#64748b', linewidth=1.2, ls="--")

    # Connect AST Engine & Runner to UC-3 & UC-4
    ax.plot([10.2, 8.2], [2.0, 4.9], color='#64748b', linewidth=1.2, ls="--")
    ax.plot([10.2, 8.2], [2.0, 4.1], color='#64748b', linewidth=1.2, ls="--")

    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7.8)
    ax.axis('off')
    ax.set_title("UML Use Case Diagram: Actors and Functional Scenarios",
                 fontsize=14, weight='bold', pad=15, color='#0f172a')

    plt.tight_layout()
    plt.savefig("diagrams/use_case_diagram.png", dpi=300)
    plt.close()
    print("Use Case Diagram generated.")

# -------------------------------------------------------------
# 3. CLASS DIAGRAM
# -------------------------------------------------------------
def create_class_diagram():
    fig, ax = plt.subplots(figsize=(13, 8.5), dpi=300)
    ax.set_facecolor('#f8fafc')
    fig.patch.set_facecolor('#ffffff')

    def draw_class_box(x, y, name, attrs, methods, w=3.4, h=2.5):
        # Class Header
        rect_h = patches.Rectangle((x, y + h - 0.45), w, 0.45, facecolor='#312e81', edgecolor='#1e1b4b', linewidth=1.2)
        ax.add_patch(rect_h)
        ax.text(x + w/2, y + h - 0.22, name, color='#ffffff', weight='bold', fontsize=9.5, ha='center', va='center')

        # Attributes section
        attr_h = len(attrs) * 0.22 + 0.15
        rect_a = patches.Rectangle((x, y + h - 0.45 - attr_h), w, attr_h, facecolor='#ffffff', edgecolor='#94a3b8', linewidth=1.2)
        ax.add_patch(rect_a)
        ay = y + h - 0.6
        for attr in attrs:
            ax.text(x + 0.12, ay, attr, fontsize=7.5, color='#1e293b', va='center', family='monospace')
            ay -= 0.22

        # Methods section
        method_h = len(methods) * 0.22 + 0.15
        rect_m = patches.Rectangle((x, y + h - 0.45 - attr_h - method_h), w, method_h, facecolor='#f1f5f9', edgecolor='#94a3b8', linewidth=1.2)
        ax.add_patch(rect_m)
        my = y + h - 0.45 - attr_h - 0.15
        for m in methods:
            ax.text(x + 0.12, my, m, fontsize=7.5, color='#0f172a', va='center', family='monospace')
            my -= 0.22

    # Draw Classes
    draw_class_box(0.5, 4.8, "CodeAnalysisService", [
        "- PYTHON_BUILTINS: Set[str]"
    ], [
        "+ analyze(code: str): CodeAnalyzeResponse",
        "- _suggest_for_syntax_error(e): str",
        "- _detect_syntax_traps(lines): List",
        "- _extract_ast_summary(tree): ASTSummary",
        "- _check_indentation(lines): Warning"
    ], w=3.6, h=2.2)

    draw_class_box(4.7, 4.8, "CodeRunnerService", [
        "- TIMEOUT_SECONDS: 5.0",
        "- MAX_OUTPUT_LENGTH: 4000"
    ], [
        "+ run_code(code: str): CodeRunResponse"
    ], w=3.4, h=1.6)

    draw_class_box(8.7, 4.8, "AIService", [
        "- DEFAULT_MODEL: str",
        "- API_KEY: str"
    ], [
        "+ chat_tutor(msg, topic, level): Dict",
        "+ explain_code(code, topic): Dict",
        "+ debug_code(code, err_ctx): Dict",
        "- _demo_tutor_response(): Dict",
        "- _demo_debug_code(): Dict"
    ], w=3.8, h=2.5)

    draw_class_box(0.5, 1.0, "QuizService", [
        "- BUILTIN_QUESTIONS: List[Dict]"
    ], [
        "+ get_all_questions(): List[QuizQ]",
        "+ evaluate_quiz(answers): Tuple"
    ], w=3.6, h=1.7)

    draw_class_box(4.7, 1.0, "QuizAttempt (Model)", [
        "+ id: int [PK]",
        "+ student_name: str",
        "+ score: int",
        "+ percentage: float",
        "+ topic_breakdown: str"
    ], [
        "+ created_at: datetime"
    ], w=3.4, h=2.1)

    draw_class_box(8.7, 1.0, "CodeActivity (Model)", [
        "+ id: int [PK]",
        "+ student_name: str",
        "+ activity_type: str",
        "+ is_valid: bool",
        "+ execution_time_ms: float"
    ], [
        "+ created_at: datetime"
    ], w=3.8, h=2.1)

    # Association lines
    ax.plot([4.1, 4.7], [5.8, 5.8], color='#475569', lw=1.5, ls=":")
    ax.plot([8.1, 8.7], [5.8, 5.8], color='#475569', lw=1.5, ls=":")
    ax.plot([4.1, 4.7], [1.8, 1.8], color='#475569', lw=1.5, ls="-")

    ax.set_xlim(0, 13)
    ax.set_ylim(0.5, 7.8)
    ax.axis('off')
    ax.set_title("UML Class Diagram: Services, Models, and Controller Logic",
                 fontsize=14, weight='bold', pad=15, color='#0f172a')

    plt.tight_layout()
    plt.savefig("diagrams/class_diagram.png", dpi=300)
    plt.close()
    print("Class Diagram generated.")

# -------------------------------------------------------------
# 4. ACTIVITY DIAGRAM
# -------------------------------------------------------------
def create_activity_diagram():
    fig, ax = plt.subplots(figsize=(10, 9), dpi=300)
    ax.set_facecolor('#ffffff')
    fig.patch.set_facecolor('#ffffff')

    def draw_action(x, y, text, w=3.6, h=0.6, color='#dbeafe', border='#1d4ed8'):
        rect = patches.FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.05,rounding_size=0.15",
                                      facecolor=color, edgecolor=border, linewidth=1.5)
        ax.add_patch(rect)
        ax.text(x, y, text, fontsize=9, weight='bold', ha='center', va='center', color='#1e293b')

    def draw_decision(x, y, label, w=1.6, h=0.7):
        pts = [[x, y + h/2], [x + w/2, y], [x, y - h/2], [x - w/2, y]]
        poly = patches.Polygon(pts, closed=True, facecolor='#fef3c7', edgecolor='#d97706', linewidth=1.5)
        ax.add_patch(poly)
        ax.text(x, y, label, fontsize=8, weight='bold', ha='center', va='center', color='#78350f')

    # Start Node
    start = patches.Circle((5.0, 8.2), 0.18, facecolor='#0f172a', edgecolor='#0f172a')
    ax.add_patch(start)
    ax.text(5.0, 8.5, "Start", fontsize=9, weight='bold', ha='center', color='#0f172a')

    # Actions Flow
    draw_action(5.0, 7.4, "Student Launches Platform / Dashboard")
    draw_action(5.0, 6.4, "Select Track (Beginner/Interm) & Topic")

    # Decision on Module
    draw_decision(5.0, 5.2, "Activity\nChoice?")

    # Branch 1: AI Tutor
    draw_action(1.8, 4.2, "Ask AI Tutor Question", w=2.8)
    draw_action(1.8, 3.2, "Generate Scaffolding / Code", w=2.8)

    # Branch 2: Code Lab
    draw_action(5.0, 4.2, "Edit Code in Code Lab", w=2.8)
    draw_decision(5.0, 3.2, "Analyze / Run?")
    draw_action(4.0, 2.2, "AST Syntax Check", w=2.2)
    draw_action(6.0, 2.2, "Subprocess Execution", w=2.2)

    # Branch 3: Quiz
    draw_action(8.2, 4.2, "Attempt 12-Question Quiz", w=2.8)
    draw_action(8.2, 3.2, "Submit & Evaluate Score", w=2.8)
    draw_action(8.2, 2.2, "Persist Record in SQLite", w=2.8)

    # Merge Node
    draw_action(5.0, 1.2, "Compute Progress & Rule-Based Recommendation", w=4.5, color='#dcfce7', border='#15803d')

    # End Node
    end_outer = patches.Circle((5.0, 0.4), 0.22, facecolor='none', edgecolor='#0f172a', linewidth=2)
    end_inner = patches.Circle((5.0, 0.4), 0.14, facecolor='#0f172a', edgecolor='#0f172a')
    ax.add_patch(end_outer)
    ax.add_patch(end_inner)
    ax.text(5.0, 0.05, "Continuous Learning Loop", fontsize=8.5, weight='bold', ha='center', color='#0f172a')

    # Arrows
    def arrow(x1, y1, x2, y2, txt=""):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color="#334155", lw=1.3))
        if txt:
            ax.text((x1+x2)/2 + 0.1, (y1+y2)/2, txt, fontsize=7.5, color='#475569', weight='bold')

    arrow(5.0, 8.0, 5.0, 7.7)
    arrow(5.0, 7.1, 5.0, 6.7)
    arrow(5.0, 6.1, 5.0, 5.6)

    arrow(4.2, 5.2, 1.8, 4.5, "Tutor")
    arrow(5.0, 4.9, 5.0, 4.5, "Code Lab")
    arrow(5.8, 5.2, 8.2, 4.5, "Quiz")

    arrow(1.8, 3.9, 1.8, 3.5)
    arrow(5.0, 3.9, 5.0, 3.6)
    arrow(8.2, 3.9, 8.2, 3.5)
    arrow(8.2, 2.9, 8.2, 2.5)

    arrow(4.5, 2.9, 4.0, 2.5, "Analyze")
    arrow(5.5, 2.9, 6.0, 2.5, "Run")

    arrow(1.8, 2.9, 4.0, 1.45)
    arrow(4.0, 1.9, 4.5, 1.5)
    arrow(6.0, 1.9, 5.5, 1.5)
    arrow(8.2, 1.9, 6.0, 1.45)

    arrow(5.0, 0.9, 5.0, 0.65)

    ax.set_xlim(0, 10)
    ax.set_ylim(-0.2, 8.8)
    ax.axis('off')
    ax.set_title("UML Activity Diagram: Student Workflow & Pedagogical Feedback Loop",
                 fontsize=13, weight='bold', pad=15, color='#0f172a')

    plt.tight_layout()
    plt.savefig("diagrams/activity_diagram.png", dpi=300)
    plt.close()
    print("Activity Diagram generated.")

# -------------------------------------------------------------
# 5. SEQUENCE DIAGRAM
# -------------------------------------------------------------
def create_sequence_diagram():
    fig, ax = plt.subplots(figsize=(12, 8), dpi=300)
    ax.set_facecolor('#ffffff')
    fig.patch.set_facecolor('#ffffff')

    lifelines = [
        (1.5, "Student (UI)"),
        (4.0, "FastAPI Router"),
        (6.5, "AST / Runner Svc"),
        (9.0, "Gemini Flash AI"),
        (11.0, "SQLite Database")
    ]

    for x, name in lifelines:
        # Header box
        rect = patches.FancyBboxPatch((x - 0.9, 7.0), 1.8, 0.5, boxstyle="round,pad=0.03",
                                      facecolor='#1e293b', edgecolor='#0f172a')
        ax.add_patch(rect)
        ax.text(x, 7.25, name, color='#ffffff', weight='bold', fontsize=8.5, ha='center', va='center')
        # Dashed lifeline
        ax.plot([x, x], [6.9, 0.5], color='#94a3b8', lw=1.2, ls="--")

    # Sequence Messages
    seq_msgs = [
        (1.5, 4.0, 6.3, "1. Click 'Analyze Code' (code_snippet)", True),
        (4.0, 6.5, 5.8, "2. ast.parse() + compile checks", True),
        (6.5, 4.0, 5.3, "3. Return AST errors & metrics", False),
        (4.0, 11.0, 4.8, "4. Log CodeActivity record", True),
        (4.0, 1.5, 4.3, "5. Display Syntax Errors / Line Highlights", False),
        (1.5, 4.0, 3.8, "6. Request 'Debug / Fix' assistance", True),
        (4.0, 9.0, 3.3, "7. Generate contextual correction (REST)", True),
        (9.0, 4.0, 2.8, "8. Return suggested fix & analysis", False),
        (4.0, 1.5, 2.3, "9. Render reviewable fix & 'Replace' button", False),
        (1.5, 4.0, 1.8, "10. Submit Quiz Answers (Dict)", True),
        (4.0, 11.0, 1.3, "11. Save QuizAttempt + calculate score", True),
        (4.0, 1.5, 0.8, "12. Render Score Gauge & Recommendations", False)
    ]

    for (x1, x2, y, msg, is_call) in seq_msgs:
        color = "#2563eb" if is_call else "#059669"
        ls = "-" if is_call else "--"
        ax.annotate('', xy=(x2, y), xytext=(x1, y),
                    arrowprops=dict(arrowstyle="->", color=color, lw=1.3, ls=ls))
        mid_x = (x1 + x2) / 2
        ax.text(mid_x, y + 0.12, msg, fontsize=7.5, weight='semibold', ha='center', color='#1e293b',
                bbox=dict(boxstyle="square,pad=0.1", facecolor='#ffffff', edgecolor='none'))

    ax.set_xlim(0, 12.5)
    ax.set_ylim(0.2, 7.8)
    ax.axis('off')
    ax.set_title("UML Sequence Diagram: Code Analysis & Adaptive Quiz Feedback Pipeline",
                 fontsize=13, weight='bold', pad=15, color='#0f172a')

    plt.tight_layout()
    plt.savefig("diagrams/sequence_diagram.png", dpi=300)
    plt.close()
    print("Sequence Diagram generated.")

# -------------------------------------------------------------
# 6. OUTPUT SCREEN VISUALS (For Section 11 Screenshots)
# -------------------------------------------------------------
def create_screen_visuals():
    screens = [
        ("output_screens/screen_dashboard.png", "Figure 11.1: Student Dashboard & Curriculum Overview", [
            ("Welcome Alex Rivera (Beginner Track)", "#4f46e5"),
            ("Adaptive Recommendation: For & While Loops", "#d97706"),
            ("Quizzes Taken: 2  |  Avg Score: 100.0%  |  AST Analyses: 5  |  Runs: 4", "#059669"),
            ("Curriculum Topics: Variables, Loops, Functions, Lists, Strings, Errors", "#334155")
        ]),
        ("output_screens/screen_tutor.png", "Figure 11.2: AI Programming Tutor (Contextual Guidance)", [
            ("Topic: Loops & Iterations  |  Level: Beginner  |  Mode: Gemini Flash", "#4f46e5"),
            ("Student: 'How does for loop with range() work in Python?'", "#2563eb"),
            ("AI Tutor: 'range(5) generates numbers 0 to 4. Here is the blueprint:'", "#059669"),
            ("Interactive Code: for i in range(5): print(f'Iteration {i}') [Test in Lab]", "#0f172a")
        ]),
        ("output_screens/screen_ast_diagnostics.png", "Figure 11.3: Code Lab - AST Syntax Error Diagnostics", [
            ("Code: def calculate_area(width, height)  <- Missing colon", "#b91c1c"),
            ("AST Parser: SyntaxError at Line 2, Column 38", "#dc2626"),
            ("Actionable Suggestion: Did you forget a colon ':' at the end of 'def' statement?", "#d97706"),
            ("Structural Tree: 0 functions defined, 0 classes, compilation blocked", "#475569")
        ]),
        ("output_screens/screen_runner.png", "Figure 11.4: Code Lab - Subprocess Runner & Console", [
            ("Execution Status: Exit Code 0  |  Duration: 64.78 ms", "#059669"),
            ("Standard Output: 'Original: [1, 2, 3, 4] Even Squares: [4, 16] Sum: 20'", "#0f172a"),
            ("Sandbox Disclaimer: Localhost isolated subprocess (5s limit, capped output)", "#d97706"),
            ("Security Notice: Docker container isolation required for production deployment", "#475569")
        ]),
        ("output_screens/screen_debugger.png", "Figure 11.5: Intelligent Debugger & Reviewable Fix", [
            ("Detected Bug: Single '=' assignment inside conditional if statement", "#d97706"),
            ("Root Cause: A single '=' assigns values; '==' is required to compare equality", "#2563eb"),
            ("Suggested Correction: if user_score == 100: print('Perfect')", "#059669"),
            ("Interactive Button: [Replace Editor Code] - Reviewed before replacement", "#4f46e5")
        ]),
        ("output_screens/screen_quiz.png", "Figure 11.6: Interactive Practice & Quiz Assessment", [
            ("Question 3 of 12: 'What is the output of 2 ** 3 ** 2 in Python?'", "#1e293b"),
            ("Difficulty: Intermediate  |  Topic: Operators & Expressions", "#4f46e5"),
            ("Options: A) 64   B) 512 [Selected]   C) 36   D) 18", "#2563eb"),
            ("Navigation: [Previous]  [Question Jump Pills 1-12]  [Next Question]", "#475569")
        ]),
        ("output_screens/screen_quiz_results.png", "Figure 11.7: Quiz Evaluation & Explanation Review", [
            ("Attempt Summary: Score 12 / 12  |  Percentage: 100.0%  |  Status: Mastered", "#059669"),
            ("Persistence: Saved to SQLite database (Attempt #5)", "#4f46e5"),
            ("Topic Breakdown: Variables (100%), Operators (100%), Loops (100%)", "#2563eb"),
            ("Explanation: '** operator has right-to-left associativity: 2**(3**2) = 512'", "#334155")
        ]),
        ("output_screens/screen_analytics.png", "Figure 11.8: Learning Analytics & Recharts Graphs", [
            ("Recharts Score Progression: Plotting scores across chronological attempts", "#4f46e5"),
            ("Topic Mastery Breakdown: Accuracy bars across all 8 curriculum domains", "#059669"),
            ("Common Mistake Categories: SyntaxError (40%), Missing Colon (30%)", "#d97706"),
            ("Adaptive Rule Recommendation: 'Targeting Functions will elevate proficiency'", "#2563eb")
        ])
    ]

    for filepath, title, boxes in screens:
        fig, ax = plt.subplots(figsize=(10, 5.5), dpi=300)
        ax.set_facecolor('#0f172a')
        fig.patch.set_facecolor('#0b0f19')

        # Top title bar
        rect_t = patches.Rectangle((0, 4.6), 10, 0.9, facecolor='#1e293b')
        ax.add_patch(rect_t)
        ax.text(5, 5.05, title, fontsize=11, weight='bold', color='#f8fafc', ha='center', va='center')

        # Content blocks
        y_pos = 3.8
        for text, border_c in boxes:
            rect_b = patches.FancyBboxPatch((0.5, y_pos - 0.35), 9.0, 0.7, boxstyle="round,pad=0.03",
                                            facecolor='#1e293b', edgecolor=border_c, linewidth=1.5)
            ax.add_patch(rect_b)
            ax.text(0.8, y_pos, text, fontsize=9.5, color='#e2e8f0', va='center', weight='semibold')
            y_pos -= 0.95

        ax.set_xlim(0, 10)
        ax.set_ylim(0.5, 5.5)
        ax.axis('off')
        plt.tight_layout()
        plt.savefig(filepath, dpi=300)
        plt.close()
    print("All 8 Screen Visuals generated.")

if __name__ == "__main__":
    create_er_diagram()
    create_use_case_diagram()
    create_class_diagram()
    create_activity_diagram()
    create_sequence_diagram()
    create_screen_visuals()
