import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 32
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 32.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="3.2", name="Drawing linear graphs", page="20 (Core) and 43 (Extended)",
    core=[("Draw straight-line graphs for linear equations.",
           "Equations will be given in the form y = mx + c (e.g. y = −2x + 5), unless a table of values is given.")],
    ext=[("Draw straight-line graphs for linear equations (Extended: the equation may be in any linear form).",
          "Examples include: y = −2x + 5; y = 7 − 4x; 3x + 2y = 5.")],
    extra_note="The statement is the same for Core and Extended; only the notes differ. Core questions give the equation as y = mx + c or give a table of values; Extended questions also use forms such as 3x + 2y = 5 (Section 3).")],
    p("You need Lesson 31 (plotting coordinates in all four quadrants) and Lesson 18 (substituting numbers into an expression). You should be able to:") +
    ul(["work out 2 × (−3) − 1 = −7 and 5 − 3 × (−2) = 11 without a calculator",
        "rearrange a simple equation, e.g. make y the subject of 2y = 6 − 3x (Lesson 22)"]))

intro = card(h2("Introduction") +
    p("A taxi charges a fixed fee of $3 plus $2 for every kilometre. The cost y for a journey of x km is y = 2x + 3. Every extra kilometre adds the same amount, so when you plot cost against distance the points lie on a <strong>straight line</strong>. An equation like this, with x and y only to the power 1, is called a <strong>linear equation</strong>, and its graph is a straight line.") +
    p("In this lesson you will draw straight-line graphs in three ways: from a <strong>table of values</strong>, from the <strong>gradient and y-intercept</strong> in y = mx + c, and from the points where a line crosses the axes. You will also draw horizontal and vertical lines and use two lines to find where they cross."))

s1 = card(h2("1. Using a Table of Values") +
    p("This method works for every linear equation and is the one Cambridge expects when a question gives you a table to complete.") +
    ul(["Choose at least three x-values (the question usually gives them). Three points are enough: the third is a check.",
        "Substitute each x-value into the equation to find y. Write the results in the table.",
        "Plot each point (x, y) and join them with <strong>one straight line drawn with a ruler</strong>, across the whole range of x asked for."]) +
    worked(1, p("(a) Complete the table of values for y = 2x − 3.") +
              table(["x", "−2", "−1", "0", "1", "2", "3", "4"], [["y", "", "−5", "", "", "1", "", ""]]) +
              p("(b) Draw the graph of y = 2x − 3 for −2 ≤ x ≤ 4."),
           p("(a) x = −2: y = 2 × (−2) − 3 = −7. &nbsp;x = 0: y = −3. &nbsp;x = 1: y = −1. &nbsp;x = 3: y = 3. &nbsp;x = 4: y = 5.") +
           table(["x", "−2", "−1", "0", "1", "2", "3", "4"], [["y", "<strong>−7</strong>", "−5", "<strong>−3</strong>", "<strong>−1</strong>", "1", "<strong>3</strong>", "<strong>5</strong>"]]) +
           p("(b) Plot the seven points and join them with a ruler (Figure 32.1).") +
           p("Check: the y-values go up by 2 each time x goes up by 1, as they must for 2x. If one point is off the line, recalculate it.", "color:#4A5568;")) +
    fig("fig32-1-table-of-values.png", 1, "The graph of y = 2x − 3 for −2 ≤ x ≤ 4. All seven points lie on one straight line.",
        "Grid with x from -2 to 4 and y from -7 to 6. Points (-2, -7), (-1, -5), (0, -3), (1, -1), (2, 1), (3, 3) and (4, 5) are plotted and joined by a straight blue line labelled y = 2x - 3.", 600) +
    note("Take care", "Watch the signs when x is negative: 2 × (−2) − 3 = −4 − 3 = −7, not −1. A point that does not fit the line almost always comes from a sign slip."))

s2 = card(h2("2. The Gradient-Intercept Method: y = mx + c") +
    p("When the equation is in the form <strong>y = mx + c</strong>:") +
    ul(["<strong>c</strong> is the <strong>y-intercept</strong>: the line crosses the y-axis at (0, c).",
        "<strong>m</strong> is the <strong>gradient</strong>: for every 1 unit to the right, the line goes up m units (down if m is negative). If m is a fraction p/q, go q units right and p units up."]) +
    formula("y = mx + c", "m = gradient (steepness) &nbsp;&middot;&nbsp; c = y-intercept, where the line crosses the y-axis") +
    p("To draw the line, plot (0, c), use the gradient to find a second point, then a third as a check, and join them. You will calculate gradients in Lesson 33 and find equations in Lesson 35.") +
    fig("fig32-2-gradient-intercept.png", 2, "Start at the y-intercept and use the gradient as a step: ½ means 2 right, 1 up; −2 means 1 right, 2 down.",
        "Grid from -3 to 5 across and -3 to 7 up. Blue line y = one half x + 1 starts at (0, 1); green dashed steps show 2 right and 1 up to (2, 2). Orange line y = -2x + 5 starts at (0, 5); green dashed steps show 1 right and 2 down to (1, 3).", 620) +
    worked(2, p("Without a table, draw the graphs of (a) y = ½x + 1 &nbsp;(b) y = −2x + 5."),
           p("(a) c = 1, so start at (0, 1). m = ½: go 2 right and 1 up to (2, 2), and again to (4, 3). Join the points.") +
           p("(b) c = 5, so start at (0, 5). m = −2: go 1 right and 2 <strong>down</strong> to (1, 3), and again to (2, 1). Join the points.") +
           p("Check (b): substitute x = 2 into the equation: −2 × 2 + 5 = 1 ✓.", "color:#4A5568;")) +
    worked(3, p("Write down the gradient and the y-intercept of the line y = 7 − 4x."),
           p("Rewrite in the order y = mx + c: y = −4x + 7.") +
           p("Gradient m = <strong>−4</strong>; y-intercept c = <strong>7</strong>, i.e. the point (0, 7).") +
           p("Check: when x = 0, y = 7 − 0 = 7 ✓.", "color:#4A5568;")) +
    note("Take care", "In y = 7 − 4x the gradient is −4, not 7. The gradient is always the number multiplying x, together with its sign."))

s3 = card(h2("3. Lines in Other Forms") +
    p("<strong>Equations like 3x + 2y = 6.</strong> The quickest way is to find where the line crosses the axes (the <strong>cover-up method</strong>):") +
    ul(["Put x = 0 to find where it crosses the y-axis: 2y = 6, so y = 3. Point (0, 3).",
        "Put y = 0 to find where it crosses the x-axis: 3x = 6, so x = 2. Point (2, 0).",
        "Join the two points and extend the line. Check with a third point, e.g. x = 4: 12 + 2y = 6, y = −3, and (4, −3) is on the line."]) +
    p("You can also rearrange to y = mx + c: 2y = 6 − 3x, so y = −1.5x + 3 (gradient −1.5, y-intercept 3).") +
    p("<strong>Horizontal and vertical lines.</strong> The line <strong>y = 4</strong> joins all points whose y-coordinate is 4, so it is <strong>horizontal</strong> (gradient 0). The line <strong>x = −1</strong> joins all points whose x-coordinate is −1, so it is <strong>vertical</strong>. The x-axis is the line y = 0 and the y-axis is the line x = 0.") +
    fig("fig32-3-other-forms.png", 3, "3x + 2y = 6 crosses the axes at (0, 3) and (2, 0). The line x = −1 is vertical; y = 4 is horizontal.",
        "Grid from -3 to 5 on both axes. Blue line 3x + 2y = 6 passes through the marked points (0, 3) and (2, 0). A green vertical line x = -1 and an orange horizontal line y = 4.", 620) +
    worked(4, p("Draw the line 3x + 2y = 5 for −1 ≤ x ≤ 3."),
           p("The intercept method gives x = 5/3 at y = 0, which is awkward to plot, so use a table instead. Rearrange: 2y = 5 − 3x, so y = (5 − 3x)/2.") +
           table(["x", "−1", "1", "3"], [["y", "4", "1", "−2"]]) +
           p("Plot (−1, 4), (1, 1) and (3, −2) and join them with a ruler.") +
           p("Check: 3 × 3 + 2 × (−2) = 9 − 4 = 5 ✓.", "color:#4A5568;")) +
    note("Take care", "x = 3 is a <strong>vertical</strong> line, even though the letter is x. Ask yourself which coordinate stays the same: on x = 3 every point has x-coordinate 3."))

s4 = card(h2("4. Using Two Straight-Line Graphs") +
    p("Every point on a line satisfies its equation. So the point where two lines <strong>cross</strong> satisfies <strong>both</strong> equations: its coordinates are the solution of the simultaneous equations (Lesson 22). Read the answer from the graph as accurately as the grid allows.") +
    fig("fig32-4-intersection.png", 4, "The lines y = 2x − 1 and x + y = 5 cross at (2, 3), so x = 2, y = 3 solves both equations.",
        "Grid from -1 to 5 across and -2 to 6 up. Blue line y = 2x - 1 and orange line x + y = 5 cross at the red point (2, 3), with dashed guide lines to x = 2 and y = 3.", 620) +
    worked(5, p("(a) On the same grid, draw the lines y = 2x − 1 and x + y = 5 for −1 ≤ x ≤ 5.") +
              p("(b) Use your graph to solve the simultaneous equations y = 2x − 1 and x + y = 5."),
           p("(a) y = 2x − 1: points (0, −1), (2, 3), (4, 7) or use c = −1 and m = 2. x + y = 5: intercepts (0, 5) and (5, 0).") +
           p("(b) The lines cross at (2, 3), so <strong>x = 2, y = 3</strong>.") +
           p("Check in both equations: 2 × 2 − 1 = 3 ✓ and 2 + 3 = 5 ✓.", "color:#4A5568;")) +
    note("Take care", "Draw lines long enough to cross. If the intersection is off your grid, you have not drawn the lines over the full range of x the question asks for."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The line y = 7 − 4x has gradient 7, because 7 comes first.&rdquo;",
     "The gradient is the <strong>coefficient of x</strong>: y = −4x + 7 has gradient −4 and y-intercept 7."),
    ("&ldquo;x = 3 is a horizontal line because it goes along the x-axis.&rdquo;",
     "On x = 3 every point has x-coordinate 3, so the line is <strong>vertical</strong>, crossing the x-axis at (3, 0). y = 3 is horizontal.")])

apps = applications([
    ("Taxi and phone tariffs", "A fixed charge plus a rate per kilometre or per minute gives a straight-line graph; c is the fixed charge and m is the rate."),
    ("Conversion graphs", "Currency and temperature conversions (e.g. F = 1.8C + 32) are straight lines, so values can be read off quickly."),
    ("Break-even", "Businesses draw cost and income lines on the same axes; where they cross shows the sales needed to break even."),
    ("Science experiments", "When two quantities are related linearly, such as the stretch of a spring and the load, the plotted results lie on a straight line.")])

summ = summary([
    "A linear equation (x and y to the power 1 only) has a straight-line graph.",
    "Table of values: choose x, calculate y, plot at least three points, join with a ruler over the full range.",
    "y = mx + c: start at the y-intercept (0, c), then use the gradient m as a step (1 right, m up).",
    "ax + by = c: put x = 0 and y = 0 to find where the line crosses the axes; use a table if the intercepts are awkward.",
    "y = k is horizontal; x = k is vertical. The x-axis is y = 0 and the y-axis is x = 0.",
    "Where two lines cross gives the solution of the two equations simultaneously."])

prac = practice([
    (p("(a) Complete the table of values for y = 3x + 2.") +
     table(["x", "−2", "−1", "0", "1", "2"], [["y", "", "−1", "", "", "8"]]) +
     p("(b) Write down the coordinates of the point where the graph crosses the y-axis."),
     "(a) y = <strong>−4, −1, 2, 5, 8</strong> &nbsp;(b) <strong>(0, 2)</strong>"),
    (p("Write down the gradient and the y-intercept of each line.") +
     p("(a) y = −½x + 4 &nbsp;(b) y = 6 − 5x &nbsp;(c) y = −3"),
     "(a) gradient <strong>−½</strong>, y-intercept <strong>4</strong> &nbsp;(b) gradient <strong>−5</strong>, y-intercept <strong>6</strong> &nbsp;(c) gradient <strong>0</strong>, y-intercept <strong>−3</strong> (horizontal line)"),
    (p("The line 4x + 3y = 12 crosses the x-axis at A and the y-axis at B.") +
     p("(a) Find the coordinates of A and B. &nbsp;(b) Show that the point (6, −4) lies on the line."),
     "(a) y = 0: 4x = 12, <strong>A(3, 0)</strong>; x = 0: 3y = 12, <strong>B(0, 4)</strong> &nbsp;(b) 4 × 6 + 3 × (−4) = 24 − 12 = 12 ✓"),
    (p("(a) Find the coordinates of two points on the line y = −2x − 1.") +
     p("(b) The point (k, 7) lies on this line. Find k."),
     "(a) e.g. <strong>(0, −1)</strong> and <strong>(1, −3)</strong> (any two points with y = −2x − 1) &nbsp;(b) 7 = −2k − 1, so <strong>k = −4</strong>"),
    (p("The lines y = x + 1 and 2x + y = 10 are drawn on the same grid for 0 ≤ x ≤ 5.") +
     p("(a) Use the equations to find where each line crosses the y-axis. &nbsp;(b) Find the coordinates of the point where the two lines cross. &nbsp;(c) Find the area of the triangle formed by the two lines and the y-axis."),
     "(a) <strong>(0, 1)</strong> and <strong>(0, 10)</strong> &nbsp;(b) 2x + x + 1 = 10, x = 3: <strong>(3, 4)</strong> &nbsp;(c) base 10 − 1 = 9 on the y-axis, height 3: ½ × 9 × 3 = <strong>13.5 square units</strong>")])

book = bookrefs([{'section': 'Section 7.1 <em>Drawing accurate graphs</em>', 'pages': '239&ndash;240', 'examples': 'Worked example on page 239', 'exercise': 'Section 7.1, Exercise 1 (page 239)'},
                 {'section': 'Section 7.3 <em>The form y = mx + c</em>', 'pages': '243&ndash;245', 'examples': 'Worked examples on pages 243&ndash;245', 'exercise': 'Section 7.3, Exercise 3 (page 243)'}])
res = resources(book, "C3.2 / E3.2", "20 (Core) and 43 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 33: Gradient of Linear Graphs",
                     "You will calculate the gradient of a straight line from a graph and from the coordinates of two points, and see what positive, negative, zero and undefined gradients look like.")]
HTML = lesson(N, "Drawing Linear Graphs", "Topic 3: Coordinate Geometry &middot; Lesson 32", parts)
