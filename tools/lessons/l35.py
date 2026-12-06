import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 35
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 35.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="3.5", name="Equations of linear graphs", page="20 (Core) and 43 (Extended)",
    core=[("Interpret and obtain the equation of a straight-line graph in the form y = mx + c.",
           "Questions may: use and request lines in the forms y = mx + c and x = k; involve finding the equation when the graph is given; ask for the gradient or y-intercept of a graph from an equation, e.g. find the gradient and y-intercept of the graph with the equation y = 6x + 3. Candidates are expected to give equations of a line in a fully simplified form.")],
    ext=[("Interpret and obtain the equation of a straight-line graph.",
          "Questions may: use and request lines in different forms, e.g. ax + by = c, y = mx + c, x = k; involve finding the equation when the graph is given; ask for the gradient or y-intercept of a graph from an equation, e.g. find the gradient and y-intercept of the graph with equation 5x + 4y = 8. Candidates are expected to give equations of a line in a fully simplified form.")],
    extra_note="Core uses y = mx + c and x = k; Extended also uses ax + by = c (Sections 1 and 4).")],
    p("You need Lesson 32 (drawing lines and y = mx + c), Lesson 33 (gradient) and Lesson 22 (rearranging equations). You should be able to:") +
    ul(["make y the subject of 5x + 4y = 8",
        "work with fractions such as −2/3 and 5/3, and clear them by multiplying through"]))

intro = card(h2("Introduction") +
    p("A mobile phone plan costs $12 a month plus $0.05 per minute. If the cost is y dollars for x minutes, then y = 0.05x + 12. From the equation you can read off the fixed charge (the y-intercept, 12) and the rate (the gradient, 0.05) at once. Going the other way, if you know two points on a straight-line graph you can find its equation and predict any other value.") +
    p("In this lesson you will read the gradient and y-intercept from an equation, find the equation of a line from its graph, from its gradient and one point, and from two points, and write equations in the forms y = mx + c, ax + by = c and x = k."))

s1 = card(h2("1. Gradient and y-intercept from an Equation") +
    formula("y = mx + c", "m = gradient &nbsp;&middot;&nbsp; c = y-intercept, the line crosses the y-axis at (0, c)") +
    p("Make sure the equation is in the form <strong>y = &hellip;</strong> first. If it is not, rearrange it to make y the subject.") +
    worked(1, p("Find the gradient and y-intercept of the graph with equation (a) y = 6x + 3 &nbsp;(b) y = 4 − x &nbsp;(c) 5x + 4y = 8 (Extended)."),
           p("(a) Gradient <strong>6</strong>, y-intercept <strong>3</strong>.") +
           p("(b) y = −1x + 4: gradient <strong>−1</strong>, y-intercept <strong>4</strong>.") +
           p("(c) 4y = −5x + 8, so y = −5/4 x + 2. Gradient <strong>−5/4</strong> (−1.25), y-intercept <strong>2</strong>.") +
           p("Check (c): when x = 0, 4y = 8 so y = 2 ✓.", "color:#4A5568;")) +
    note("Take care", "In 5x + 4y = 8 the gradient is not 5 and the intercept is not 8. You must divide every term by 4 after moving 5x across."))

s2 = card(h2("2. The Equation from a Graph") +
    ul(["Read the <strong>y-intercept</strong> c where the line crosses the y-axis.",
        "Find the <strong>gradient</strong> m from a gradient triangle between two clear grid points (Lesson 33).",
        "Write y = mx + c, then check with another point on the line."]) +
    fig("fig35-1-two-lines.png", 1, "Line L passes through (0, −1) and (3, 5). Line K passes through (0, 4) and (6, 0).",
        "Grid from -2 to 7 across and -3 to 6 up. A blue line L passes through the marked points (0, -1) and (3, 5). An orange line K passes through (0, 4) and (6, 0).", 620) +
    worked(2, p("Find the equation of (a) line L &nbsp;(b) line K in Figure 35.1."),
           p("(a) L crosses the y-axis at −1, so c = −1. From (0, −1) to (3, 5): rise 6, run 3, m = 2. <strong>y = 2x − 1</strong>.") +
           p("(b) K crosses the y-axis at 4, so c = 4. From (0, 4) to (6, 0): fall 4, run 6, m = −4/6 = −2/3. <strong>y = −⅔x + 4</strong>.") +
           p("In the form ax + by = c: multiply by 3: 3y = −2x + 12, so <strong>2x + 3y = 12</strong>.") +
           p("Check: (6, 0) gives 2 × 6 + 0 = 12 ✓.", "color:#4A5568;")) +
    note("Take care", "Check the scales before reading a gradient from a graph. If the y-axis goes up in 2s, a rise of 3 squares is 6 units."))

s3 = card(h2("3. The Equation from a Point and a Gradient, or Two Points") +
    p("If you know the gradient m and one point (x₁, y₁), substitute them into y = mx + c and solve for c. If you know two points, find m first (Lesson 33), then use either point.") +
    worked(3, p("Find the equation of the line with gradient 3 that passes through (2, −1)."),
           p("y = 3x + c. Substitute (2, −1): −1 = 3 × 2 + c, so c = −7.") +
           p("<strong>y = 3x − 7</strong>.") +
           p("Check: 3 × 2 − 7 = −1 ✓.", "color:#4A5568;")) +
    worked(4, p("Find the equation of the line passing through the points (2, 5) and (4, 11)."),
           p("m = (11 − 5) ÷ (4 − 2) = 6 ÷ 2 = 3.") +
           p("y = 3x + c. Use (2, 5): 5 = 6 + c, so c = −1. <strong>y = 3x − 1</strong>.") +
           p("Check with the other point: 3 × 4 − 1 = 11 ✓.", "color:#4A5568;")) +
    fig("fig35-2-two-points.png", 2, "The line through (−2, 3) and (4, −1) falls 4 for a run of 6, so m = −2/3. It crosses the y-axis at 5/3.",
        "Grid from -3 to 5 across and -2 to 4 up. A blue line passes through the red points (-2, 3) and (4, -1). A green dashed triangle shows run 6 and fall 4. The y-intercept (0, 5/3) is marked in orange.", 620) +
    worked(5, p("Find the equation of the line through (−2, 3) and (4, −1). Give your answer in the form ax + by = c, where a, b and c are integers."),
           p("m = (−1 − 3) ÷ (4 − (−2)) = −4 ÷ 6 = −2/3.") +
           p("y = −⅔x + c. Use (−2, 3): 3 = 4/3 + c, so c = 5/3. y = −⅔x + 5/3.") +
           p("Multiply every term by 3: 3y = −2x + 5, so <strong>2x + 3y = 5</strong>.") +
           p("Check with (4, −1): 2 × 4 + 3 × (−1) = 5 ✓.", "color:#4A5568;")) +
    note("Take care", "&ldquo;Fully simplified&rdquo; means no fractions inside fractions and no common factor left: write 2x + 3y = 5, not 4x + 6y = 10 or y = −0.666&hellip;x + 1.666&hellip;"))

s4 = card(h2("4. Horizontal and Vertical Lines, and Points on a Line") +
    p("A <strong>horizontal</strong> line through (3, −2) has gradient 0, so its equation is <strong>y = −2</strong>. A <strong>vertical</strong> line through (3, −2) has every x-coordinate equal to 3, so its equation is <strong>x = 3</strong> (it cannot be written as y = mx + c).") +
    fig("fig35-3-horizontal-vertical.png", 3, "Through the point (3, −2): the vertical line x = 3 and the horizontal line y = −2.",
        "Grid from -3 to 5 across and -4 to 3 up. A green vertical line x = 3 and an orange horizontal line y = -2 cross at the red point (3, -2).", 600) +
    p("A point lies on a line if its coordinates <strong>satisfy</strong> the equation: substitute x and see whether you get the right y.") +
    worked(6, p("(a) Write down the equation of the line parallel to the x-axis through (5, 7). &nbsp;(b) Does the point (−3, 11) lie on the line y = −2x + 5?"),
           p("(a) Parallel to the x-axis means horizontal: <strong>y = 7</strong>.") +
           p("(b) Substitute x = −3: −2 × (−3) + 5 = 6 + 5 = 11. This equals the y-coordinate, so <strong>yes</strong>, it lies on the line.") +
           p("Check (a): every point on y = 7, e.g. (0, 7) and (5, 7), has y-coordinate 7 ✓.", "color:#4A5568;")) +
    note("Take care", "&ldquo;Parallel to the x-axis&rdquo; means horizontal, so y = k. &ldquo;Parallel to the y-axis&rdquo; means vertical, so x = k."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;In 5x + 4y = 8 the gradient is 5 and the y-intercept is 8.&rdquo;",
     "Rearrange to y = mx + c first: y = −5/4 x + 2, so the gradient is <strong>−5/4</strong> and the y-intercept is <strong>2</strong>."),
    ("&ldquo;A vertical line through (3, −2) is y = 3.&rdquo;",
     "On a vertical line every point has the same <strong>x</strong>-coordinate, so the equation is <strong>x = 3</strong>. y = 3 is horizontal.")])

apps = applications([
    ("Tariffs and bills", "A fixed charge plus a rate per unit gives y = mx + c: c is the standing charge and m the price per unit."),
    ("Predicting from data", "Scientists fit a straight line through results, find its equation and use it to predict new values (Lesson 68)."),
    ("Conversion formulas", "Temperature conversion F = 1.8C + 32 is the equation of a straight line with gradient 1.8 and intercept 32."),
    ("Computer graphics", "Drawing software stores each straight edge by its equation so it can be redrawn at any size.")])

summ = summary([
    "In y = mx + c, m is the gradient and c the y-intercept. Rearrange to y = &hellip; first.",
    "From a graph: read c where the line crosses the y-axis; find m from a gradient triangle using the scales.",
    "From a point and a gradient: substitute into y = mx + c and solve for c.",
    "From two points: find m = (y₂ − y₁) ÷ (x₂ − x₁), then c from either point; check with the other point.",
    "ax + by = c form: multiply through to clear fractions, e.g. 2x + 3y = 5. Give equations fully simplified.",
    "Horizontal line: y = k. Vertical line: x = k. A point lies on a line if its coordinates satisfy the equation."])

prac = practice([
    (p("Write down the gradient and the y-intercept of each line. &nbsp;(a) y = −3x + 7 &nbsp;(b) 2y = 3x − 8"),
     "(a) gradient <strong>−3</strong>, y-intercept <strong>7</strong> &nbsp;(b) y = 1.5x − 4: gradient <strong>3/2</strong>, y-intercept <strong>−4</strong>"),
    (p("Find the equation of the line passing through the points (2, 5) and (4, 11)."),
     "m = 6 ÷ 2 = 3; 5 = 6 + c, c = −1: <strong>y = 3x − 1</strong>"),
    (p("A straight line crosses the y-axis at (0, 2) and the x-axis at (4, 0).") +
     p("(a) Find the equation of the line in the form y = mx + c. &nbsp;(b) Write the equation in the form ax + by = c, where a, b and c are integers."),
     "(a) m = −2/4 = −½: <strong>y = −½x + 2</strong> &nbsp;(b) <strong>x + 2y = 4</strong>"),
    (p("A line has gradient −2 and passes through the point (3, 1).") +
     p("(a) Find the equation of the line. &nbsp;(b) Show that the point (−1, 9) lies on the line."),
     "(a) 1 = −6 + c, c = 7: <strong>y = −2x + 7</strong> &nbsp;(b) −2 × (−1) + 7 = 9 ✓"),
    (p("A is the point (−1, 5) and B is the point (3, −3).") +
     p("(a) Find the equation of the line AB. &nbsp;(b) Find the coordinates of the point where AB crosses the x-axis. &nbsp;(c) Write down the equation of the vertical line through B."),
     "(a) m = −8 ÷ 4 = −2; 5 = 2 + c, c = 3: <strong>y = −2x + 3</strong> &nbsp;(b) 0 = −2x + 3: <strong>(1.5, 0)</strong> &nbsp;(c) <strong>x = 3</strong>")])

book = bookrefs([{'section': 'Section 7.3 <em>The form y = mx + c</em>', 'pages': '243&ndash;245', 'examples': 'Worked examples on pages 243, 244 and 245', 'exercise': 'Section 7.3, Exercises 4, 5 and 6 (pages 244&ndash;245)'}])
res = resources(book, "C3.5 / E3.5", "20 (Core) and 43 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 36: Parallel Lines",
                     "You will use the fact that parallel lines have equal gradients to find the equation of a line parallel to a given line through a given point.")]
HTML = lesson(N, "Equations of Linear Graphs", "Topic 3: Coordinate Geometry &middot; Lesson 35", parts)
