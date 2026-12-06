import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 29
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 29.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.12", name="Differentiation", page="41 (Extended)",
    core=[],
    ext=[("Estimate gradients of curves by drawing tangents.", ""),
         ("Use the derivatives of functions of the form axⁿ, where a is a rational constant and n is a positive integer or zero, and simple sums of not more than three of these.",
          "dy/dx notation will be expected."),
         ("Apply differentiation to gradients and stationary points (turning points).", ""),
         ("Discriminate between maxima and minima by any method.",
          "Maximum and minimum points may be identified by: an accurate sketch; use of the second differential; inspecting the gradient either side of a turning point. Candidates are not expected to identify points of inflection.")],
    extra_note="C2.12 is Extended content only.")],
    p("You need Lesson 26 (the gradient of a tangent on a travel graph), Lesson 27 (drawing graphs of functions) and Lesson 28 (sketching curves and turning points). You should also know how to:") +
    ul(["find the gradient of a straight line as vertical change ÷ horizontal change",
        "expand brackets, e.g. (2x + 1)(x − 3) = 2x² − 5x − 3 (Lesson 19)",
        "solve linear and quadratic equations (Lesson 22)"]))

intro = card(h2("Introduction") +
    p("A straight line has the same gradient everywhere, but a curve does not: the curve y = x² is flat at the origin and gets steeper and steeper as x increases. The gradient of a curve at a point is the gradient of the <strong>tangent</strong> at that point, the straight line that just touches the curve there.") +
    p("Drawing a tangent by eye only gives an estimate. <strong>Differentiation</strong> gives the exact gradient at every point at once. When you differentiate a function you find a new function, the <strong>gradient function</strong> or <strong>derivative</strong>, which tells you the gradient of the curve for any value of x.") +
    p("In this lesson you will estimate gradients with tangents, differentiate functions made of terms like axⁿ, use the derivative to find gradients and <strong>stationary points</strong>, and decide whether a stationary point is a maximum or a minimum. These are the tools engineers and economists use to find the largest profit or the smallest amount of material."))

s1 = card(h2("1. Gradients of Curves and Tangents") +
    p("To estimate the gradient of a curve at a point P, draw the tangent at P with a ruler. It should touch the curve at P without crossing it there. Then choose two points on the tangent that are far apart and easy to read, and work out vertical change ÷ horizontal change.") +
    fig("fig29-1-tangent.png", 1, "The tangent to y = x² at P(2, 4) passes through (1, 0) and (3, 8), so the gradient of the curve at P is 8 ÷ 2 = 4.",
        "Graph of the curve y = x squared for x from -2.5 to 3.5. An orange straight line touches the curve at P(2, 4). It passes through (1, 0) and (3, 8). Dashed green lines show a gradient triangle: across 2 and up 8, so the gradient is 4.", 720) +
    worked(1, p("(a) The tangent to a curve at the point P passes through the points (1, 2) and (3, 5). Estimate the gradient of the curve at P.") +
              p("(b) Use Figure 29.1 to find the gradient of the curve y = x² at the point (2, 4)."),
           p("(a) Gradient = (5 − 2) ÷ (3 − 1) = 3 ÷ 2 = <strong>3/2</strong> (or 1.5).") +
           p("(b) The tangent passes through (1, 0) and (3, 8). Gradient = (8 − 0) ÷ (3 − 1) = 8 ÷ 2 = <strong>4</strong>.") +
           p("Check: the curve is rising at P, so the gradient must be positive ✓.", "color:#4A5568;")) +
    h3("The gradient function") +
    p("If you draw tangents to y = x² at several points, the gradients follow a pattern:") +
    table(["x", "−2", "−1", "0", "1", "2", "3"],
          [["Gradient of y = x²", "−4", "−2", "0", "2", "4", "6"]]) +
    p("Each gradient is <strong>2x</strong>. So the gradient function of y = x² is 2x. There are three ways to write it, and all three mean the same thing. For y = x³:") +
    formula("dy/dx = 3x² &nbsp;&nbsp;&nbsp; y′ = 3x² &nbsp;&nbsp;&nbsp; d/dx(x³) = 3x²",
            "dy/dx is read &ldquo;dee y by dee x&rdquo;. Cambridge expects the dy/dx notation in your answers.") +
    p("Substitute a value of x into the derivative to find the gradient of the curve at that point. For y = x², the derivative is 2x, so at x = 5 the gradient is 2 × 5 = <strong>10</strong>. You could check this by drawing the tangent at x = 5.") +
    note("Take care", "A tangent drawn by eye gives an <strong>estimate</strong>, so a range of answers is accepted. Make your tangent long and pick two points on it that are far apart: a small error in reading the graph then has less effect on the gradient."))

s2 = card(h2("2. Differentiating axⁿ") +
    p("For any term axⁿ, where a is a constant and n is a positive integer or zero, multiply by the power and then reduce the power by 1:") +
    formula("If y = axⁿ, then dy/dx = naxⁿ⁻¹",
            "Differentiate a sum term by term. A constant term (n = 0) differentiates to 0; the term ax differentiates to a.") +
    table(["y", "dy/dx", "Reason"], [
        ["x³", "3x²", "power 3 comes down, new power 2"],
        ["3x²", "6x", "2 × 3x¹ = 6x"],
        ["5x", "5", "1 × 5x⁰ = 5 (x⁰ = 1)"],
        ["7", "0", "a constant: the graph y = 7 is horizontal, so its gradient is 0"],
        ["x³/6", "x²/2", "3 × (1/6)x² = (1/2)x²; a can be a fraction"],
        ["−2x³ + 5x", "−6x² + 5", "differentiate each term"]]) +
    worked(2, p("Find dy/dx for each of the following.") +
              p("(a) y = 4x³ &nbsp;&nbsp; (b) y = 2x⁴ − 3x² + 1 &nbsp;&nbsp; (c) y = −x⁵ + 7x &nbsp;&nbsp; (d) y = (2x + 1)(x − 3)"),
           p("(a) dy/dx = 3 × 4x² = <strong>12x²</strong>.") +
           p("(b) dy/dx = 4 × 2x³ − 2 × 3x + 0 = <strong>8x³ − 6x</strong>.") +
           p("(c) dy/dx = <strong>−5x⁴ + 7</strong>.") +
           p("(d) Expand first: y = 2x² − 6x + x − 3 = 2x² − 5x − 3. So dy/dx = <strong>4x − 5</strong>.") +
           p("Check (d): differentiating each bracket separately would give 2 × 1 = 2, which is wrong. Always expand a product before you differentiate.", "color:#4A5568;")) +
    worked(3, p("(a) Find the gradient of the curve y = x³ − 3x² at the point (1, −2).") +
              p("(b) The curve y = x² − 6x + 1 has gradient 4 at the point P. Find the coordinates of P."),
           p("(a) dy/dx = 3x² − 6x. At x = 1: 3(1)² − 6(1) = <strong>−3</strong>.") +
           p("(b) dy/dx = 2x − 6. Set 2x − 6 = 4, so 2x = 10 and x = 5. Then y = 5² − 6(5) + 1 = −4. <strong>P is (5, −4)</strong>.") +
           p("Check (b): the gradient at x = 5 is 2(5) − 6 = 4 ✓.", "color:#4A5568;")) +
    note("Take care", "To find a <strong>gradient</strong>, substitute x into dy/dx. To find a <strong>y-coordinate</strong>, substitute x into the equation of the curve, y = &hellip;. Mixing these up is the most common error in differentiation questions."))

s3 = card(h2("3. Stationary Points") +
    p("At a <strong>stationary point</strong> the gradient of the curve is zero: the tangent is horizontal. On the curves you meet in this course, stationary points are <strong>turning points</strong>: a <strong>maximum</strong> (top of a hill) or a <strong>minimum</strong> (bottom of a valley).") +
    formula("At a stationary point, dy/dx = 0",
            "Solve dy/dx = 0 to find x, then substitute into y = &hellip; to find y.") +
    fig("fig29-2-turning-points.png", 2, "The curve y = x³ − 3x² has a maximum at (0, 0) and a minimum at (2, −4). The tangents there are horizontal.",
        "Graph of y = x cubed minus 3x squared for x from -1.2 to 3.3. The curve rises to a maximum at (0, 0), falls to a minimum at (2, -4), then rises again, crossing the x-axis at 3. Horizontal orange tangents are drawn at both turning points. Labels show gradient positive before 0, negative between 0 and 2, positive after 2.", 720) +
    worked(4, p("Find the coordinates of the stationary point on the curve y = x² − 4x + 3."),
           p("dy/dx = 2x − 4. At a stationary point 2x − 4 = 0, so x = 2.") +
           p("y = 2² − 4(2) + 3 = −1. The stationary point is <strong>(2, −1)</strong>.") +
           p("Check: completing the square, y = (x − 2)² − 1, which has its turning point at (2, −1) ✓ (Lesson 28).", "color:#4A5568;")) +
    worked(5, p("Find the coordinates of the two stationary points on the curve y = x³ − 3x²."),
           p("dy/dx = 3x² − 6x. Set 3x² − 6x = 0 and factorise: 3x(x − 2) = 0, so x = 0 or x = 2.") +
           p("When x = 0, y = 0 − 0 = 0. When x = 2, y = 8 − 12 = −4.") +
           p("The stationary points are <strong>(0, 0)</strong> and <strong>(2, −4)</strong> (Figure 29.2).") +
           p("Check: do not divide 3x² − 6x = 0 by x, or you lose the solution x = 0.", "color:#4A5568;")) +
    note("Take care", "dy/dx = 0 gives only the x-coordinates. A question asking for the <strong>coordinates</strong> of a stationary point needs both x and y."))

s4 = card(h2("4. Maximum or Minimum?") +
    p("The syllabus accepts any correct method. There are three.") +
    ul(["<strong>An accurate sketch.</strong> If you know the shape of the curve (Lesson 28), you can see which turning point is the top and which is the bottom.",
        "<strong>The gradient either side.</strong> Work out dy/dx a little to the left and a little to the right of the stationary point. If the gradient goes + then 0 then −, it is a <strong>maximum</strong>; if it goes − then 0 then +, it is a <strong>minimum</strong> (Figure 29.3).",
        "<strong>The second derivative.</strong> Differentiate dy/dx again to get d²y/dx². At the stationary point, if d²y/dx² &lt; 0 it is a <strong>maximum</strong>; if d²y/dx² &gt; 0 it is a <strong>minimum</strong>."]) +
    fig("fig29-3-max-min-gradients.png", 3, "Either side of a maximum the gradient changes from positive to negative; either side of a minimum it changes from negative to positive.",
        "Two sketches. Left: a hill-shaped curve with three short tangents; the left one slopes up (+), the top one is horizontal (0) and the right one slopes down (-). Right: a valley-shaped curve; the left tangent slopes down (-), the bottom one is horizontal (0) and the right one slopes up (+).", 680) +
    worked(6, p("The curve y = x³ − 3x² has stationary points at (0, 0) and (2, −4). Determine whether each one is a maximum or a minimum. Show your working."),
           p("<strong>Second derivative method.</strong> dy/dx = 3x² − 6x, so d²y/dx² = 6x − 6.") +
           p("At x = 0: d²y/dx² = −6 &lt; 0, so (0, 0) is a <strong>maximum</strong>.") +
           p("At x = 2: d²y/dx² = 6 &gt; 0, so (2, −4) is a <strong>minimum</strong>.") +
           p("<strong>Gradient either side (check).</strong> At x = −1, dy/dx = 9; at x = 1, dy/dx = −3; at x = 3, dy/dx = 9. So + 0 − around x = 0 (maximum) and − 0 + around x = 2 (minimum) ✓.", "color:#4A5568;")) +
    worked(7, p("A farmer has 60 m of fencing. She makes a rectangular pen against a long wall, so the fence is needed on three sides only. The two sides at right angles to the wall are each x m long.") +
              p("(a) Show that the area of the pen is A = 60x − 2x² square metres.") +
              p("(b) Use differentiation to find the maximum area, and show that it is a maximum."),
           p("(a) The side parallel to the wall is 60 − 2x m, so A = x(60 − 2x) = <strong>60x − 2x²</strong>.") +
           p("(b) dA/dx = 60 − 4x. Set 60 − 4x = 0, so x = 15. Then A = 60(15) − 2(15)² = 900 − 450 = <strong>450 m²</strong>.") +
           p("d²A/dx² = −4 &lt; 0, so this is a <strong>maximum</strong>. The pen is 15 m by 30 m.") +
           p("Check: x = 14 gives A = 448 and x = 16 gives A = 448, both less than 450 ✓.", "color:#4A5568;")) +
    note("Take care", "&ldquo;Show that it is a maximum&rdquo; needs a reason: state the value of d²y/dx² and its sign, or give the gradient on each side. Writing just &ldquo;maximum&rdquo; earns no credit for the method."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;If y = 3x² + 7, then dy/dx = 6x + 7.&rdquo;",
     "A constant term differentiates to <strong>0</strong>, because y = 7 is a horizontal line with gradient 0. So dy/dx = <strong>6x</strong>."),
    ("&ldquo;At a stationary point, d²y/dx² &gt; 0 means a maximum, because the number is positive.&rdquo;",
     "d²y/dx² &gt; 0 means the gradient is <strong>increasing</strong> (− then 0 then +), which is a <strong>minimum</strong>. d²y/dx² &lt; 0 means a maximum.")])

apps = applications([
    ("Business", "A company models its profit as a function of the price it charges. Setting the derivative equal to zero finds the price that gives the maximum profit."),
    ("Motion", "The gradient of a distance&ndash;time graph is the speed. Differentiating a formula for distance gives a formula for speed at any instant."),
    ("Packaging", "Manufacturers use stationary points to choose the dimensions of a can or box that holds a fixed volume with the least material."),
    ("Medicine", "Doctors model the concentration of a drug in the blood over time; the maximum point shows when the dose has its strongest effect.")])

summ = summary([
    "The gradient of a curve at a point is the gradient of the tangent there; a tangent drawn by eye gives an estimate.",
    "The derivative (gradient function) gives the exact gradient: notation dy/dx, y′ or d/dx( ).",
    "<strong>If y = axⁿ, then dy/dx = naxⁿ⁻¹</strong>. A constant differentiates to 0; differentiate a sum term by term; expand brackets first.",
    "Substitute x into dy/dx for the gradient; substitute x into y = &hellip; for the y-coordinate.",
    "At a stationary (turning) point dy/dx = 0.",
    "Maximum: gradient + 0 −, or d²y/dx² &lt; 0. Minimum: gradient − 0 +, or d²y/dx² &gt; 0."])

prac = practice([
    (p("Find dy/dx when") +
     p("(a) y = 5x³ − 4x² + 7 &nbsp;&nbsp; (b) y = (x + 4)(2x − 1)"),
     "(a) <strong>15x² − 8x</strong> &nbsp;(b) y = 2x² + 7x − 4, so dy/dx = <strong>4x + 7</strong>"),
    (p("(a) The tangent to a curve at the point Q passes through (−1, 6) and (3, −2). Estimate the gradient of the curve at Q.") +
     p("(b) Work out the gradient of the curve y = x³ − 2x at the point where x = 2."),
     "(a) (−2 − 6) ÷ (3 − (−1)) = −8 ÷ 4 = <strong>−2</strong> &nbsp;(b) dy/dx = 3x² − 2 = 3(4) − 2 = <strong>10</strong>"),
    (p("A curve has equation y = 2x² − 12x + 5.") +
     p("(a) Find the coordinates of the point on the curve where the gradient is 4.") +
     p("(b) Find the coordinates of the stationary point and state whether it is a maximum or a minimum. Give a reason."),
     "dy/dx = 4x − 12. (a) 4x − 12 = 4 gives x = 4, y = 32 − 48 + 5 = −11: <strong>(4, −11)</strong> &nbsp;(b) 4x − 12 = 0 gives x = 3, y = 18 − 36 + 5 = −13: <strong>(3, −13)</strong>, a <strong>minimum</strong> because d²y/dx² = 4 &gt; 0"),
    (p("A curve has equation y = x³ − 12x + 5.") +
     p("Find the coordinates of the two turning points and determine whether each is a maximum or a minimum. Show all your working."),
     "dy/dx = 3x² − 12 = 0, so x² = 4 and x = ±2. d²y/dx² = 6x. At x = −2: y = −8 + 24 + 5 = 21 and d²y/dx² = −12 &lt; 0: <strong>(−2, 21) maximum</strong>. At x = 2: y = 8 − 24 + 5 = −11 and d²y/dx² = 12 &gt; 0: <strong>(2, −11) minimum</strong>"),
    (p("An open box is made from a square sheet of card of side 24 cm. A square of side x cm is cut from each corner and the sides are folded up.") +
     p("(a) Show that the volume of the box is V = 4x³ − 96x² + 576x cm³.") +
     p("(b) Find the value of x that gives the maximum volume, and work out this maximum volume.") +
     p("(c) Show that your answer gives a maximum."),
     "(a) The base is (24 − 2x) by (24 − 2x) and the height is x, so V = x(24 − 2x)² = x(576 − 96x + 4x²) = 4x³ − 96x² + 576x &nbsp;(b) dV/dx = 12x² − 192x + 576 = 12(x − 4)(x − 12) = 0, so x = 4 or 12; x = 12 gives no box (24 − 2x = 0), so <strong>x = 4</strong> and V = 4 × 16² = <strong>1024 cm³</strong> &nbsp;(c) d²V/dx² = 24x − 192 = −96 &lt; 0 at x = 4, so it is a maximum")])

book = bookrefs([{'section': 'Section 7.9 <em>Differentiation</em>: gradients of curves, the derivative of axⁿ, stationary points, maxima and minima', 'pages': '266&ndash;271', 'examples': 'Examples on pages 266, 268, 269 and 270', 'exercise': 'Chapter 7 Exercise 16 (page 266), Exercise 17 (page 268), Exercise 18 (page 269) and Exercise 19 (page 271)'}])
res = resources(book, "E2.12", "41 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 30: Functions",
                     "You will use function notation, find the domain and range of a function, and find inverse and composite functions. It is the last lesson of Topic 2.")]
HTML = lesson(N, "Differentiation", "Topic 2: Algebra and Graphs &middot; Lesson 29", parts)
