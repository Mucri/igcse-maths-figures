import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 37
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 37.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="3.7", name="Perpendicular lines", page="44 (Extended)",
    core=[],
    ext=[("Find the gradient and equation of a straight line perpendicular to a given line.",
          "Examples include: find the gradient of a line perpendicular to 2y = 3x + 1; find the equation of the perpendicular bisector of the line joining the points (–3, 8) and (9, –2).")],
    extra_note="C3.7 is Extended content only.")],
    p("You need Lesson 33 (gradient), Lesson 34 (midpoint), Lesson 35 (equation from a point and a gradient) and Lesson 36 (parallel lines). You should be able to:") +
    ul(["find the reciprocal of a fraction, e.g. the reciprocal of 3/2 is 2/3 (Lesson 1)",
        "clear fractions from an equation such as y = 6/5 x − 3/5 by multiplying every term by 5"]))

intro = card(h2("Introduction") +
    p("Walls meet floors at right angles, streets in many cities cross at right angles, and the corner of every page is a right angle. Two lines that meet at 90° are <strong>perpendicular</strong>. On a coordinate grid there is a neat link between their gradients: turning a line through 90° turns its gradient into the <strong>negative reciprocal</strong>.") +
    p("In this lesson you will find the gradient of a line perpendicular to a given line, find the equation of a perpendicular line through a point, find the equation of a <strong>perpendicular bisector</strong>, and use perpendicular gradients to show that angles are right angles. This is the last lesson of Topic 3."))

s1 = card(h2("1. Perpendicular Gradients") +
    p("Figure 37.1 shows why. The blue line goes 1 across and 2 up (gradient 2). Turning its gradient triangle through 90° gives a triangle that goes 2 across and 1 <strong>down</strong>, gradient −½. The two gradients multiply to −1.") +
    fig("fig37-1-perpendicular.png", 1, "y = 2x + 1 and y = −½x + 6 cross at right angles at (2, 5). Their gradient triangles are the same triangle turned through 90°.",
        "Grid from -1 to 6 across and -1 to 7 up, drawn to equal scales. A blue line y = 2x + 1 with a dashed gradient triangle 1 across, 2 up. An orange line y = -1/2 x + 6 with a dashed gradient triangle 2 across, 1 down. The lines cross at the red point (2, 5) with a right-angle marker.", 600) +
    formula("If two lines are perpendicular, m₁ × m₂ = −1, so m₂ = −1 ÷ m₁", "Perpendicular gradient = negative reciprocal: flip the fraction and change the sign.") +
    table(["Gradient of line", "2", "−3", "⅔", "−¼", "1"],
          [["Perpendicular gradient", "−½", "⅓", "−3/2", "4", "−1"]]) +
    worked(1, p("Find the gradient of a line perpendicular to (a) y = −4x + 7 &nbsp;(b) 2y = 3x + 1."),
           p("(a) Gradient −4. Negative reciprocal: −1 ÷ (−4) = <strong>¼</strong>.") +
           p("(b) Rearrange: y = 3/2 x + ½, gradient 3/2. Negative reciprocal: <strong>−2/3</strong>.") +
           p("Check: −4 × ¼ = −1 ✓ and 3/2 × (−2/3) = −1 ✓.", "color:#4A5568;")) +
    note("Take care", "You must do <strong>both</strong> steps: flip and change sign. The perpendicular to gradient 2 is −½, not ½ (that only flips) and not −2 (that only changes sign)."))

s2 = card(h2("2. The Equation of a Perpendicular Line") +
    ul(["Find the gradient m of the given line.",
        "The perpendicular gradient is −1/m.",
        "Substitute the given point into y = (−1/m)x + c to find c."]) +
    worked(2, p("Find the equation of the line perpendicular to y = 2x + 1 that passes through (4, 3). Give your answer in the form ax + by = c."),
           p("Gradient of the given line 2, so the perpendicular gradient is −½.") +
           p("y = −½x + c. Substitute (4, 3): 3 = −2 + c, so c = 5. y = −½x + 5.") +
           p("Multiply by 2: 2y = −x + 10, so <strong>x + 2y = 10</strong>.") +
           p("Check: 4 + 2 × 3 = 10 ✓, and 2 × (−½) = −1 ✓.", "color:#4A5568;")) +
    worked(3, p("Show that the lines y = 3x − 2 and x + 3y = 12 are perpendicular."),
           p("Second line: 3y = −x + 12, so y = −⅓x + 4, gradient −⅓.") +
           p("3 × (−⅓) = −1, so the lines <strong>are perpendicular</strong>.") +
           p("Check: −⅓ is the negative reciprocal of 3 ✓.", "color:#4A5568;")) +
    note("Take care", "Perpendicular lines only look perpendicular on a graph if both axes have the same scale. Trust the gradients, not the picture."))

s3 = card(h2("3. The Perpendicular Bisector") +
    p("The <strong>perpendicular bisector</strong> of a line segment AB cuts it in half at right angles. So it passes through the <strong>midpoint</strong> of AB and its gradient is the <strong>negative reciprocal</strong> of the gradient of AB. Every point on it is the same distance from A as from B.") +
    fig("fig37-2-perpendicular-bisector.png", 2, "The perpendicular bisector of AB passes through the midpoint M(3, 3) at right angles to AB.",
        "Grid from -4 to 10 across and -3 to 10 up. A blue segment joins A(-3, 8) to B(9, -2). Its midpoint M(3, 3) is marked in red. An orange line, the perpendicular bisector, passes through M at right angles to AB.", 620) +
    worked(4, p("Find the equation of the perpendicular bisector of the line joining the points (−3, 8) and (9, −2)."),
           p("<strong>Midpoint:</strong> ((−3 + 9) ÷ 2, (8 + (−2)) ÷ 2) = (3, 3).") +
           p("<strong>Gradient of AB:</strong> (−2 − 8) ÷ (9 − (−3)) = −10 ÷ 12 = −5/6.") +
           p("<strong>Perpendicular gradient:</strong> 6/5.") +
           p("<strong>Equation:</strong> y = 6/5 x + c through (3, 3): 3 = 18/5 + c, so c = −3/5. y = 6/5 x − 3/5.") +
           p("Multiply by 5: 5y = 6x − 3, or <strong>6x − 5y = 3</strong>.") +
           p("Check: the midpoint gives 6 × 3 − 5 × 3 = 3 ✓; and 6/5 × (−5/6) = −1 ✓.", "color:#4A5568;")) +
    note("Take care", "A perpendicular bisector goes through the <strong>midpoint</strong>, not through A or B. Using an end point gives a perpendicular line in the wrong place."))

s4 = card(h2("4. Showing Right Angles") +
    p("To show that an angle in a shape is 90°, show that the gradients of the two sides that meet there multiply to −1. This is how you prove a triangle is right-angled, or a quadrilateral is a rectangle or a square.") +
    fig("fig37-3-right-angle.png", 3, "AB has gradient ½ and BC has gradient −2, so angle ABC is a right angle.",
        "Grid from 0 to 6 across and 0 to 9 up, drawn to equal scales. A green triangle with vertices A(1, 2), B(5, 4) and C(3, 8) and a right-angle marker at B.", 520) +
    worked(5, p("A(1, 2), B(5, 4) and C(3, 8) are the vertices of a triangle.") +
              p("(a) Show that angle ABC = 90°. &nbsp;(b) Find the area of triangle ABC."),
           p("(a) Gradient AB = (4 − 2) ÷ (5 − 1) = ½. Gradient BC = (8 − 4) ÷ (3 − 5) = −2. ½ × (−2) = −1, so AB is perpendicular to BC and <strong>angle ABC = 90°</strong>.") +
           p("(b) AB = √(4² + 2²) = √20 and BC = √(2² + 4²) = √20. Area = ½ × √20 × √20 = ½ × 20 = <strong>10 square units</strong>.") +
           p("Check: since AB = BC as well, the triangle is right-angled and isosceles ✓.", "color:#4A5568;")) +
    worked(6, p("P is the point (8, 0). Find the coordinates of the point Q on the line y = 2x − 1 that is closest to P."),
           p("The shortest route from P meets the line at right angles. Line through P with gradient −½: 0 = −4 + c, so y = −½x + 4.") +
           p("Where the lines meet: 2x − 1 = −½x + 4, so 2.5x = 5, x = 2, y = 3. <strong>Q(2, 3)</strong>.") +
           p("Check: gradient PQ = (3 − 0) ÷ (2 − 8) = −½, and −½ × 2 = −1 ✓.", "color:#4A5568;")) +
    note("Take care", "If one line is horizontal (gradient 0), the perpendicular line is vertical, x = k. The rule m₁ × m₂ = −1 does not apply because a vertical line has no gradient."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A line perpendicular to y = 2x + 1 has gradient −2.&rdquo;",
     "The perpendicular gradient is the <strong>negative reciprocal</strong>: −1 ÷ 2 = <strong>−½</strong>. Check: 2 × (−½) = −1."),
    ("&ldquo;The perpendicular bisector of AB passes through A.&rdquo;",
     "It passes through the <strong>midpoint</strong> of AB, at right angles to AB.")])

apps = applications([
    ("Town planning", "Grid street plans use perpendicular roads; planners check right angles from the gradients on a map."),
    ("Fair boundaries", "The perpendicular bisector between two towns marks every point equally far from both, e.g. for school catchment areas."),
    ("Shortest distance", "The shortest path from a point to a road or pipe meets it at right angles, as in Worked Example 6."),
    ("Mobile networks", "Coverage regions between two masts are bounded by perpendicular bisectors, so each phone uses its nearest mast.")])

summ = summary([
    "Perpendicular lines meet at 90°; their gradients multiply to −1: m₁ × m₂ = −1.",
    "Perpendicular gradient = negative reciprocal of m: flip and change the sign, e.g. 3/2 → −2/3.",
    "Rearrange to y = mx + c before reading the gradient, e.g. 2y = 3x + 1 has gradient 3/2.",
    "Perpendicular line through a point: use −1/m, then substitute the point to find c.",
    "Perpendicular bisector of AB: through the midpoint of AB, gradient −1/(gradient of AB).",
    "Show a right angle by showing the gradients of the two sides multiply to −1."])

terms = key_terms(3, [
    ["Cartesian plane", "The grid formed by the x-axis and y-axis, crossing at the origin O(0, 0)"],
    ["Coordinates", "An ordered pair (x, y) giving a point&rsquo;s position: across first, then up or down"],
    ["Quadrant", "One of the four regions into which the axes divide the plane"],
    ["Linear equation", "An equation whose graph is a straight line, e.g. y = 2x − 3 or 3x + 2y = 5"],
    ["Gradient", "The steepness of a line: change in y ÷ change in x; m in y = mx + c"],
    ["y-intercept", "Where a line crosses the y-axis; c in y = mx + c"],
    ["Line segment", "The part of a line between two end points"],
    ["Midpoint", "The point halfway along a line segment: ((x₁ + x₂) ÷ 2, (y₁ + y₂) ÷ 2)"],
    ["Collinear", "Lying on the same straight line"],
    ["Parallel lines", "Lines in the same direction that never meet; they have equal gradients"],
    ["Perpendicular lines", "Lines that meet at right angles; their gradients multiply to −1"],
    ["Perpendicular bisector", "The line through the midpoint of a segment at right angles to it"]])

prac = practice([
    (p("Write down the gradient of a line perpendicular to (a) y = 4x − 3 &nbsp;(b) y = −⅔x + 1 &nbsp;(c) 3x + 5y = 2."),
     "(a) <strong>−¼</strong> &nbsp;(b) <strong>3/2</strong> &nbsp;(c) y = −3/5 x + 2/5, so <strong>5/3</strong>"),
    (p("Find the equation of the line perpendicular to y = 3x + 2 that passes through (6, 1)."),
     "Gradient −⅓; 1 = −2 + c, c = 3: <strong>y = −⅓x + 3</strong> (or x + 3y = 9)"),
    (p("Show that the lines y = 2x + 5 and x + 2y = 6 are perpendicular."),
     "x + 2y = 6 gives y = −½x + 3, gradient −½; 2 × (−½) = −1 ✓"),
    (p("A is the point (2, 1) and B is the point (6, 9). Find the equation of the perpendicular bisector of AB. Give your answer in the form ax + by = c."),
     "Midpoint (4, 5); gradient AB = 8 ÷ 4 = 2, perpendicular −½; 5 = −2 + c, c = 7; y = −½x + 7: <strong>x + 2y = 14</strong>"),
    (p("A(−1, 3), B(3, 5) and C(5, 1) are three vertices of the square ABCD.") +
     p("(a) Show that AB is perpendicular to BC. &nbsp;(b) Find the area of the square. &nbsp;(c) Find the coordinates of D."),
     "(a) gradient AB = 2 ÷ 4 = ½, gradient BC = −4 ÷ 2 = −2, ½ × (−2) = −1 ✓ &nbsp;(b) AB² = 4² + 2² = 20, area <strong>20 square units</strong> &nbsp;(c) D = A + (C − B) = <strong>(1, −1)</strong>")])

book = bookrefs([{'section': 'Section 7.3 <em>The form y = mx + c</em> (gradients of lines)', 'pages': '243&ndash;245', 'examples': 'Worked examples on pages 243&ndash;245'},
                 {'section': 'Section 4.1 <em>Fundamental results</em> (perpendicular lines and right angles)', 'pages': '137&ndash;140'}])
res = resources(book, "E3.7", "44 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Lesson 38: Geometrical Terms",
                     "This lesson ends Topic 3: Coordinate Geometry, and the Topic 3 quiz comes before Lesson 38. Topic 4 begins with the vocabulary of geometry: points, lines, angles, triangles, quadrilaterals, polygons, circles, nets and solids.")]
HTML = lesson(N, "Perpendicular Lines", "Topic 3: Coordinate Geometry &middot; Lesson 37", parts)
