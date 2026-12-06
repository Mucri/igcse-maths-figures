import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 27
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 27.%d" % k, cap, alt, width)
def values(xs, ys, ylab):
    """A table of values written down the page (x in the first column), so it fits a phone screen."""
    return table(["x", ylab], [[a, b] for a, b in zip(xs, ys)])

obj = objectives([dict(
    code="2.10", name="Graphs of functions", page="19 (Core) and 40 (Extended)",
    core=[("Construct tables of values, and draw, recognise and interpret graphs for functions of the following forms: ax + b; ± x² + ax + b; a/x (x ≠ 0), where a and b are integer constants.", ""),
          ("Solve associated equations graphically, including finding and interpreting roots by graphical methods.",
           "e.g. find the intersection of a line and a curve.")],
    ext=[("Construct tables of values, and draw, recognise and interpret graphs for functions of the following forms: ax<sup>n</sup> (includes sums of no more than three of these); ab<sup>x</sup> + c, where n = −2, −1, −½, 0, ½, 1, 2, 3; a and c are rational numbers; and b is a positive integer.",
          "Examples include: y = x³ + x − 4; y = 2x + 3/x²; y = ¼ × 2<sup>x</sup>."),
         ("Draw and interpret graphs representing exponential growth and decay problems.", "")],
    extra_note="Statement 2 (solving equations graphically) is the same for Core and Extended. Sketching curves without a table of values is in Lesson 28.")],
    p("You need Lesson 7 and Lesson 21 (indices), Lesson 16 (exponential growth and decay), Lesson 22 (solving equations) and Lesson 26 (gradient). You should also know:") +
    ul(["how to substitute negative numbers, e.g. (−3)² = 9 but −3² = −9",
        "how to plot coordinates (x, y) in all four quadrants"]))

intro = card(h2("Introduction") +
    p("Every formula y = &hellip; is a rule that turns an input x into an output y. Each pair (x, y) is a point, and all the points together make the <strong>graph</strong> of the function. The shape of the graph tells you which family the function belongs to: straight lines, U-shaped parabolas, the two separate branches of a reciprocal graph, the S-shape of a cubic, or the steep rise of an exponential.") +
    p("Graphs are also a way to <strong>solve equations</strong>. Where a curve crosses the x-axis, y = 0; where it crosses a straight line, the two expressions are equal. Reading these x-values off an accurate graph solves equations that are hard, or impossible, to solve by algebra at this level.") +
    p("In this lesson you will complete tables of values, draw and recognise linear, quadratic, reciprocal, cubic and exponential graphs, and solve equations graphically, including by drawing a suitable straight line."))

s1 = card(h2("1. Tables of Values and Straight-line Graphs") +
    p("To draw the graph of a function, make a <strong>table of values</strong>: choose x-values (the question usually gives them, or gives a range such as −1 ≤ x ≤ 4), work out each y-value, and plot the points (x, y).") +
    p("A <strong>linear function</strong> y = ax + b always gives a <strong>straight line</strong>. The number a is the <strong>gradient</strong>: a positive gradient slopes up from left to right, a negative gradient slopes down, and a = 0 gives a horizontal line. The number b is the <strong>y-intercept</strong>, where the line crosses the y-axis. For example y = 2x + 3 has gradient 2 and y-intercept 3, and y = −x − 1 has gradient −1 and y-intercept −1.") +
    worked(1, p("(a) Complete the table of values for y = 2x − 3.") +
              values(["−1", "0", "1", "2", "3", "4"], ["", "−3", "", "", "", ""], "y = 2x − 3") +
              p("(b) Draw the graph of y = 2x − 3 for −1 ≤ x ≤ 4. &nbsp;(c) Use your graph to solve 2x − 3 = 0 and 2x − 3 = 4."),
           p("(a) For example, when x = −1: y = 2 × (−1) − 3 = −5. The y-values are <strong>−5, −3, −1, 1, 3, 5</strong>.") +
           p("(b) Plot (−1, −5), (0, −3), (1, −1), (2, 1), (3, 3), (4, 5) and join them with a <strong>ruler</strong> into one straight line.") +
           p("(c) The line crosses the x-axis (y = 0) at <strong>x = 1.5</strong>. Across from y = 4 to the line and down: <strong>x = 3.5</strong>.") +
           p("Check: the y-values go up by 2 each time x goes up by 1, which is the gradient ✓. Algebra: 2x − 3 = 4 gives x = 3.5 ✓.", "color:#4A5568;")) +
    note("Take care", "Three points are enough for a straight line, and the third point is a check: if your points do not line up, one y-value is wrong. Always draw the line across the <strong>whole</strong> range of x asked for."))

s2 = card(h2("2. Quadratic Graphs and Solving Equations") +
    p("A <strong>quadratic function</strong> has an x² term and no higher power, for example y = x², y = 5 − 3x² or y = x² + x − 4. Its graph is a smooth curve called a <strong>parabola</strong>:") +
    ul(["When the x² term is <strong>positive</strong> (y = x² + &hellip;) the curve is U-shaped with a <strong>minimum</strong> point.",
        "When the x² term is <strong>negative</strong> (y = −x² + &hellip;) the curve is ∩-shaped with a <strong>maximum</strong> point.",
        "The highest or lowest point is the <strong>turning point</strong> (vertex). The curve is symmetrical about a vertical <strong>line of symmetry</strong> through it.",
        "The <strong>roots</strong> are the x-values where the curve crosses the x-axis, where y = 0."]) +
    p("To solve an equation graphically, read the x-coordinates where the curve meets a line. For f(x) = 0 use the x-axis; for f(x) = k use the horizontal line y = k; for f(x) = (a linear expression) draw that straight line.") +
    fig("fig27-1-quadratic.png", 1, "The graph of y = x² + 2x − 2 with the lines y = 3 and y = x + 2. Each intersection gives the solution of an equation.",
        "U-shaped parabola through (−4, 6), (−3, 1), (−2, −2), (−1, −3), (0, −2), (1, 1), (2, 6), with minimum point (−1, −3) and a dashed line of symmetry x = −1. It crosses the x-axis at about −2.7 and 0.7. The horizontal line y = 3 crosses it at about −3.4 and 1.4. The line y = x + 2 crosses it at about −2.6 and 1.6.", 720) +
    worked(2, p("(a) Complete the table of values for y = x² + 2x − 2.") +
              values(["−4", "−3", "−2", "−1", "0", "1", "2"], ["6", "", "−2", "", "", "1", ""], "y = x² + 2x − 2") +
              p("(b) Draw the graph for −4 ≤ x ≤ 2 and write down the coordinates of its turning point.") +
              p("(c) Use your graph to solve (i) x² + 2x − 2 = 0, (ii) x² + 2x − 2 = 3.") +
              p("(d) By drawing a suitable straight line, solve x² + x − 4 = 0."),
           p("(a) For example, x = −3: (−3)² + 2(−3) − 2 = 9 − 6 − 2 = 1. The missing values are <strong>1, −3, −2, 6</strong>, so the y-values are 6, 1, −2, −3, −2, 1, 6.") +
           p("(b) Plot the points and join them with a smooth U-shaped curve (Figure 27.1). The values are symmetrical about x = −1, so the turning point is <strong>(−1, −3)</strong>, a minimum.") +
           p("(c)(i) The curve crosses the x-axis at <strong>x ≈ −2.7 and x ≈ 0.7</strong>. (ii) Draw y = 3: it meets the curve at <strong>x ≈ −3.4 and x ≈ 1.4</strong>.") +
           p("(d) Make the left side of the new equation look like the curve: x² + x − 4 = 0 &rArr; x² + 2x − 2 = x + 2 (add x + 2 to both sides). Draw <strong>y = x + 2</strong>: it meets the curve at <strong>x ≈ −2.6 and x ≈ 1.6</strong>.") +
           p("Check with the quadratic formula: (c)(i) x = −1 ± √3 = −2.73 or 0.73; (c)(ii) x = −1 ± √6 = −3.45 or 1.45; (d) x = (−1 ± √17)/2 = −2.56 or 1.56 ✓. Answers read from a graph are accepted within half a small square.", "color:#4A5568;")) +
    note("Take care", "Join the points of a quadratic with a <strong>smooth curve</strong>, never with straight ruled segments, and do not make the bottom flat between the two lowest points: the turning point lies between them. On a calculator, type (−3)² with brackets; −3² gives −9."))

s3 = card(h2("3. Reciprocal, Cubic and Other Graphs") +
    p("A <strong>reciprocal function</strong> has the form y = a/x. There is no value at x = 0 (you cannot divide by zero), so the graph has <strong>two separate branches</strong>. As x gets close to 0 the curve shoots off towards the y-axis, and as x gets large it gets closer and closer to the x-axis without touching it. Lines that a curve approaches but never meets are called <strong>asymptotes</strong>; for y = a/x they are the x-axis and the y-axis. When a is positive the branches are in the first and third quadrants; when a is negative they are in the second and fourth.") +
    worked(3, p("(a) Complete the table of values for y = 4/x.") +
              values(["−4", "−2", "−1", "−0.5", "0.5", "1", "2", "4"], ["−1", "", "", "−8", "", "4", "", ""], "y = 4/x") +
              p("(b) Draw the graph of y = 4/x for −4 ≤ x ≤ −0.5 and 0.5 ≤ x ≤ 4.") +
              p("(c) On the same grid, draw the line y = 5 − x and use it to solve the equation 4/x = 5 − x."),
           p("(a) The missing values are <strong>−2, −4, 8, 2, 1</strong>, so the y-values are −1, −2, −4, −8, 8, 4, 2, 1.") +
           p("(b) Draw two separate smooth curves, one for the negative x-values and one for the positive x-values (Figure 27.2). Do <strong>not</strong> join them across x = 0.") +
           p("(c) Plot (0, 5) and (5, 0) and join them. The line crosses the curve at (1, 4) and (4, 1), so <strong>x = 1 or x = 4</strong>.") +
           p("Check by algebra: 4/x = 5 − x &rArr; 4 = 5x − x² &rArr; x² − 5x + 4 = 0 &rArr; (x − 1)(x − 4) = 0 ✓.", "color:#4A5568;")) +
    fig("fig27-2-reciprocal.png", 2, "The two branches of y = 4/x and the line y = 5 − x, which meets the curve at (1, 4) and (4, 1).",
        "Graph of y = 4/x with one branch in the first quadrant through (0.5, 8), (1, 4), (2, 2), (4, 1) and another in the third quadrant through (-0.5, -8), (-1, -4), (-2, -2), (-4, -1). The straight line y = 5 - x crosses the first-quadrant branch at (1, 4) and (4, 1).", 720) +
    h3("Cubic graphs and sums of powers (Extended)") +
    p("A <strong>cubic function</strong> has an x³ term as its highest power, such as y = x³ + x − 4. When the x³ term is positive the graph rises from bottom left to top right, often with a maximum and a minimum turning point in between; it can cross the x-axis up to three times. Extended questions also use sums of powers such as y = 2x + 3/x² or y = x² − 1/x: make a table of values and plot it in exactly the same way.") +
    worked(4, p("(a) Complete the table of values for y = x³ − 3x + 1.") +
              values(["−2", "−1.5", "−1", "−0.5", "0", "0.5", "1", "1.5", "2"], ["−1", "2.125", "", "2.375", "", "−0.375", "", "−0.125", "3"], "y = x³ − 3x + 1") +
              p("(b) Draw the graph for −2 ≤ x ≤ 2. &nbsp;(c) Use your graph to solve (i) x³ − 3x + 1 = 0, (ii) x³ − 3x + 1 = 2."),
           p("(a) x = −1: (−1)³ − 3(−1) + 1 = −1 + 3 + 1 = <strong>3</strong>; x = 0: <strong>1</strong>; x = 1: 1 − 3 + 1 = <strong>−1</strong>.") +
           p("(b) Plot the nine points and draw a smooth curve (Figure 27.3): a maximum near (−1, 3) and a minimum near (1, −1).") +
           p("(c)(i) The curve crosses the x-axis three times: <strong>x ≈ −1.9, x ≈ 0.3 and x ≈ 1.5</strong>.") +
           p("(c)(ii) Draw y = 2: <strong>x ≈ −1.5, x ≈ −0.3 and x ≈ 1.9</strong>.") +
           p("Check: the exact roots of (i) are −1.879, 0.347 and 1.532, and of (ii) −1.532, −0.347 and 1.879, so the graph readings are correct to 1 decimal place ✓.", "color:#4A5568;")) +
    fig("fig27-3-cubic.png", 3, "The cubic y = x³ − 3x + 1 crosses the x-axis three times and the line y = 2 three times.",
        "S-shaped cubic curve through (-2, -1), (-1, 3), (0, 1), (1, -1), (2, 3), with a maximum at (-1, 3) and a minimum at (1, -1). It crosses the x-axis at about -1.9, 0.3 and 1.5, marked in red. The horizontal line y = 2 crosses it at about -1.5, -0.3 and 1.9, marked in orange.", 720) +
    worked(5, p("(a) Complete the table of values for y = 2x + 3/x², giving values correct to 1 decimal place where necessary.") +
              values(["0.5", "1", "1.5", "2", "2.5", "3"], ["13", "", "", "4.75", "", "6.3"], "y = 2x + 3/x²") +
              p("(b) Use the table to estimate the least value of y for x &gt; 0."),
           p("(a) x = 1: 2 + 3 = <strong>5</strong>; x = 1.5: 3 + 3 ÷ 2.25 = 4.33&hellip; = <strong>4.3</strong>; x = 2.5: 5 + 3 ÷ 6.25 = <strong>5.48</strong> (5.5).") +
           p("(b) The values fall from 13 to about 4.3 and then rise again, so the curve has a minimum near x = 1.5: the least value of y is about <strong>4.3</strong>.") +
           p("Check: a more accurate method (Lesson 29) gives the minimum at x = 1.44, y = 4.33 ✓.", "color:#4A5568;")) +
    note("Take care", "For y = 3/x², square x <strong>before</strong> dividing: when x = 0.5, x² = 0.25 and 3 ÷ 0.25 = 12, so y = 1 + 12 = 13. A reciprocal graph never crosses an axis, so never plot a point at x = 0."))

s4 = card(h2("4. Exponential Graphs, Growth and Decay (Extended)") +
    p("An <strong>exponential function</strong> has x in the power, such as y = 2<sup>x</sup>, y = ¼ × 2<sup>x</sup> or y = 3 × 2<sup>x</sup> − 4. The graph of y = 2<sup>x</sup> passes through (0, 1), because 2<sup>0</sup> = 1. To the right it grows faster and faster, doubling every time x goes up by 1; to the left it gets closer and closer to the x-axis (an asymptote) but y is always positive.") +
    worked(6, p("(a) Complete the table of values for y = 2<sup>x</sup>.") +
              values(["−3", "−2", "−1", "0", "1", "2", "3"], ["0.125", "", "", "", "2", "", "8"], "y = 2<sup>x</sup>") +
              p("(b) Draw the graph for −3 ≤ x ≤ 3. &nbsp;(c) Use your graph to solve (i) 2<sup>x</sup> = 5, (ii) 2<sup>x</sup> = x + 2."),
           p("(a) 2<sup>−2</sup> = 1/4 = <strong>0.25</strong>, 2<sup>−1</sup> = <strong>0.5</strong>, 2<sup>0</sup> = <strong>1</strong>, 2<sup>2</sup> = <strong>4</strong>.") +
           p("(b) Plot the points and join them with a smooth curve that stays above the x-axis (Figure 27.4).") +
           p("(c)(i) Across from y = 5 to the curve and down: <strong>x ≈ 2.3</strong>.") +
           p("(c)(ii) Draw y = x + 2 through (0, 2) and (2, 4). It crosses the curve twice: <strong>x ≈ −1.7 and x = 2</strong>.") +
           p("Check: 2<sup>2.3</sup> = 4.92, close to 5 ✓ (the exact value is 2.32). 2<sup>2</sup> = 4 = 2 + 2 ✓, and 2<sup>−1.7</sup> = 0.31 ≈ −1.7 + 2 = 0.3 ✓.", "color:#4A5568;")) +
    fig("fig27-4-exponential.png", 4, "The exponential curve y = 2<sup>x</sup> with the lines y = 5 and y = x + 2.",
        "Exponential curve y = 2 to the power x through (-3, 0.125), (-2, 0.25), (-1, 0.5), (0, 1), (1, 2), (2, 4), (3, 8), close to the x-axis on the left and rising steeply on the right. The line y = 5 meets it at x about 2.3. The line y = x + 2 crosses it at (-1.7, 0.3) and (2, 4).", 720) +
    p("Exponential <strong>growth and decay problems</strong> (Lesson 16) can be solved from a graph too. Make a table from the formula, plot the points with time on the horizontal axis, join them with a smooth curve and read off the answer.") +
    worked(7, p("A car is bought for 12 000 dollars. Its value after t years is V = 12 000 × 0.85<sup>t</sup> dollars.") +
              p("(a) Complete a table of values for t = 0, 1, 2, &hellip;, 8, giving values to the nearest 10 dollars, and draw the graph of V against t.") +
              p("(b) Use your graph to estimate when the car is worth half of its original value. &nbsp;(c) By how many dollars does the value fall in the first year, and in the eighth year?"),
           p("(a) V = 12 000, 10 200, 8670, 7370, 6260, 5320, 4530, 3850, 3270 for t = 0 to 8. Join the points with a smooth curve that gets less steep.") +
           p("(b) Across from V = 6000 to the curve and down: <strong>t ≈ 4.3 years</strong>.") +
           p("(c) First year: 12 000 − 10 200 = <strong>1800 dollars</strong>. Eighth year: 3846.93 − 3269.89 = <strong>577 dollars</strong> (to the nearest dollar). The fall each year gets smaller: this is exponential decay.") +
           p("Check: 12 000 × 0.85<sup>4.3</sup> = 5966 ≈ 6000 ✓ (the exact time is 4.27 years).", "color:#4A5568;")) +
    note("Take care", "An exponential curve is not a straight line and not a parabola: it has no turning point and it is not symmetrical. Do not let a decay curve touch the horizontal axis: the value never reaches zero."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The graph of y = 4/x is one curve, so I join the point at x = −0.5 to the point at x = 0.5.&rdquo;",
     "y = 4/x has <strong>no value at x = 0</strong>. The graph is two separate branches, each approaching the y-axis without touching it."),
    ("&ldquo;To solve x² + x − 4 = 0 on the graph of y = x² + 2x − 2, I read where the curve crosses the x-axis.&rdquo;",
     "The x-axis gives the solutions of x² + 2x − 2 = 0 only. Rearrange the new equation so one side is x² + 2x − 2: then the other side, <strong>x + 2</strong>, is the line to draw.")])

apps = applications([
    ("Business break-even", "A firm plots its cost and its income against the number of items sold; where the two graphs cross, it breaks even, and to the right of that point it makes a profit."),
    ("Projectiles", "The height of a thrown ball, a jet of water or a basketball shot follows a parabola; its turning point is the greatest height and its roots show where it lands."),
    ("Physics and engineering", "Many laws are reciprocal: at a fixed pressure-volume product, halving the volume of a gas doubles its pressure, giving a graph of the form y = a/x."),
    ("Medicine and population", "Exponential graphs show how bacteria multiply and how a drug decays in the body, so doctors can read off when the dose falls below a safe level.")])

summ = summary([
    "Make a table of values, plot the points and join them: ruled straight line for linear, smooth curve for everything else.",
    "y = ax + b: straight line, gradient a, y-intercept b.",
    "y = ±x² + ax + b: parabola, U-shaped (+x²) or ∩-shaped (−x²), with a turning point and a vertical line of symmetry.",
    "y = a/x: two branches; the axes are asymptotes; no point at x = 0.",
    "Extended: cubics (x³) have up to three roots; y = ab<sup>x</sup> + c is exponential, with a horizontal asymptote; growth and decay problems can be read from their graphs.",
    "To solve f(x) = 0 read where the curve crosses the x-axis; to solve f(x) = g(x) read the x-coordinates where the two graphs cross.",
    "To use a graph you have already drawn, rearrange the new equation so one side is the curve&rsquo;s expression; the other side is the line to draw."])

prac = practice([
    (p("(a) Complete a table of values for y = x² − 4x + 3 for x = 0, 1, 2, 3, 4.") +
     p("(b) Draw the graph for 0 ≤ x ≤ 4. &nbsp;(c) Write down the roots of x² − 4x + 3 = 0, the equation of the line of symmetry and the coordinates of the turning point."),
     "(a) y = 3, 0, −1, 0, 3 &nbsp;(b) smooth U-shaped curve &nbsp;(c) roots <strong>x = 1 and x = 3</strong>; line of symmetry <strong>x = 2</strong>; turning point <strong>(2, −1)</strong>"),
    (p("(a) Complete a table of values for y = 6/x for x = 1, 2, 3, 4 and 6, and draw the graph for 1 ≤ x ≤ 6.") +
     p("(b) On the same grid, draw the line y = 7 − x. &nbsp;(c) Use your graph to solve 6/x = 7 − x."),
     "(a) y = 6, 3, 2, 1.5, 1 &nbsp;(b) line through (1, 6) and (6, 1) &nbsp;(c) <strong>x = 1 or x = 6</strong> (check: 6/x = 7 − x gives x² − 7x + 6 = 0, (x − 1)(x − 6) = 0)"),
    (p("(a) Complete a table of values for y = x³ − 4x for x = −3, −2, −1, 0, 1, 2, 3 and draw the graph.") +
     p("(b) Write down the solutions of x³ − 4x = 0. &nbsp;(c) Use your graph to solve x³ − 4x = 1, giving your answers correct to 1 decimal place."),
     "(a) y = −15, 0, 3, 0, −3, 0, 15 &nbsp;(b) <strong>x = −2, 0, 2</strong> &nbsp;(c) draw y = 1: <strong>x ≈ −1.9, −0.3, 2.1</strong> (exact values −1.861, −0.254, 2.115)"),
    (p("The graph of y = x² − 2x − 3 has been drawn for −2 ≤ x ≤ 5.") +
     p("(a) Find the equation of the straight line that you should draw on the grid to solve x² − 3x − 5 = 0.") +
     p("(b) Hence solve x² − 3x − 5 = 0, giving your answers correct to 1 decimal place."),
     "(a) (x² − 2x − 3) − (x² − 3x − 5) = x + 2, so x² − 3x − 5 = 0 is the same as x² − 2x − 3 = x + 2: draw <strong>y = x + 2</strong> &nbsp;(b) <strong>x ≈ −1.2 and x ≈ 4.2</strong> (exact: (3 ± √29)/2 = −1.19 or 4.19)"),
    (p("(a) Complete a table of values for y = 3 × 2<sup>x</sup> − 4 for x = −2, −1, 0, 1, 2 and draw the graph for −2 ≤ x ≤ 2.") +
     p("(b) Use your graph to solve 3 × 2<sup>x</sup> − 4 = 0. &nbsp;(c) Describe what happens to y as x becomes large and negative."),
     "(a) y = −3.25, −2.5, −1, 2, 8 &nbsp;(b) <strong>x ≈ 0.4</strong> (exact 0.415) &nbsp;(c) 2<sup>x</sup> gets closer and closer to 0, so y gets closer and closer to <strong>−4</strong> but never reaches it: y = −4 is an asymptote")])

book = bookrefs([{'section': 'Section 7.4 <em>Plotting curves</em>: quadratic, reciprocal, cubic and exponential graphs', 'pages': '246&ndash;253', 'examples': 'Examples on pages 246 and 247', 'exercise': 'Chapter 7 Exercise 7 (page 247), Exercise 8 (page 248), Exercise 9 (page 250) and Exercise 10 (page 251)'},
                 {'section': 'Section 7.6 <em>Graphical solution of equations</em>', 'pages': '255&ndash;259', 'examples': 'Examples on pages 256 and 257', 'exercise': 'Chapter 7 Exercise 12 (page 257)'}])
res = resources(book, "C2.10 / E2.10", "19 (Core) and 40 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 28: Sketching Curves",
                     "You will sketch linear, quadratic, cubic, reciprocal and exponential graphs from their equations, showing intercepts, turning points (found by completing the square) and asymptotes.")]
HTML = lesson(N, "Graphs of Functions", "Topic 2: Algebra and Graphs &middot; Lesson 27", parts)
