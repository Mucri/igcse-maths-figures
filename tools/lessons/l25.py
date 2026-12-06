import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 25
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 25.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.8", name="Proportion", page="40 (Extended)",
    core=[],
    ext=[("Express direct and inverse proportion in algebraic terms and use this form of expression to find unknown quantities.",
          "Includes linear, square, square root, cube and cube root proportion. Knowledge of the proportional symbol (∝) is required.")],
    extra_note="C2.8 is Extended content only. Proportion with numbers (the unitary method and ratio) is in Lesson 11.")],
    p("You need Lesson 3 (powers and roots), Lesson 11 (direct and inverse proportion with numbers) and Lesson 22 (solving equations). You should also know:") +
    ul(["how to substitute numbers into a formula such as y = kx² and solve for k",
        "how to undo a square or a cube with a square root or a cube root, e.g. x² = 9 gives x = 3 when x is positive"]))

intro = card(h2("Introduction") +
    p("In Lesson 11 you solved proportion problems with numbers: if 3 kg of fruit costs 7.50 dollars, then 5 kg costs 12.50 dollars. In this lesson you write proportion as an <strong>equation</strong> with a <strong>constant of proportionality</strong> k. Once you know k, you can find any unknown value in one step.") +
    p("Many laws of science and everyday life are proportion rules. The distance an object falls from rest is proportional to the <strong>square</strong> of the time; the time for a job is <strong>inversely</strong> proportional to the number of workers; the brightness of a light falls with the square of the distance from it.") +
    p("In this lesson you will use the symbol ∝, write direct and inverse proportion as equations, and use them for linear, square, square root, cube and cube root proportion."))

s1 = card(h2("1. Direct Proportion") +
    p("Two quantities are <strong>directly proportional</strong> when multiplying one by any number multiplies the other by the same number: double one and the other doubles. Written with algebra this is sometimes called <strong>direct variation</strong>.") +
    formula("y ∝ x &nbsp;&nbsp;⇔&nbsp;&nbsp; y = kx", "∝ means &ldquo;is proportional to&rdquo;; k is a constant that you find from one pair of values.") +
    p("The cost of fruit is directly proportional to its weight, and the distance travelled at a constant speed is directly proportional to the time taken. The graph of y = kx is a straight line through the origin (Figure 25.1, left).") +
    p("<strong>Method</strong> for every proportion question:") +
    ul(["Write the general formula, e.g. y = kx.",
        "Substitute the given pair of values (with the correct power or root of x).",
        "Solve to find k, and write the formula with that value of k.",
        "Answer the question by substituting into the formula."]) +
    worked(1, p("y is directly proportional to x. When x = 4, y = 12.") +
              p("(a) Find y in terms of x. &nbsp;&nbsp; (b) Find y when x = 7."),
           p("(a) y = kx. Substitute: 12 = k × 4, so k = 3. <strong>y = 3x</strong>.") +
           p("(b) y = 3 × 7 = <strong>21</strong>.") +
           p("Check: 7 is 7/4 of 4, and 7/4 of 12 is 21 ✓.", "color:#4A5568;")) +
    worked(2, p("The cost, C dollars, of hiring a bike is directly proportional to the number of hours, h, for which it is hired. It costs 15 dollars to hire a bike for 3 hours.") +
              p("(a) Find a formula for C in terms of h. &nbsp;&nbsp; (b) Find the cost of hiring a bike for 5 hours. &nbsp;&nbsp; (c) Ana pays 42 dollars. For how many hours did she hire the bike?"),
           p("(a) C = kh, so 15 = 3k and k = 5. <strong>C = 5h</strong>.") +
           p("(b) C = 5 × 5 = <strong>25 dollars</strong>.") +
           p("(c) 42 = 5h, so h = <strong>8.4 hours</strong> (8 hours 24 minutes).")) +
    note("Take care", "&ldquo;Proportional&rdquo; means the formula has <strong>no added number</strong>. A taxi fare of 3 dollars plus 2 dollars per km (F = 2d + 3) is linear, but F is not proportional to d, because doubling d does not double F."))

s2 = card(h2("2. Inverse Proportion") +
    p("Two quantities are <strong>inversely proportional</strong> when multiplying one by any number <strong>divides</strong> the other by the same number: double one and the other halves. Their product stays the same.") +
    formula("y ∝ 1/x &nbsp;&nbsp;⇔&nbsp;&nbsp; y = k/x &nbsp;&nbsp;(so xy = k)", "Use the same four-step method as for direct proportion.") +
    p("The time to travel a fixed distance is inversely proportional to the speed, and the time to finish a job is inversely proportional to the number of workers (if they all work at the same rate). The graph of y = k/x is a curve that gets closer and closer to both axes (Figure 25.1, right).") +
    fig("fig25-1-direct-inverse.png", 1, "Left: direct proportion y = 3x is a straight line through the origin. Right: inverse proportion y = 12/x is a curve; xy = 12 at every point.",
        "Two graphs. Left: the straight line y = 3x through the origin, passing through (2, 6), (4, 12) and (6, 18). Right: the curve y = 12/x through (1, 12), (2, 6), (3, 4), (4, 3), (6, 2) and (12, 1), getting closer to both axes.", 760) +
    worked(3, p("y is inversely proportional to x. When x = 2, y = 6.") +
              p("(a) Find y in terms of x. &nbsp;&nbsp; (b) Find y when x = 3."),
           p("(a) y = k/x. Substitute: 6 = k/2, so k = 12. <strong>y = 12/x</strong>.") +
           p("(b) y = 12/3 = <strong>4</strong>.") +
           p("Check: x × y = 2 × 6 = 12 and 3 × 4 = 12 ✓.", "color:#4A5568;")) +
    worked(4, p("The time, t hours, taken to complete a task is inversely proportional to the number of people, n, working on it. 4 people take 6 hours.") +
              p("How long would 3 people take to complete the same task?"),
           p("t = k/n, so 6 = k/4 and k = 24. t = 24/n.") +
           p("For n = 3: t = 24/3 = <strong>8 hours</strong>.") +
           p("Check: fewer people take <strong>longer</strong>, as expected for inverse proportion ✓.", "color:#4A5568;")) +
    note("Take care", "Read each question carefully to see whether it says <strong>directly</strong> or <strong>inversely</strong> proportional; it makes a big difference to the answer. With 4 people taking 6 hours, direct proportion would wrongly give 3 people taking 4.5 hours."))

s3 = card(h2("3. Other Types of Proportion") +
    p("y can be proportional (or inversely proportional) to a power or root of x. The method is exactly the same: only the general formula changes.") +
    table(["In words", "With ∝", "Formula"], [
        ["y is directly proportional to the square of x", "y ∝ x²", "y = kx²"],
        ["y is directly proportional to the square root of x", "y ∝ √x", "y = k√x"],
        ["y is directly proportional to the cube of x", "y ∝ x³", "y = kx³"],
        ["y is directly proportional to the cube root of x", "y ∝ ∛x", "y = k∛x"],
        ["y is inversely proportional to the square of x", "y ∝ 1/x²", "y = k/x²"],
        ["y is inversely proportional to the cube root of x", "y ∝ 1/∛x", "y = k/∛x"]]) +
    fig("fig25-2-other-proportion.png", 2, "Graphs of y = x², y = x³, y = √x, y = 1/x and y = 1/x² (each with k = 1) for positive x. They all pass through (1, 1).",
        "Five curves for x from 0 to 4. y = x squared and y = x cubed rise more and more steeply from the origin; y = root x rises from the origin but flattens out; y = 1 over x (dashed) and y = 1 over x squared fall towards the x-axis, the second more quickly. All five pass through the point (1, 1).", 680) +
    worked(5, p("(a) y is directly proportional to the square of x, and y = 16 when x = 2. Find y when x = 5, and find the positive value of x when y = 36.") +
              p("(b) y is directly proportional to the cube of x, and y = 54 when x = 3. Find y when x = 5."),
           p("(a) y = kx², so 16 = k × 2² = 4k and k = 4. y = 4x². When x = 5: y = 4 × 25 = <strong>100</strong>. When y = 36: 4x² = 36, x² = 9, <strong>x = 3</strong>.") +
           p("(b) y = kx³, so 54 = k × 27 and k = 2. y = 2x³. When x = 5: y = 2 × 125 = <strong>250</strong>.") +
           p("Check (a): x increases from 2 to 5, multiplied by 2.5, so y is multiplied by 2.5² = 6.25, and 16 × 6.25 = 100 ✓.", "color:#4A5568;")) +
    worked(6, p("y is inversely proportional to the cube root of x. When x = 8, y = 3. Find y when x = 27."),
           p("y = k/∛x. ∛8 = 2, so 3 = k/2 and k = 6. y = 6/∛x.") +
           p("When x = 27: ∛27 = 3, so y = 6/3 = <strong>2</strong>.")) +
    worked(7, p("(a) The distance, d metres, that a stone falls from rest is proportional to the square of the time, t seconds. It falls 20 m in 2 seconds. Find how far it falls in 3 seconds, and how long it takes to fall 80 m.") +
              p("(b) The time, T seconds, for one swing of a pendulum is proportional to the square root of its length, L metres. T = 2.4 when L = 1.44. Find T when L = 2.25.") +
              p("(c) y is inversely proportional to x². Find the percentage change in y when x is increased by 50%."),
           p("(a) d = kt², so 20 = 4k and k = 5: d = 5t². When t = 3: d = 5 × 9 = <strong>45 m</strong>. When d = 80: t² = 16, so t = <strong>4 seconds</strong>.") +
           p("(b) T = k√L, so 2.4 = k × 1.2 and k = 2: T = 2√L. When L = 2.25: T = 2 × 1.5 = <strong>3 seconds</strong>.") +
           p("(c) y = k/x². x is multiplied by 1.5, so x² is multiplied by 1.5² = 2.25 and y is divided by 2.25: y is multiplied by 1/2.25 = 0.444&hellip;. That is a <strong>decrease of 55.6%</strong> (to 3 s.f.).") +
           p("Check (a): the stone falls 5 m in the first second, 20 m in 2 seconds and 45 m in 3 seconds, so it speeds up as it falls ✓.", "color:#4A5568;")) +
    note("Take care", "Put the power or root into the formula <strong>before</strong> you substitute: for y ∝ x² with x = 2, write 16 = k × 2², not 16 = k × 2. Find k, write out the formula with k, then answer the question."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Inversely proportional means that when x goes up by 1, y goes down by 1.&rdquo;",
     "Inverse proportion means y = k/x: the <strong>product</strong> xy stays the same. When x is doubled, y is <strong>halved</strong>."),
    ("&ldquo;y is proportional to x², so when x is doubled, y is doubled.&rdquo;",
     "y = kx², so doubling x multiplies x² by 2² = 4: y is multiplied by <strong>4</strong>. With y ∝ x³, doubling x multiplies y by 8.")])

apps = applications([
    ("Physics", "Hooke&rsquo;s law: the extension of a spring is directly proportional to the load, so a spring balance has an evenly spaced scale."),
    ("Road safety", "A car&rsquo;s braking distance is roughly proportional to the square of its speed: at double the speed it needs about four times the distance to stop."),
    ("Light and sound", "Brightness and loudness are inversely proportional to the square of the distance from the source: twice as far away gives a quarter of the intensity."),
    ("Planning work", "A builder uses inverse proportion to decide how many workers are needed to finish a job by a deadline.")])

summ = summary([
    "y ∝ x means y = kx (direct proportion); the graph is a straight line through the origin.",
    "y ∝ 1/x means y = k/x (inverse proportion); xy = k is constant.",
    "Other types: y = kx², y = k√x, y = kx³, y = k∛x, y = k/x², y = k/∛x.",
    "Method: write the general formula, substitute the given values, find k, write the formula with k, then substitute to answer.",
    "If y ∝ xⁿ and x is multiplied by m, y is multiplied by mⁿ; for inverse proportion y is divided by mⁿ.",
    "Check whether the question says directly or inversely, and which power or root."])

prac = practice([
    (p("y is directly proportional to x. When x = 3, y = 18.") +
     p("(a) Find y in terms of x. &nbsp;&nbsp; (b) Find y when x = 11. &nbsp;&nbsp; (c) Find x when y = 45."),
     "(a) 18 = 3k, k = 6: <strong>y = 6x</strong> &nbsp;(b) <strong>66</strong> &nbsp;(c) 45 = 6x, <strong>x = 7.5</strong>"),
    (p("y is inversely proportional to x. When x = 8, y = 5.") +
     p("(a) Find y when x = 10. &nbsp;&nbsp; (b) Find x when y = 0.5."),
     "k = 8 × 5 = 40, so y = 40/x. &nbsp;(a) <strong>y = 4</strong> &nbsp;(b) 0.5 = 40/x, <strong>x = 80</strong>"),
    (p("p is directly proportional to the square of q. When q = 5, p = 75.") +
     p("(a) Find p when q = 8. &nbsp;&nbsp; (b) Find the positive value of q when p = 27."),
     "75 = k × 25, k = 3, so p = 3q². &nbsp;(a) 3 × 64 = <strong>192</strong> &nbsp;(b) 3q² = 27, q² = 9, <strong>q = 3</strong>"),
    (p("The time, t hours, to build a wall is inversely proportional to the number of workers, n. 6 workers take 10 hours.") +
     p("(a) Find a formula for t in terms of n.") +
     p("(b) How long do 8 workers take? Give your answer in hours and minutes.") +
     p("(c) How many workers are needed to build the wall in 4 hours?"),
     "(a) k = 6 × 10 = 60: <strong>t = 60/n</strong> &nbsp;(b) 60/8 = 7.5 hours = <strong>7 hours 30 minutes</strong> &nbsp;(c) 4 = 60/n, <strong>n = 15</strong>"),
    (p("y is inversely proportional to the square root of x. When x = 4, y = 6.") +
     p("(a) Find y in terms of x.") +
     p("(b) Find y when x = 10. Give your answer correct to 3 significant figures.") +
     p("(c) Find x when y = 1.5.") +
     p("(d) Describe what happens to y when x is multiplied by 16."),
     "(a) 6 = k/√4 = k/2, k = 12: <strong>y = 12/√x</strong> &nbsp;(b) 12/√10 = 3.794&hellip; = <strong>3.79</strong> &nbsp;(c) √x = 12 ÷ 1.5 = 8, <strong>x = 64</strong> &nbsp;(d) √x is multiplied by √16 = 4, so <strong>y is divided by 4</strong>")])

book = bookrefs([{'section': 'Section 5.3 <em>Variation</em>: direct and inverse variation, including squares, cubes and roots', 'pages': '183&ndash;188', 'examples': 'Examples on pages 184 and 187', 'exercise': 'Chapter 5 Exercise 10 (page 185) and Exercise 11 (page 187)'}])
res = resources(book, "E2.8", "40 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 26: Graphs in Practical Situations",
                     "You will draw and interpret travel graphs and conversion graphs, and use gradients and areas under speed&ndash;time graphs to find rates, acceleration and distance.")]
HTML = lesson(N, "Proportion", "Topic 2: Algebra and Graphs &middot; Lesson 25", parts)
