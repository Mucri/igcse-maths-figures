"""INTRODUCTION module pages for the 0580 cartridge, styled to match the AS Physics (9702) intro pages.
Pages, in AS Physics order: Welcome!, Course Structure and Content Overview, Syllabus, Assessment overview.
Run: python3 intro.py  -> out/intro-0N-*.html. build_cartridge.py puts them in their own INTRODUCTION module.
Facts and page numbers come from the 0580 syllabus for 2025-2027 (version 3)."""
import os
from builder import asc
from plan import TOPICS, SYLLABUS_URL

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out")
COURSE = "Cambridge IGCSE Mathematics (0580) &middot; Syllabus 2025&ndash;2027"
H = "font-family:Georgia, 'Times New Roman', serif;"
BOX = "background:#FFFFFF; border:1px solid #E2E8F0; border-radius:8px; padding:24px 26px; margin-bottom:24px;"
CELL = "border:1px solid #E2E8F0; padding:9px 12px; text-align:left; vertical-align:top;"

def b(t): return '<strong style="color:#141033;">%s</strong>' % t
def p(t, last=False): return '<p%s>%s</p>' % (' style="margin:0;"' if last else "", t)
def lead(*paras):
    ps = "".join('<p style="margin:0 0 %dpx 0; font-size:1.05rem;">%s</p>' % (0 if i == len(paras) - 1 else 16, t)
                 for i, t in enumerate(paras))
    return '<div style="%s border-left:5px solid #E67E22;">%s</div>' % (BOX, ps)
def section(title, *body):
    return ('<div style="%s">\n<h2 style="%s color:#141033; border-bottom:2px solid #E2E8F0; padding-bottom:8px; '
            'margin-top:0; font-size:1.5rem;">%s</h2>\n%s\n</div>\n' % (BOX, H, title, "".join(body)))
def ul(items):
    return ('<ul style="padding-left:22px; margin:0 0 12px 0;">%s</ul>'
            % "".join('<li style="margin-bottom:4px;">%s</li>' % i for i in items))
def table(head, rows, minw=260):
    th = "".join('<th style="background:#141033; color:#FFFFFF; border:1px solid #E2E8F0; padding:9px 12px; text-align:left;">%s</th>' % h for h in head)
    tr = "".join("<tr>%s</tr>" % "".join('<td style="%s%s">%s</td>' % (CELL, "background:#F8FAFC;" if r % 2 else "", c) for c in row)
                 for r, row in enumerate(rows))
    return ('<div style="overflow-x:auto;"><table style="border-collapse:collapse; width:100%%; min-width:%dpx; margin:12px 0; '
            'font-size:0.97rem;"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (minw, th, tr))
def trait(name, text):
    return ('<div style="background:#F8FAFC; border:1px solid #E2E8F0; border-left:4px solid #E67E22; border-radius:6px; '
            'padding:12px 16px; margin-bottom:10px;"><p style="margin:0 0 2px 0; color:#E67E22;">%s</p><p style="margin:0;">%s</p></div>' % (name, text))
def after(label, title, text):
    return ('<div style="background:#141033; color:#FFFFFF; border-radius:8px; padding:22px 26px; margin-bottom:24px;">'
            '<p style="margin:0; color:#E67E22; font-size:0.85rem;">%s</p><p style="margin:8px 0 0 0; color:#FFFFFF; font-size:1.05rem;">'
            '<strong style="color:#FFFFFF;">%s</strong> %s</p></div>' % (label, title, text))
def page(h1, *parts):
    return asc(
        '<div style="font-family:\'Segoe UI\', Tahoma, Geneva, Verdana, sans-serif; line-height:1.7; color:#2C3E50; '
        'background:#F4F7F9; padding:16px; max-width:900px; margin:0 auto;">\n'
        '<div style="background:#141033; color:#FFFFFF; padding:34px 22px 28px 22px; text-align:center; border-radius:8px; margin-bottom:24px;">'
        '<h1 style="%s color:#FFFFFF; font-size:2rem; margin:0 0 8px 0;">%s</h1>'
        '<p style="margin:0; color:#E2E8F0; font-size:1.05rem;">%s</p></div>\n' % (H, h1, COURSE)
        + "\n".join(parts) +
        '\n<div style="background:#141033; color:#ECF0F1; text-align:center; padding:18px; font-size:0.9rem; border-radius:8px;">%s</div></div>' % COURSE)

# (file, Canvas page title, page)
welcome = page("Welcome to IGCSE Mathematics",
    lead("Welcome to the %s. Mathematics is the language of pattern, quantity and shape. In this course you will build fluency "
         "with number, algebra, geometry, trigonometry, probability and statistics, and learn to use them to solve problems in "
         "real situations. It is a strong foundation for further study in mathematics, the sciences, economics, engineering and many other fields."
         % b("Cambridge IGCSE Mathematics course (0580)"),
         "The course is designed for %s. Each lesson takes you through new ideas step by step, so you can study at your own pace "
         "while building confidence in mathematical reasoning and problem-solving." % b("independent learning")),
    section("What You Will Develop",
        ul(["a feel for number, and an understanding of the significance of your results",
            "the techniques to calculate accurately, with and without a calculator",
            "the ability to choose a strategy, reason logically and draw conclusions",
            "the skill of communicating your methods clearly, using correct notation",
            "an understanding of how the different areas of mathematics connect"]),
        p("The topics you will study and how the course is organised are set out on the next page, <em>Course Structure</em>.", True)),
    section("How Each Lesson Works",
        p("Every lesson follows the same layout, so you always know where to find things. Each one includes:"),
        ul(["the syllabus objectives it covers, numbered as in the syllabus and marked Core or Extended",
            "the prior knowledge it builds on",
            "clear explanations with labelled figures",
            "worked examples with full solutions",
            "short videos to watch",
            "common misconceptions, where they help",
            "real-world applications of the mathematics",
            "a summary of the key points",
            "five examination-style practice questions, from easier to more challenging",
            "the matching textbook pages and exercises"]),
        p("Try each worked example yourself before reading the solution, and attempt every practice question. These are the best "
          "ways to check your understanding and to find the areas you need to revisit.", True)),
    section("Core and Extended",
        p("The syllabus is %s. Core content is for learners aiming at grades C to G. Extended content includes all of Core plus "
          "further topics, and is for learners aiming at grades A* to C. Objectives that are Extended only are marked in every lesson, "
          "so Core learners know which parts they can leave out." % b("tiered"), True)),
    section("By the End of the Course",
        p("You will have a secure command of the mathematics in the syllabus, stronger reasoning and problem-solving skills, and the "
          "confidence to tackle unfamiliar questions. These abilities are an excellent foundation for AS &amp; A Level Mathematics "
          "and for future study and careers in science, technology, business and related fields.", True)),
    after("Next", "Course Structure and Content Overview:", "the nine IGCSE Mathematics topics and how the course is organised."))

structure = page("Course Structure and Content Overview",
    lead("This page shows %s you will study in IGCSE Mathematics and %s the course is organised. Every lesson is built on the "
         "objectives of the Cambridge syllabus." % (b("what"), b("how"))),
    section("Our Learning Approach",
        p("The course aims to help you become:"),
        trait("Confident", "secure in your mathematical knowledge, able to use techniques accurately and willing to try different approaches to a problem."),
        trait("Responsible", "working carefully and systematically, checking your answers, and taking ownership of your own learning and progress."),
        trait("Reflective", "reviewing your methods, learning from mistakes, and judging whether an answer is sensible in its context."),
        trait("Innovative", "applying your knowledge to unfamiliar problems, spotting patterns and connections, and using calculators and graphs effectively."),
        trait("Engaged", "curious about mathematics and ready to see it at work in everyday life, money, data, design and technology.")),
    section("Content Overview",
        p("IGCSE Mathematics consists of nine topics, numbered as in the syllabus (Content overview, page 8; Core objectives on pages "
          "12&ndash;31, Extended objectives on pages 32&ndash;56). Each topic ends with a 15-question quiz."),
        table(["Topic", "Title", "Lessons"],
              [["<strong>%d</strong>" % t, nm, "%d&ndash;%d" % (a, z)] for t, nm, a, z in TOPICS]),
        '<p style="margin:14px 0 0 0;">Alongside the topics you will develop the %s that run through every paper: working without a '
        'calculator, using a calculator efficiently, giving answers to a sensible accuracy, and showing your working clearly. These are '
        'not a separate topic; they are built up through the course.</p>' % b("problem-solving skills")),
    section("How the Course Is Organised",
        ul(["The course works through the topics in syllabus order, starting with Topic 1: Number.",
            "Each lesson covers one sub-topic, or a few closely linked ones, such as C1.1 Types of number. The objectives box at the "
            "top of every lesson lists the syllabus objectives it covers, so every objective in the syllabus is taught.",
            "Each lesson builds on the ones before and ends by naming the next, so there are no gaps.",
            "Core and Extended learners follow the same lessons. Extended-only objectives, examples and questions are clearly marked."])),
    after("Next", "The Syllabus:", "the official document behind every lesson, and how to use it as your study guide."))

syllabus = page("The Cambridge Syllabus",
    lead("The %s sets out exactly what you are expected to know, understand and be able to do. It is the official document behind "
         "every lesson in this course, and it is your %s for the year."
         % (b("Cambridge IGCSE Mathematics (0580) syllabus for 2025, 2026 and 2027"), b("roadmap")),
         '<a href="%s" target="_blank" style="color:#1565C0;">Download the syllabus (PDF)</a>' % SYLLABUS_URL),
    section("What Is in the Syllabus",
        p("The syllabus is long, but you will use a few parts far more than the rest:"),
        table(["Section", "Pages"],
              [["Aims", "7"],
               ["Content overview (list of topics)", "8"],
               ["Assessment overview and assessment objectives", "9&ndash;11"],
               ["<strong>Core subject content</strong> (every Core objective)", "<strong>12&ndash;31</strong>"],
               ["<strong>Extended subject content</strong> (every Extended objective)", "<strong>32&ndash;56</strong>"],
               ["Details of the assessment", "57&ndash;59"],
               ["List of formulas: Core (Papers 1 and 3)", "60"],
               ["List of formulas: Extended (Papers 2 and 4)", "61"],
               ["Mathematical conventions", "62&ndash;63"],
               ["Command words", "64"]])),
    section("How to Use It",
        ul(["%s Each sub-topic, such as C2.5 or E2.5, lists numbered objectives with notes and examples. These are precisely what "
            "the examinations test." % "<strong>Read the subject content for your tier early</strong> (Core pages 12&ndash;31, Extended pages 32&ndash;56).",
            "<strong>Match lessons to objectives.</strong> Every lesson shows the syllabus codes and page it covers. After each lesson, "
            "find those objectives and tick them off.",
            "<strong>Know your formulas.</strong> The List of formulas (pages 60&ndash;61) is printed on page 2 of every paper. Any "
            "formula not on the list must be learnt.",
            "<strong>Learn the command words (page 64).</strong> Words such as <em>calculate</em>, <em>show (that)</em>, <em>describe</em> "
            "and <em>explain</em> tell you how much an examination answer needs.",
            "<strong>Track your progress.</strong> Return to the syllabus regularly to find objectives you are unsure of and revisit "
            "those lessons before the examinations."])),
    after("Next", "Assessment Overview:", "the papers you will sit and what each one tests."))

assessment = page("Assessment Overview",
    lead("The IGCSE Mathematics examinations test your knowledge of mathematical techniques and your ability to analyse, interpret "
         "and communicate mathematically. All papers are written examinations set and marked externally by Cambridge International."),
    section("Your Two Papers",
        p("All candidates take two papers, chosen by tier (syllabus pages 9 and 57&ndash;59):"),
        table(["Paper", "Tier", "Time", "Marks", "Share of IGCSE", "Calculator"],
              [["<strong>Paper 1</strong> Non-calculator", "Core", "1 h 30 min", "80", "50%", "Not allowed"],
               ["<strong>Paper 3</strong> Calculator", "Core", "1 h 30 min", "80", "50%", "Scientific calculator required"],
               ["<strong>Paper 2</strong> Non-calculator", "Extended", "2 h", "100", "50%", "Not allowed"],
               ["<strong>Paper 4</strong> Calculator", "Extended", "2 h", "100", "50%", "Scientific calculator required"]], 600),
        '<p style="margin:14px 0 0 0;"><strong>Core</strong> candidates take Papers 1 and 3 and are eligible for grades C to G. '
        '<strong>Extended</strong> candidates take Papers 2 and 4 and are eligible for grades A* to E. Every paper has structured and '
        'unstructured questions, and questions are based only on the content for that tier.</p>'),
    section("Assessment Objectives",
        p("Every question is written to test one or both of two assessment objectives (syllabus pages 10&ndash;11):"),
        table(["Assessment objective", "Core (Papers 1 and 3)", "Extended (Papers 2 and 4)"],
              [["<strong>AO1</strong> Knowledge and understanding of mathematical techniques", "60&ndash;70%", "40&ndash;50%"],
               ["<strong>AO2</strong> Analyse, interpret and communicate mathematically", "30&ndash;40%", "50&ndash;60%"]]),
        ul(["<strong>AO1</strong>: recalling and applying facts, notation and techniques, carrying out routine procedures, and "
            "calculating accurately with and without a calculator.",
            "<strong>AO2</strong>: choosing a strategy, connecting ideas, interpreting information in context, making deductions, "
            "and presenting your reasoning clearly."]),
        p("Extended papers place more weight on AO2, so practise multi-step and unfamiliar problems as well as routine ones.", True)),
    section("In the Examination Room",
        ul(["The List of formulas for your tier (syllabus pages 60&ndash;61) is printed on page 2 of each paper. Any formula not on the list must be learnt.",
            "Show your working: marks are given for correct method even when the final answer is wrong.",
            "Unless a question says otherwise, give non-exact answers to 3 significant figures and angles in degrees to 1 decimal place (syllabus pages 58, 59 and 63).",
            "Command words such as <em>calculate</em>, <em>show (that)</em> and <em>explain</em> are defined on syllabus page 64 and tell you what kind of answer is expected."])),
    section("Quizzes and Grading",
        p("After each of the nine topics there is a 15-question quiz in this course. Questions marked (Extended) are for Extended "
          "candidates. Use the quizzes to check your progress before moving on."),
        p("Cambridge IGCSE results are reported as grades %s, where A* is the highest (syllabus page 67)."
          % "<strong>A*, A, B, C, D, E, F or G</strong>", True)),
    after("Start Here", "Lesson 1: Types of Number", "(C1.1/E1.1). You will learn to recognise and use natural numbers, integers, "
          "primes, factors, multiples, rational and irrational numbers, and reciprocals."))

PAGES = [("intro-01-welcome.html", "Welcome!", welcome),
         ("intro-02-course-structure.html", "Course Structure and Content Overview", structure),
         ("intro-03-syllabus.html", "Syllabus", syllabus),
         ("intro-04-assessment-overview.html", "Assessment overview", assessment)]

if __name__ == "__main__":
    import glob
    for old in glob.glob(os.path.join(OUT, "intro-0*.html")):
        os.remove(old)
    for fn, title, html_ in PAGES:
        open(os.path.join(OUT, fn), "w").write(html_)
        bad = [t for t in ("<script", "<svg", "class=", "display:flex", "display:grid") if t in html_]
        print(fn, len(html_), bad or "OK")
