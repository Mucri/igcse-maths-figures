import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 33
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 33.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="3.3", name="Gradient of linear graphs", page="20 (Core) and 43 (Extended)",
    core=[("Find the gradient of a straight line.", "From a grid only.")],
    ext=[("Calculate the gradient of a straight line from the coordinates of two points on it.", "")],
    extra_note="Statement 1 is the same for Core and Extended, but Core candidates find gradients from a grid only. Section 3 is Extended.")],
    p("You need Lesson 31 (coordinates) and Lesson 32 (drawing straight lines and the meaning of m in y = mx + c). You should be able to:") +
    ul(["subtract negative numbers, e.g. −3 − 6 = −9 and 4 − (−2) = 6",
        "simplify a fraction, including a negative one, e.g. −9/6 = −3/2"]))

intro = card(h2("Introduction") +
    p("Road signs warn drivers of steep hills with a number such as 1 : 10 or 10%, meaning the road rises 1 metre for every 10 metres along. Wheelchair ramps must not be too steep, and roofs must be steep enough for rain to run off. In each case what matters is how much the height changes for each unit you move across.") +
    p("In mathematics this measure of steepness is the <strong>gradient</strong> of a line. In Lesson 32 you used the gradient m to draw a line. In this lesson you will find the gradient of a line drawn on a grid, calculate it from the coordinates of two points, and use gradients to solve problems."))

s1 = card(h2("1. What the Gradient Measures") +
    formula("gradient = change in y ÷ change in x = rise ÷ run", "Move from one point on the line to another: how far up (rise) for how far across (run).") +
    p("The sign of the gradient tells you the direction of the line, reading from <strong>left to right</strong>:") +
    ul(["<strong>positive</strong> gradient: the line goes uphill;",
        "<strong>negative</strong> gradient: the line goes downhill;",
        "<strong>zero</strong> gradient: the line is horizontal (rise = 0), e.g. y = 3;",
        "a vertical line, e.g. x = 2, has run = 0, so its gradient is <strong>undefined</strong> (you cannot divide by 0)."]) +
    p("The size of the gradient tells you how steep the line is: a gradient of 4 is steeper than a gradient of 1, and a gradient of −4 is steeper than −1.") +
    fig("fig33-1-types-of-gradient.png", 1, "Reading left to right: uphill is positive, downhill is negative, horizontal is zero, vertical is undefined.",
        "Four small grids. Top left: a blue line going up from left to right, labelled positive gradient. Top right: an orange line going down, negative gradient. Bottom left: a green horizontal line, zero gradient. Bottom right: a red vertical line, undefined gradient.", 640) +
    note("Take care", "Always read a line from left to right. A line that goes down as you move right has a negative gradient however you drew it."))

s2 = card(h2("2. Finding the Gradient from a Grid") +
    ul(["Choose two points on the line where it crosses grid lines exactly, as far apart as possible.",
        "Draw a right-angled <strong>gradient triangle</strong> between them: across, then up or down.",
        "Read the rise and the run <strong>using the scales on the axes</strong>, not by counting squares.",
        "Gradient = rise ÷ run, with a minus sign if the line goes downhill."]) +
    fig("fig33-2-gradient-triangle.png", 2, "The scales differ: 1 square across is 1 unit, but 1 square up is 5 units. Rise 24 ÷ run 6 = 4.",
        "Grid with x from 0 to 10 and y from 0 to 50 in steps of 5. A blue line passes through the red points (2, 14) and (8, 38). A green dashed gradient triangle shows run = 8 - 2 = 6 and rise = 38 - 14 = 24.", 620) +
    worked(1, p("Find the gradient of the line in Figure 33.2."),
           p("Two points on the line: (2, 14) and (8, 38).") +
           p("Rise = 38 − 14 = 24. Run = 8 − 2 = 6.") +
           p("Gradient = 24 ÷ 6 = <strong>4</strong>. The line goes uphill, so the gradient is positive.") +
           p("Check: counting squares would give 24/5 ÷ 6 ≈ 0.8, which is wrong because one square up is 5 units. Always use the axis values.", "color:#4A5568;")) +
    worked(2, p("A line passes through the grid points (0, 5) and (4, −1). Find its gradient."),
           p("Moving from (0, 5) to (4, −1): run = 4 right, and the line goes <strong>down</strong> 6.") +
           p("Gradient = −6 ÷ 4 = <strong>−3/2</strong> (or −1.5).") +
           p("Check: the line goes downhill from left to right, so a negative gradient is right ✓.", "color:#4A5568;")) +
    note("Take care", "Give the gradient as a fraction in its simplest form or as an exact decimal: −6/4 = −3/2 = −1.5. Do not leave it as 6/4 and lose the sign."))

s3 = card(h2("3. Gradient from Two Points (Extended)") +
    p("You do not need a drawing. For the points (x₁, y₁) and (x₂, y₂):") +
    formula("gradient m = (y₂ − y₁) ÷ (x₂ − x₁)", "Subtract in the same order on the top and the bottom.") +
    fig("fig33-3-two-points.png", 3, "From A(−2, 6) to B(4, −3): change in y = −9, change in x = 6, so the gradient is −9/6 = −3/2.",
        "Grid from -4 to 5 across and -3 to 6 up. An orange line passes through A(-2, 6) and B(4, -3). Green dashed lines show the vertical change -3 - 6 = -9 and the horizontal change 4 - (-2) = 6.", 620) +
    worked(3, p("Calculate the gradient of the line through A(−2, 6) and B(4, −3)."),
           p("m = (−3 − 6) ÷ (4 − (−2)) = −9 ÷ 6 = <strong>−3/2</strong>.") +
           p("Check, subtracting the other way: (6 − (−3)) ÷ (−2 − 4) = 9 ÷ (−6) = −3/2 ✓. The order does not matter as long as it is the same on top and bottom.", "color:#4A5568;")) +
    worked(4, p("The line through P(3, k) and Q(7, 1) has gradient −2. Find k."),
           p("(1 − k) ÷ (7 − 3) = −2, so 1 − k = −8, and <strong>k = 9</strong>.") +
           p("Check: (1 − 9) ÷ 4 = −8 ÷ 4 = −2 ✓.", "color:#4A5568;")) +
    note("Take care", "Do not mix the order: (y₂ − y₁) ÷ (x₁ − x₂) gives the wrong sign. And it is change in y on <strong>top</strong>, change in x on the bottom."))

s4 = card(h2("4. Using Gradients") +
    p("<strong>Points on the same line.</strong> Three points A, B and C lie on one straight line (they are <strong>collinear</strong>) if the gradient of AB equals the gradient of BC.") +
    p("<strong>Gradient as a rate.</strong> On a real-life graph the gradient is a rate of change, with units: (units of y) per (unit of x). On a distance&ndash;time graph it is the speed (Lesson 26); on a cost&ndash;quantity graph it is the cost per item.") +
    worked(5, p("Show that the points A(1, 3), B(3, 7) and C(6, 13) lie on a straight line."),
           p("Gradient AB = (7 − 3) ÷ (3 − 1) = 4 ÷ 2 = 2.") +
           p("Gradient BC = (13 − 7) ÷ (6 − 3) = 6 ÷ 3 = 2.") +
           p("The gradients are equal and B is on both segments, so <strong>A, B and C are collinear</strong>.") +
           p("Check: the line is y = 2x + 1, and 2 × 6 + 1 = 13 ✓.", "color:#4A5568;")) +
    worked(6, p("A tank is being filled. After 2 minutes it holds 50 litres and after 8 minutes it holds 170 litres. The graph of volume against time is a straight line. Find its gradient and say what it means."),
           p("Gradient = (170 − 50) ÷ (8 − 2) = 120 ÷ 6 = <strong>20</strong>.") +
           p("The tank fills at <strong>20 litres per minute</strong>.") +
           p("Check: 50 + 6 × 20 = 170 ✓.", "color:#4A5568;")) +
    note("Take care", "In a context, always give the units of the gradient, e.g. litres per minute or $ per kg, and say what it represents."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Gradient = change in x ÷ change in y.&rdquo;",
     "Gradient = <strong>change in y ÷ change in x</strong>: rise over run. The vertical change goes on top."),
    ("&ldquo;Count the squares in the gradient triangle to find the rise and the run.&rdquo;",
     "Counting squares only works when both axes have the same scale. Always use the <strong>axis values</strong> to find the rise and the run.")])

apps = applications([
    ("Roads and railways", "Signs give the gradient of steep hills as a ratio or a percentage, e.g. 1 : 10 or 10%, so drivers can prepare."),
    ("Accessible buildings", "Building rules limit the gradient of wheelchair ramps, often to about 1 : 12, so they are safe to use."),
    ("Roofs and drainage", "Roofs and drainage pipes need a minimum gradient so that water flows away."),
    ("Rates of change", "On any straight-line graph in science or business, the gradient gives the rate: speed, flow rate or cost per item.")])

summ = summary([
    "Gradient = change in y ÷ change in x (rise ÷ run), reading the line from left to right.",
    "Uphill: positive. Downhill: negative. Horizontal: zero. Vertical: undefined.",
    "From a grid: draw a large gradient triangle between exact grid points and use the axis scales.",
    "From two points (Extended): m = (y₂ − y₁) ÷ (x₂ − x₁), subtracting in the same order on top and bottom.",
    "Equal gradients for AB and BC mean A, B and C are collinear.",
    "In a context the gradient is a rate of change, with units."])

prac = practice([
    (p("A straight line passes through the grid points (1, 2) and (4, 5). Find its gradient."),
     "Rise 5 − 2 = 3, run 4 − 1 = 3: gradient <strong>1</strong>"),
    (p("A line crosses the y-axis at (0, −2) and passes through (3, 4).") +
     p("(a) Find the gradient of the line. &nbsp;(b) Write down the equation of the line in the form y = mx + c."),
     "(a) (4 − (−2)) ÷ 3 = 6 ÷ 3 = <strong>2</strong> &nbsp;(b) <strong>y = 2x − 2</strong>"),
    (p("Calculate the gradient of the line joining P(−3, 5) and Q(5, 1)."),
     "(1 − 5) ÷ (5 − (−3)) = −4 ÷ 8 = <strong>−½</strong>"),
    (p("The line through A(2, k) and B(5, 11) has gradient 3. Find the value of k."),
     "(11 − k) ÷ 3 = 3, so 11 − k = 9, <strong>k = 2</strong>"),
    (p("A(−1, 4), B(2, 1) and C(6, −3) are three points.") +
     p("(a) Show that A, B and C lie on a straight line. &nbsp;(b) D is the point (10, d) on the same line. Find d."),
     "(a) gradient AB = (1 − 4) ÷ 3 = −1; gradient BC = (−3 − 1) ÷ 4 = −1; equal, so collinear &nbsp;(b) from C, 4 across means 4 down: <strong>d = −7</strong>")])

book = bookrefs([{'section': 'Section 7.2 <em>Gradients</em>', 'pages': '241&ndash;242', 'examples': 'Worked example on page 241', 'exercise': 'Section 7.2, Exercise 2 (page 242)'}])
res = resources(book, "C3.3 / E3.3", "20 (Core) and 43 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 34: Length and Midpoint",
                     "You will calculate the length of a line segment from the coordinates of its ends using Pythagoras&rsquo; theorem, and find the coordinates of its midpoint.")]
HTML = lesson(N, "Gradient of Linear Graphs", "Topic 3: Coordinate Geometry &middot; Lesson 33", parts)
