"""Introduction pages (Welcome, Course Overview, Assessment Overview, Syllabus) for the 0580 cartridge.
Run: python3 intro.py  -> out/intro-0N-*.html. Placed before Topic 1 by build_cartridge.py.
Draft in the lesson house style (6 Dec 2026), to be restyled to match the AS Physics intro pages."""
import os
from builder import *
from builder import asc, wrapper, footer
from plan import TOPICS, SYLLABUS_URL
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out")
PAGES = [("intro-01-welcome.html", "Welcome"), ("intro-02-course-overview.html", "Course Overview"),
         ("intro-03-assessment-overview.html", "Assessment Overview"), ("intro-04-syllabus.html", "Syllabus")]

def head(title, sub):
    return ('<div style="background:%s;border-radius:8px;padding:32px 24px;text-align:center;">'
            '<h1 style="font-family:Georgia,\'Times New Roman\',serif;color:#FFFFFF;font-size:30px;line-height:1.3;margin:0;">%s</h1>'
            '<p style="color:#E2E8F0;font-size:17px;margin:10px 0 0 0;">%s</p></div>' % (NAVY, title, sub))
def nxt(title, sentence): return coming_next(title, sentence)
def page(title, parts): return asc(wrapper(head(title, "Cambridge IGCSE Mathematics (0580) &middot; Introduction") + "\n" + "\n".join(parts) + "\n" + footer()))
SYL = '<a href="%s" style="color:#3182CE;font-weight:600;" target="_blank" rel="noopener">Cambridge IGCSE Mathematics 0580 syllabus for 2025, 2026 and 2027</a>' % SYLLABUS_URL

welcome = page("Welcome", [
    card(h2("Welcome to IGCSE Mathematics") +
         p("Welcome to the Cambridge IGCSE Mathematics (0580) course at Empiras Global Academy. Over 70 lessons you will build a strong foundation in number, algebra, geometry, trigonometry, probability and statistics, and learn to use it to solve problems in real situations.") +
         p("The course focuses on understanding, not memorising. Each lesson explains the ideas, works through examples step by step, and gives you questions to check your progress.")),
    card(h2("How Each Lesson Works") +
         table(["Part", "What it does"],
               [["Learning objectives", "The syllabus statements the lesson covers, marked C (Core) or E (Extended only)"],
                ["Worked examples", "Full solutions, each with a check at the end"],
                ["Watch and Learn", "Two or three short videos (10 minutes or less)"],
                ["Common misconceptions", "Two typical mistakes and how to avoid them"],
                ["Practice questions", "Five questions with answers to reveal"],
                ["Additional resources", "Textbook pages and the syllabus reference"]])),
    card(h2("Core and Extended") +
         p("Syllabus topics are labelled C for Core and E for Extended. For example, C1.1 is a Core topic in Number and E1.18 is an Extended topic in Number. Extended candidates study everything; Core candidates can skip the parts marked Extended.") +
         note("Tip", "Read the Course Overview, Assessment Overview and Syllabus pages next, then start Lesson 1.")),
    nxt("Course Overview", "The aims of the course and the nine topics you will study.")])

overview = page("Course Overview", [
    card(h2("About the Course") +
         p("Cambridge IGCSE Mathematics helps you build competence, confidence and fluency with mathematical techniques. You will develop a feel for quantity, patterns and relationships, and the reasoning, problem-solving and analytical skills to use them in abstract and real-life contexts.") +
         p("It is a strong foundation both for studying mathematics at a higher level and for using mathematics in other subjects.")),
    card(h2("Aims") +
         ul(["develop a positive attitude towards mathematics, with enjoyment, confidence and curiosity",
             "develop a feel for number and understand the significance of results",
             "apply mathematics to your own life and the world around you",
             "use creativity and resilience to analyse and solve problems",
             "communicate mathematics clearly",
             "reason logically, make inferences and draw conclusions",
             "see the connections between different areas of mathematics",
             "build a foundation for further study"])),
    card(h2("Course Structure") +
         table(["Topic", "Lessons", "Quiz"],
               [["%d. %s" % (t, nm), "Lessons %d to %d (%d lessons)" % (a, b, b - a + 1), "Topic %d Quiz (15 questions)" % t] for t, nm, a, b in TOPICS]) +
         p("The subject content is tiered. Core content is for learners aiming at grades C to G; Extended content, which includes all of Core, is for learners aiming at grades A* to C.")),
    nxt("Assessment Overview", "The four exam papers, and which two you will sit.")])

assess = page("Assessment Overview", [
    card(h2("Your Exams") +
         p("All candidates take two papers. Core candidates take Papers 1 and 3 and are eligible for grades C to G. Extended candidates take Papers 2 and 4 and are eligible for grades A* to E.") +
         table(["Paper", "Tier", "Time", "Marks", "Weighting", "Calculator"],
               [["Paper 1", "Core", "1 hour 30 minutes", "80", "50%", "Not allowed"],
                ["Paper 3", "Core", "1 hour 30 minutes", "80", "50%", "Scientific calculator required"],
                ["Paper 2", "Extended", "2 hours", "100", "50%", "Not allowed"],
                ["Paper 4", "Extended", "2 hours", "100", "50%", "Scientific calculator required"]]) +
         p("All papers have structured and unstructured questions and are externally assessed.")),
    card(h2("Assessment Objectives") +
         table(["Objective", "What it tests", "Core", "Extended"],
               [["AO1 Knowledge and understanding of mathematical techniques", "Recall and apply techniques, carry out routine procedures, use notation, calculate with and without a calculator", "60–70%", "40–50%"],
                ["AO2 Analyse, interpret and communicate mathematically", "Choose strategies, connect ideas, recognise patterns, draw conclusions, communicate methods clearly", "30–40%", "50–60%"]])),
    card(h2("Quizzes in This Course") +
         p("After each of the nine topics there is a 15-question quiz. Questions marked (Extended) are for Extended candidates. A calculator is allowed in the quizzes.") +
         note("Tip", "Practise without a calculator too: half of your exam marks come from a non-calculator paper.")),
    nxt("Syllabus", "The official syllabus document and how to use it.")])

syllabus = page("Syllabus", [
    card(h2("The Syllabus") +
         p("The syllabus is the official description of what you need to know for the exam. Every lesson in this course lists the syllabus statements it covers and the page where you can find them.") +
         formula(SYL, "Version 3, published May 2024")),
    card(h2("How to Use It") +
         ul(["Use the subject content (Core from page 12, Extended from page 32) as a checklist as you finish each lesson.",
             "Learn the List of formulas: Core on page 60, Extended on page 61. Formulas not on the list must be learnt.",
             "Read the command words (page 64), such as calculate, show that and describe, so you know what each question asks for."]) +
         p("The course textbook is <em>Complete Mathematics for Cambridge IGCSE (Extended)</em>, 5th edition, by D. Rayner, I. Bettison and M. Taylor (Oxford University Press, 2018). Each lesson gives the matching sections and exercises.")),
    nxt("Lesson 1: Types of Number", "Topic 1: Number begins.")])

if __name__ == "__main__":
    for (fn, _), html_ in zip(PAGES, [welcome, overview, assess, syllabus]):
        open(os.path.join(OUT, fn), "w").write(html_)
        errs = [e for e in check(html_) if not e.startswith(("questions", "misconception"))]
        print(fn, len(html_), errs or "OK")
