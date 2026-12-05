import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 14
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 14.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.14", name="Using a calculator", page="16 (Core) and 35 (Extended)",
    core=[("Use a calculator efficiently.",
           "e.g. know not to round values within a calculation and to only round the final answer."),
          ("Enter values appropriately on a calculator.",
           "e.g. enter 2 hours 30 minutes as 2.5 hours or 2° 30′ 0″."),
          ("Interpret the calculator display appropriately.",
           "e.g. in money 4.8 means $4.80; in time 3.25 means 3 hours 15 minutes.")],
    ext=[],
    extra_note="E1.14 has exactly the same wording as C1.14.")],
    p("You need Lesson 6 (the order of operations), Lesson 8 (standard form) and Lesson 9 (rounding to decimal places and significant figures). You should also have a scientific calculator of the kind allowed in Paper 2 and Paper 4.") +
    ul(["the order of operations: brackets, indices, division and multiplication, addition and subtraction",
        "1 hour = 60 minutes"]))

intro = card(h2("Introduction") +
    p("A calculator does exactly what you type, in the order its rules say, and nothing more. Most calculator mistakes in exams are not arithmetic errors but <strong>input</strong> errors (a missing bracket, a minus sign in the wrong place) and <strong>interpretation</strong> errors (reading 3.25 hours as 3 hours 25 minutes).") +
    p("Good calculator technique has three parts: plan the keystrokes so the calculator does the whole calculation at once, enter each value in a form the calculator understands, and read the display in the context of the question before rounding.") +
    p("In this lesson you will use brackets, fractions, powers, roots, negative numbers and standard form on a calculator, enter times correctly, and interpret displays for money, time, standard form, rounding in context and error messages."))

s1 = card(h2("1. Using a Calculator Efficiently") +
    p("A scientific calculator follows the order of operations. When a fraction has a sum or difference on the top or bottom, put <strong>brackets</strong> round the whole numerator and the whole denominator, or use the fraction key, which brackets them for you.") +
    p("Do the calculation in one go if you can. If you must stop part-way, keep the full value (use the answer key <strong>Ans</strong> or the memory) and round only the final answer. Before rounding, write down the full display in your working; examiners give credit for it.") +
    worked(1, p("Use your calculator to work out each of these. Write down all the figures on your calculator display, then give the answer as asked.") +
              p("(a) (23.45 + 16.78) ÷ (5.67 − 2.34), correct to 2 decimal places.") +
              p("(b) √(5.6² + 3.2²) ÷ (1.8 × 0.75), correct to 3 significant figures."),
           p("(a) Key in ( 23.45 + 16.78 ) ÷ ( 5.67 − 2.34 ) =. Display: 12.08108108&hellip; = <strong>12.08</strong>.") +
           p("Without the first pair of brackets, the calculator divides 16.78 by 3.33 first and gives 28.489&hellip;, which is wrong.") +
           p("(b) Key in √( 5.6 x² + 3.2 x² ) ÷ ( 1.8 × 0.75 ) =. Display: 4.777634221 = <strong>4.78</strong>.") +
           p("Check (a): estimate 40 ÷ 3.3 ≈ 12 ✓.", "color:#4A5568;")) +
    worked(2, p("Work out √17.3 × 2.4 correct to 3 significant figures. Show that rounding √17.3 first gives a different answer."),
           p("In one go: √17.3 × 2.4 = 9.98238&hellip; = <strong>9.98</strong>.") +
           p("If √17.3 = 4.159&hellip; is first rounded to 4.2: 4.2 × 2.4 = 10.08 = 10.1, which is <strong>wrong</strong> to 3 significant figures.") +
           p("Check: 4.159&hellip; is about 4.16, and 4.16 × 2.4 = 9.984 ✓.", "color:#4A5568;")) +
    note("Take care", "Round only the <strong>final</strong> answer. Rounding in the middle of a calculation (premature approximation) is one of the most common ways to lose accuracy marks."))

s2 = card(h2("2. Entering Values Appropriately") +
    table(["To enter", "Use", "Example"], [
        ["A negative number", "the (−) key, not the subtraction key", "−2.5 + 3/4 = −1.75"],
        ["A negative number squared", "brackets round the number", "(−3)² = 9, but −3² = −9"],
        ["A fraction", "the fraction key, or ÷ inside brackets", "1/3 + 2/7 = 13/21"],
        ["Standard form", "the ×10ˣ (or EXP) key", "3.8 × 10⁸ is 3.8 ×10ˣ 8"],
        ["A time in hours and minutes", "decimal hours, or the degrees-minutes-seconds key ° ′ ″", "2 h 30 min = 2.5 h or 2° 30′ 0″"]]) +
    p("To change minutes into a decimal of an hour, divide by 60: 45 minutes = 45 ÷ 60 = 0.75 hours, so 3 hours 45 minutes = 3.75 hours. Never type 3 h 45 min as 3.45.") +
    worked(3, p("(a) Work out (3.8 × 10⁸) ÷ (2.5 × 10⁻³), giving your answer in standard form.") +
              p("(b) A car travels 210 km in 2 hours 30 minutes. Work out its average speed.") +
              p("(c) Work out 1/3 + 2/7, giving your answer as a fraction."),
           p("(a) Key in 3.8 ×10ˣ 8 ÷ 2.5 ×10ˣ (−) 3 =. Display 1.52 × 10¹¹, so the answer is <strong>1.52 × 10¹¹</strong>.") +
           p("(b) 2 hours 30 minutes = 2.5 hours, so speed = 210 ÷ 2.5 = <strong>84 km/h</strong>. (Typing 210 ÷ 2.30 gives 91.3, which is wrong.)") +
           p("(c) With the fraction key: <strong>13/21</strong>. (By hand: 7/21 + 6/21 = 13/21.)") +
           p("Check (a): 3.8 ÷ 2.5 = 1.52 and 10⁸ ÷ 10⁻³ = 10¹¹ ✓.", "color:#4A5568;")) +
    note("Take care", "The subtraction key and the negative key are different. Typing 5 × − 2 with the subtraction key gives a syntax error on many calculators."))

s3 = card(h2("3. Interpreting the Display") +
    p("The display is just a number: you must decide what it means in the context of the question (Figure 14.1).") +
    fig("fig14-1-displays.png", 1, "Four calculator displays and what they mean.",
        "Four calculator displays. Money: 4.8 means 4.80 dollars. Time in hours: 3.25 means 3 hours 15 minutes, not 3 hours 25 minutes. Standard form: 1.52E11 means 1.52 times 10 to the power 11. Square root of minus 4: Math ERROR, check the input.", 720) +
    p("When the answer is a time in hours, the digits after the decimal point are a <strong>fraction of an hour</strong>, not minutes. Multiply the decimal part by 60 to get minutes (Figure 14.2).") +
    fig("fig14-2-decimal-hours.png", 2, "Decimal parts of an hour: 0.1 h = 6 min, 0.25 h = 15 min, 0.5 h = 30 min, 0.75 h = 45 min.",
        "A bar representing one hour divided into ten parts of 6 minutes. Labels above: 0 h, 0.1 h, 0.25 h, 0.5 h, 0.75 h, 1 h. Labels below: 0, 6, 15, 30, 45, 60 minutes. Note: 3.25 h = 3 h 15 min; 2.7 h = 2 h + 0.7 x 60 min = 2 h 42 min.", 720) +
    p("Context also decides how to round. Money is given to 2 decimal places (the nearest cent). If you need enough buses, round <strong>up</strong>; if you count complete items that can be made, round <strong>down</strong>. An error message such as <strong>Math ERROR</strong> (for example √(−4) or division by zero) or <strong>Syntax ERROR</strong> means the input must be checked.") +
    worked(4, p("(a) 230 students go on a trip. A coach holds 52 students. How many coaches are needed?") +
              p("(b) A journey takes 2.7 hours. Write this time in hours and minutes.") +
              p("(c) A calculator shows 4.8 as the answer to a money calculation in dollars. Write down the amount of money."),
           p("(a) 230 ÷ 52 = 4.42&hellip;. Four coaches are not enough, so <strong>5 coaches</strong> are needed.") +
           p("(b) 0.7 × 60 = 42 minutes, so 2.7 hours = <strong>2 hours 42 minutes</strong>.") +
           p("(c) <strong>4.80 dollars</strong> (money is written with 2 decimal places).") +
           p("Check (b): 2 hours 42 minutes = 2 + 42/60 = 2.7 hours ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;(23.45 + 16.78) ÷ (5.67 − 2.34) can be keyed in as 23.45 + 16.78 ÷ 5.67 − 2.34.&rdquo;",
     "The calculator then does the division first. Put brackets round the <strong>whole</strong> numerator and the <strong>whole</strong> denominator, or use the fraction key."),
    ("&ldquo;The calculator shows 1.35 hours, so the time is 1 hour 35 minutes.&rdquo;",
     "0.35 of an hour is 0.35 × 60 = 21 minutes, so the time is <strong>1 hour 21 minutes</strong>.")])

apps = applications([
    ("Finance", "Banks and shops calculate interest and prices with full accuracy and round only the final amount to the nearest cent."),
    ("Science", "Scientists enter very large and very small measurements in standard form and must read displays such as 6.02E23 correctly."),
    ("Planning and logistics", "Event planners round up when ordering buses, tables or tickets, because a fraction of a bus is still a whole bus."),
    ("Engineering and construction", "Rounding too early in a long calculation can make a beam or a pipe the wrong length; engineers keep full accuracy until the end.")])

summ = summary([
    "Plan the keystrokes: use brackets round whole numerators and denominators, or the fraction key.",
    "Do not round within a calculation; write down the full display, then round the final answer.",
    "Use the (−) key for negative numbers and brackets when squaring a negative number.",
    "Enter standard form with the ×10ˣ (EXP) key and times as decimal hours or with the ° ′ ″ key.",
    "In time answers, multiply the decimal part of an hour by 60 to get minutes: 3.25 h = 3 h 15 min.",
    "Interpret the display in context: 4.8 dollars is 4.80 dollars; round up or down to suit the situation.",
    "An error message means the input needs checking."])

prac = practice([
    (p("Use your calculator to work out each of these. Write down all the figures on your calculator display.") +
     p("(a) (7.2 − 1.95) ÷ 0.15² &nbsp;&nbsp;(b) √(2.5² + 6²)") +
     p("(c) Give your answer to part (a) correct to 4 significant figures."),
     "(a) 233.3333333&hellip; &nbsp;(b) 6.5 &nbsp;(c) <strong>233.3</strong>"),
    (p("Work out") +
     p("(a) −2.5 + 3/4 &nbsp;&nbsp;(b) 2.5³ − 4.1 ÷ 0.8 &nbsp;&nbsp;(c) 1/3 + 2/7, giving your answer as a fraction."),
     "(a) <strong>−1.75</strong> &nbsp;(b) 15.625 − 5.125 = <strong>10.5</strong> &nbsp;(c) <strong>13/21</strong>"),
    (p("(a) A calculator shows 3.25 as the answer to a time calculation in hours. Write this time in hours and minutes.") +
     p("(b) Write 1.35 hours in hours and minutes.") +
     p("(c) Write 2 hours 45 minutes in hours, as a decimal."),
     "(a) 3 hours 15 minutes &nbsp;(b) 0.35 × 60 = 21, so 1 hour 21 minutes &nbsp;(c) 2.75 hours"),
    (p("(a) A coach holds 52 passengers. How many coaches are needed to carry 230 students?") +
     p("(b) A ribbon is 10 m long. How many complete pieces of length 7 cm can be cut from it?") +
     p("(c) A calculator gives the answer 8.2 for a cost in dollars. Write down the cost as it should appear in your answer."),
     "(a) 230 ÷ 52 = 4.42&hellip;, so <strong>5 coaches</strong> &nbsp;(b) 1000 ÷ 7 = 142.857&hellip;, so <strong>142 pieces</strong> &nbsp;(c) <strong>8.20 dollars</strong>"),
    (p("A runner covers 5.4 km in 45 minutes.") +
     p("(a) Calculate the runner&rsquo;s average speed in km/h.") +
     p("(b) Change your answer to part (a) into metres per second.") +
     p("(c) Mia works out √17.3 × 2.4 by first rounding √17.3 to 4.2. Calculate √17.3 × 2.4 correct to 3 significant figures and explain why Mia&rsquo;s answer is not accurate."),
     "(a) 45 min = 0.75 h, so 5.4 ÷ 0.75 = <strong>7.2 km/h</strong> &nbsp;(b) 7.2 ÷ 3.6 = <strong>2 m/s</strong> &nbsp;(c) <strong>9.98</strong>; Mia gets 4.2 × 2.4 = 10.08, because she rounded in the middle of the calculation (√17.3 = 4.159&hellip;)")])

book = bookrefs([{'section': 'Section 1.9 <em>Calculator</em>, including checking answers', 'pages': '42&ndash;46', 'examples': 'Examples on pages 43 and 44', 'exercise': 'Exercise 33 (page 43), Exercise 34 (page 44) and Exercise 35 (page 46)'}])
res = resources(book, "C1.14 / E1.14", "16 (Core) and 35 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 15: Time and Money",
                     "You will calculate with units of time, the 24-hour and 12-hour clocks, timetables and time zones, and with money and currency conversion.")]
HTML = lesson(N, "Using a Calculator", "Topic 1: Number &middot; Lesson 14", parts)
