import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 28
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 28.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.11", name="Sketching curves", page="19 (Core) and 41 (Extended)",
    core=[("Recognise, sketch and interpret graphs of the following functions: (a) linear (b) quadratic.",
           "Knowledge of symmetry and roots is required. Knowledge of turning points is not required.")],
    ext=[("Recognise, sketch and interpret graphs of the following functions: (c) cubic (d) reciprocal (e) exponential.",
          "Functions will be equivalent to: ax + by = c; y = ax² + bx + c; y = ax³ + b; y = ax³ + bx² + cx; y = a/x + b; y = ar<sup>x</sup> + b, where a, b and c are rational numbers and r is a rational, positive number. Knowledge of turning points, roots and symmetry is required. Knowledge of vertical and horizontal asymptotes is required. Finding turning points of quadratics by completing the square is required.")],
    extra_note="E2.11 lists (a) linear and (b) quadratic as well as (c)&ndash;(e); Extended candidates must also find the turning points of quadratics, by completing the square.")],
    p("You need Lesson 19 (expanding, factorising and, for Extended, completing the square), Lesson 22 (solving quadratic equations) and Lesson 27 (graphs of functions). You should also know:") +
    ul(["that the y-intercept is found by putting x = 0, and the x-intercepts (roots) by putting y = 0",
        "the shapes of the graphs drawn in Lesson 27"]))

intro = card(h2("Introduction") +
    p("In Lesson 27 you drew graphs accurately, point by point, from a table of values. A <strong>sketch</strong> is different: it is a quick freehand drawing that shows the <strong>shape</strong> and <strong>position</strong> of a graph, without a scale or a ruler. A sketch is useful for picturing a problem, checking that an answer is sensible, and seeing how many solutions an equation has.") +
    p("A sketch is never just a shape: it is judged on its <strong>key information</strong>. A good sketch shows where the graph crosses the axes, the turning points, any line of symmetry and, for reciprocal and exponential graphs, the asymptotes.") +
    p("In this lesson you will recognise the main families of graphs from their equations, sketch straight lines and quadratics (finding turning points by completing the square), and, for Extended, sketch cubic, reciprocal and exponential graphs with their asymptotes."))

s1 = card(h2("1. What a Sketch Must Show, and Straight Lines") +
    p("A sketch of a graph must:") +
    ul(["show the <strong>intercepts</strong> with the axes (put x = 0 for the y-intercept and y = 0 for the x-intercepts), labelled with their values;",
        "show any other <strong>important points</strong>, such as the turning point of a quadratic (Extended);",
        "show the correct <strong>general shape and position</strong>, and any <strong>asymptotes</strong> as dashed lines with their equations (Extended)."]) +
    p("First recognise the family from the equation (Figure 28.1). The highest power of x decides the shape: no power higher than 1 gives a straight line, x² a parabola, x³ a cubic; x in the denominator gives a reciprocal graph; x in the power gives an exponential graph.") +
    fig("fig28-1-shapes.png", 1, "The six shapes to recognise: linear, quadratic (positive and negative x²), cubic, reciprocal and exponential.",
        "Six small sketches. Linear y = 2x + 1: a straight line sloping up. Quadratic y = x squared minus 2: a U shape. Quadratic y = 4 minus x squared: an upside-down U shape. Cubic y = x cubed minus 3x: rises, falls, then rises again, crossing the x-axis three times. Reciprocal y = 2/x: two separate branches in the first and third quadrants. Exponential y = 2 to the power x: close to the x-axis on the left, rising more and more steeply on the right.", 720) +
    p("A linear function such as y = 3x − 6 or 2x + 3y = 12 is a straight line, so two points are enough: find the two intercepts. If the line passes through the origin, both intercepts are (0, 0), so use another point, such as x = 1.") +
    worked(1, p("Sketch the graph of 2x + 3y = 12, showing the coordinates of the points where it crosses the axes. Write down its gradient."),
           p("Put x = 0: 3y = 12, y = 4, so the y-intercept is <strong>(0, 4)</strong>.") +
           p("Put y = 0: 2x = 12, x = 6, so the x-intercept is <strong>(6, 0)</strong>.") +
           p("Sketch a straight line through (0, 4) and (6, 0), sloping down from left to right, with both points labelled. Rearranging, y = 4 − (2/3)x, so the gradient is <strong>−2/3</strong>.") +
           p("Check: from (0, 4) to (6, 0) the line goes down 4 and across 6, a gradient of −4/6 = −2/3 ✓.", "color:#4A5568;")) +
    note("Take care", "Label intercepts with coordinates or values, not just with dots. An unlabelled sketch of the right shape earns few marks."))

s2 = card(h2("2. Sketching Quadratics") +
    p("For y = ax² + bx + c:") +
    ul(["<strong>Shape:</strong> a &gt; 0 gives a U shape (minimum); a &lt; 0 gives a ∩ shape (maximum).",
        "<strong>y-intercept:</strong> put x = 0, giving (0, c).",
        "<strong>Roots:</strong> solve ax² + bx + c = 0 (factorise, or use the formula). Two, one or no roots mean the curve crosses the x-axis twice, touches it once, or misses it.",
        "<strong>Line of symmetry:</strong> a vertical line halfway between the roots.",
        "<strong>Turning point (Extended):</strong> complete the square. If y = (x − p)² + q, the turning point is (p, q): (x − p)² is never negative and is 0 when x = p, so the least value of y is q."]) +
    formula("y = a(x − p)² + q &nbsp;&rArr;&nbsp; turning point (p, q), line of symmetry x = p",
            "a &gt; 0: minimum point &nbsp;&middot;&nbsp; a &lt; 0: maximum point") +
    fig("fig28-2-quadratic-sketches.png", 2, "Sketches of a U-shaped and a ∩-shaped quadratic, with the roots, y-intercept, turning point and line of symmetry labelled.",
        "Left: U-shaped parabola y = x squared minus 2x minus 3 = (x minus 1) squared minus 4, crossing the x-axis at (-1, 0) and (3, 0), the y-axis at (0, -3), with minimum (1, -4) on the dashed line x = 1. Right: upside-down parabola y = minus x squared plus 4x minus 3 = minus (x minus 2) squared plus 1, crossing the x-axis at (1, 0) and (3, 0), the y-axis at (0, -3), with maximum (2, 1) on the dashed line x = 2.", 760) +
    worked(2, p("Sketch the graph of y = x² − 2x − 3. Show the coordinates of the points where it meets the axes and of its turning point."),
           p("<strong>Shape:</strong> the x² term is positive, so U-shaped.") +
           p("<strong>y-intercept:</strong> x = 0 gives y = −3, so <strong>(0, −3)</strong>.") +
           p("<strong>Roots:</strong> x² − 2x − 3 = 0 &rArr; (x + 1)(x − 3) = 0 &rArr; x = −1 or 3, so <strong>(−1, 0) and (3, 0)</strong>.") +
           p("<strong>Turning point:</strong> the line of symmetry is halfway between the roots, x = (−1 + 3) ÷ 2 = 1. When x = 1, y = 1 − 2 − 3 = −4. By completing the square: x² − 2x − 3 = (x − 1)² − 1 − 3 = (x − 1)² − 4. The minimum point is <strong>(1, −4)</strong>.") +
           p("Sketch a smooth U shape through these four points (Figure 28.2, left).") +
           p("Check: the y-intercept (0, −3) and its mirror image (2, −3) are both on the curve: 4 − 4 − 3 = −3 ✓.", "color:#4A5568;")) +
    worked(3, p("(a) Sketch the graph of y = −x² + 4x − 3, showing its roots, its y-intercept and its maximum point.") +
              p("(b) The graph of y = x² + bx + c crosses the x-axis at (−1, 0) and (5, 0). Find b and c, and write down the equation of the line of symmetry."),
           p("(a) The x² term is negative, so ∩-shaped. y-intercept <strong>(0, −3)</strong>. Roots: −x² + 4x − 3 = 0 &rArr; x² − 4x + 3 = 0 &rArr; (x − 1)(x − 3) = 0, so <strong>(1, 0) and (3, 0)</strong>. Completing the square: −x² + 4x − 3 = −(x² − 4x) − 3 = −[(x − 2)² − 4] − 3 = −(x − 2)² + 1. Maximum point <strong>(2, 1)</strong> (Figure 28.2, right).") +
           p("(b) The roots −1 and 5 mean y = (x + 1)(x − 5) = x² − 4x − 5, so <strong>b = −4 and c = −5</strong>. The line of symmetry is halfway between the roots: <strong>x = 2</strong>.") +
           p("Check (a): x = 2 gives −4 + 8 − 3 = 1 ✓. Check (b): (−1)² − 4(−1) − 5 = 0 ✓ and 25 − 20 − 5 = 0 ✓.", "color:#4A5568;")) +
    worked(4, p("(a) Write x² + 6x + 11 in the form (x + p)² + q. Hence sketch y = x² + 6x + 11, and explain why the equation x² + 6x + 11 = 0 has no solutions.") +
              p("(b) Write 2x² − 8x + 5 in the form a(x − p)² + q and write down the coordinates of the turning point of y = 2x² − 8x + 5."),
           p("(a) Half of 6 is 3: x² + 6x + 11 = (x + 3)² − 9 + 11 = <strong>(x + 3)² + 2</strong>. Minimum point <strong>(−3, 2)</strong>; y-intercept (0, 11). The lowest point is 2 units <strong>above</strong> the x-axis, so the U shape never meets the x-axis: x² + 6x + 11 = 0 has <strong>no real solutions</strong>.") +
           p("(b) Take out the factor 2 first: 2x² − 8x + 5 = 2(x² − 4x) + 5 = 2[(x − 2)² − 4] + 5 = <strong>2(x − 2)² − 3</strong>. Turning point <strong>(2, −3)</strong>, a minimum.") +
           p("Check: expanding, (x + 3)² + 2 = x² + 6x + 9 + 2 ✓ and 2(x − 2)² − 3 = 2x² − 8x + 8 − 3 ✓.", "color:#4A5568;")) +
    note("Take care", "In (x − p)² + q the turning point is (p, q), so the sign of p changes: (x + 3)² + 2 has its turning point at x = <strong>−3</strong>. When the x² coefficient is not 1, take it out as a factor before completing the square."))

s3 = card(h2("3. Sketching Cubics (Extended)") +
    p("For a cubic with a <strong>positive</strong> x³ term, the graph starts at the bottom left and ends at the top right; with a <strong>negative</strong> x³ term it starts top left and ends bottom right.") +
    ul(["<strong>y = ax³ + bx² + cx</strong> has no constant term, so it passes through the origin. Take out the common factor x and factorise the quadratic to find all the roots.",
        "<strong>y = ax³ + b</strong> is the graph of y = ax³ moved up or down by b. It crosses the y-axis at (0, b), crosses the x-axis once, and flattens out as it passes through (0, b)."]) +
    fig("fig28-3-cubic-sketches.png", 3, "Sketches of y = x³ − x² − 6x, with three roots, and y = 2x³ − 16, with one root.",
        "Left: cubic y = x cubed minus x squared minus 6x = x(x minus 3)(x plus 2), rising from bottom left, crossing the x-axis at -2, through a maximum, down through the origin to a minimum, then up through 3. Right: cubic y = 2x cubed minus 16, rising from bottom left, flattening out at (0, -16) on the y-axis, then rising steeply through (2, 0).", 760) +
    worked(5, p("Sketch the graphs of (a) y = x³ − x² − 6x and (b) y = 2x³ − 16, showing where each crosses the axes."),
           p("(a) Factorise: x³ − x² − 6x = x(x² − x − 6) = <strong>x(x − 3)(x + 2)</strong>. Roots <strong>x = −2, 0 and 3</strong>; y-intercept (0, 0). The x³ term is positive: up from the bottom left through −2, over a maximum, down through O, through a minimum, then up through 3 (Figure 28.3, left).") +
           p("(b) x = 0 gives y = <strong>−16</strong>. y = 0 gives 2x³ = 16, x³ = 8, <strong>x = 2</strong>. Shape of y = x³ moved down 16 (Figure 28.3, right).") +
           p("Check (a): x = 1 gives 1 − 1 − 6 = −6 &lt; 0, so the curve is below the x-axis between 0 and 3 ✓.", "color:#4A5568;")) +
    note("Take care", "Do not divide the equation by x to &ldquo;simplify&rdquo; it: you would lose the root x = 0. Always take x out as a <strong>factor</strong>."))

s4 = card(h2("4. Reciprocal and Exponential Graphs (Extended)") +
    p("An <strong>asymptote</strong> is a line that a graph gets closer and closer to without ever meeting it. Draw asymptotes as dashed lines and label them with their equations.") +
    table(["Function", "Asymptotes", "Key points"], [
        ["y = a/x + b", "vertical x = 0; horizontal y = b", "no y-intercept; x-intercept where a/x = −b"],
        ["y = ar<sup>x</sup> + b", "horizontal y = b only", "y-intercept (0, a + b), since r<sup>0</sup> = 1"]]) +
    p("For y = ar<sup>x</sup> + b with a &gt; 0: if r &gt; 1 the graph rises (exponential growth) and approaches y = b on the <strong>left</strong>; if 0 &lt; r &lt; 1 it falls (exponential decay) and approaches y = b on the <strong>right</strong>.") +
    fig("fig28-4-asymptotes.png", 4, "A reciprocal graph with asymptotes x = 0 and y = −2, and an exponential decay graph with asymptote y = −1.",
        "Left: y = 6/x minus 2, two branches, with the y-axis and the dashed line y = -2 as asymptotes; the right-hand branch crosses the x-axis at (3, 0). Right: y = 5 times 0.5 to the power x minus 1, a decreasing curve crossing the y-axis at (0, 4) and the x-axis at (2.32, 0), approaching the dashed line y = -1 on the right.", 760) +
    worked(6, p("Sketch the graph of y = 6/x − 2. Show its asymptotes and the coordinates of any point where it crosses an axis."),
           p("<strong>Asymptotes:</strong> 6/x is undefined at x = 0, so x = 0 (the y-axis) is a vertical asymptote. As x gets very large, 6/x gets close to 0, so y gets close to −2: <strong>y = −2</strong> is a horizontal asymptote.") +
           p("<strong>Intercepts:</strong> no y-intercept. y = 0 gives 6/x = 2, so x = 3: <strong>(3, 0)</strong>.") +
           p("Sketch the shape of y = 6/x moved down 2: branches in the top right and bottom left of the asymptotes (Figure 28.4, left).") +
           p("Check: x = 1 gives y = 4 (above the asymptote) and x = −1 gives y = −8 (below it) ✓.", "color:#4A5568;")) +
    worked(7, p("(a) Sketch y = 5 × 0.5<sup>x</sup> − 1, showing the asymptote and the y-intercept. Find where the graph crosses the x-axis, correct to 3 significant figures.") +
              p("(b) Write down the y-intercept, the equation of the asymptote and the x-intercept of y = 3 × 2<sup>x</sup> − 6."),
           p("(a) x = 0: y = 5 × 1 − 1 = 4, so <strong>(0, 4)</strong>. As x increases, 0.5<sup>x</sup> → 0, so y → −1: asymptote <strong>y = −1</strong>. Since 0.5 &lt; 1, the curve falls (decay). y = 0 gives 0.5<sup>x</sup> = 0.2, i.e. 2<sup>x</sup> = 5; by trial, 2<sup>2.32</sup> = 4.99 and 2<sup>2.33</sup> = 5.03, so <strong>x = 2.32</strong> (Figure 28.4, right).") +
           p("(b) y-intercept: 3 × 1 − 6 = <strong>−3</strong>, i.e. (0, −3). Asymptote <strong>y = −6</strong>. x-intercept: 3 × 2<sup>x</sup> = 6, 2<sup>x</sup> = 2, <strong>x = 1</strong>. The curve rises from just above y = −6 on the left, through (0, −3) and (1, 0).") +
           p("Check (a): 5 × 0.5<sup>2.32</sup> − 1 = 0.00 to 2 decimal places ✓.", "color:#4A5568;")) +
    note("Take care", "The horizontal asymptote of y = ar<sup>x</sup> + b is y = b, <strong>not</strong> the x-axis, and the y-intercept is a + b, not a. Never let your sketch cross or touch an asymptote."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;y = (x − 3)² + 2 has its turning point at (−3, 2).&rdquo;",
     "(x − 3)² is smallest (zero) when x = <strong>+3</strong>, so the turning point is <strong>(3, 2)</strong>. The x-coordinate has the opposite sign to the number inside the bracket."),
    ("&ldquo;The graph of y = 2<sup>x</sup> + 3 will eventually cross the line y = 3 if I draw it far enough to the left.&rdquo;",
     "2<sup>x</sup> is always positive, so y is always <strong>greater than 3</strong>. The line y = 3 is an asymptote: the curve gets closer and closer to it but never meets it.")])

apps = applications([
    ("Engineering design", "Engineers sketch the parabola of a bridge arch or a satellite dish from its equation, marking its highest or lowest point and where it meets the ground."),
    ("Economics", "A sketch of profit against price is often a ∩-shaped quadratic: completing the square gives the price that makes the most profit."),
    ("Science", "Cooling drinks and radioactive materials follow exponential decay towards an asymptote: the room temperature or zero activity."),
    ("Sharing a fixed amount", "If 60 litres is shared between n people, each gets 60/n litres: a reciprocal graph that falls towards, but never reaches, zero.")])

summ = summary([
    "A sketch shows shape and position, with intercepts, turning points and asymptotes labelled; it needs no scale.",
    "Straight line ax + by = c: find both intercepts (x = 0 and y = 0).",
    "Quadratic: U shape if the x² term is positive, ∩ if negative; y-intercept (0, c); roots from factorising or the formula; line of symmetry halfway between the roots.",
    "Extended: y = a(x − p)² + q has turning point (p, q); find it by completing the square.",
    "Extended: cubic y = ax³ + bx² + cx passes through O (factorise to find the roots); y = ax³ + b crosses the y-axis at (0, b).",
    "Extended: y = a/x + b has asymptotes x = 0 and y = b; y = ar<sup>x</sup> + b has asymptote y = b and y-intercept (0, a + b)."])

prac = practice([
    (p("Sketch the graph of 3x + 2y = 12. Show the coordinates of the points where it crosses the axes, and write down its gradient."),
     "Intercepts <strong>(4, 0)</strong> and <strong>(0, 6)</strong>; a straight line sloping down; y = 6 − (3/2)x, so gradient <strong>−3/2</strong>"),
    (p("Sketch the graph of y = x² − 6x + 5. Show its roots, its y-intercept and its line of symmetry, and (Extended) the coordinates of its turning point."),
     "U shape; roots <strong>x = 1 and x = 5</strong>; y-intercept <strong>(0, 5)</strong>; line of symmetry <strong>x = 3</strong>; y = (x − 3)² − 4, so minimum point <strong>(3, −4)</strong>"),
    (p("(a) Write x² + 4x + 9 in the form (x + p)² + q.") +
     p("(b) Write down the coordinates of the turning point of y = x² + 4x + 9, and state whether it is a maximum or a minimum.") +
     p("(c) Explain how your answers show that x² + 4x + 9 = 0 has no real solutions."),
     "(a) <strong>(x + 2)² + 5</strong> &nbsp;(b) <strong>(−2, 5)</strong>, a <strong>minimum</strong> &nbsp;(c) the least value of y is 5, which is above 0, so the curve never meets the x-axis"),
    (p("(a) Expand and simplify x(x − 2)(x + 3).") +
     p("(b) Sketch the graph of y = x(x − 2)(x + 3), showing the coordinates of the points where it meets the axes."),
     "(a) <strong>x³ + x² − 6x</strong> &nbsp;(b) positive cubic (bottom left to top right) through <strong>(−3, 0), (0, 0) and (2, 0)</strong>, with a maximum between −3 and 0 and a minimum between 0 and 2"),
    (p("For each graph, write down the equations of its asymptotes and the coordinates of the points where it crosses the axes, then sketch it.") +
     p("(a) y = 3/x − 1 &nbsp;&nbsp;(b) y = 2 × 3<sup>x</sup> − 6"),
     "(a) asymptotes <strong>x = 0 and y = −1</strong>; crosses the x-axis at <strong>(3, 0)</strong>; no y-intercept &nbsp;(b) asymptote <strong>y = −6</strong>; y-intercept <strong>(0, −4)</strong>; x-intercept <strong>(1, 0)</strong> (2 × 3<sup>x</sup> = 6, 3<sup>x</sup> = 3); the curve rises from just above y = −6")])

book = bookrefs([{'section': 'Section 7.4 <em>Plotting curves</em>: the shapes of quadratic, cubic, reciprocal and exponential graphs', 'pages': '246&ndash;253', 'examples': 'Examples on pages 246 and 247'},
                 {'section': 'Section 7.3 <em>The form y = mx + c</em>: gradients and intercepts of straight lines', 'pages': '243&ndash;245', 'examples': 'Examples on pages 243, 244 and 245'},
                 {'section': 'Section 2.10 <em>Quadratic equations</em>: factorising and completing the square', 'pages': '87&ndash;92'}])
res = resources(book, "C2.11 / E2.11", "19 (Core) and 41 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 29: Differentiation",
                     "You will differentiate powers of x to find the gradient of a curve at any point, and use it to find and classify turning points.")]
HTML = lesson(N, "Sketching Curves", "Topic 2: Algebra and Graphs &middot; Lesson 28", parts)
