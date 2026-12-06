import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 36
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 36.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="3.6", name="Parallel lines", page="20 (Core) and 44 (Extended)",
    core=[("Find the gradient and equation of a straight line parallel to a given line.",
           "e.g. find the equation of the line parallel to y = 4x – 1 that passes through (1, –3).")],
    ext=[],
    extra_note="E3.6 has the same wording as C3.6. Section 3 uses lines in the form ax + by = c, which only Extended questions give.")],
    p("You need Lesson 33 (gradient) and Lesson 35 (finding the equation of a line from a gradient and a point). You should be able to:") +
    ul(["read the gradient from y = mx + c, and rearrange 6x − 2y = 7 into that form",
        "substitute a point into y = mx + c to find c"]))

intro = card(h2("Introduction") +
    p("Railway tracks, the lines on a writing pad and the lanes of a running track never meet, however far they go. Lines like these are <strong>parallel</strong>: they point in exactly the same direction. On a coordinate grid, &ldquo;the same direction&rdquo; means &ldquo;the same steepness&rdquo;, so parallel lines have the same gradient.") +
    p("In this lesson you will recognise parallel lines from their equations, find the equation of a line parallel to a given line through a given point, and use parallel lines to solve problems about shapes such as parallelograms."))

s1 = card(h2("1. Parallel Lines Have Equal Gradients") +
    formula("Parallel lines have equal gradients: m₁ = m₂") +
    p("In y = mx + c, changing c slides the line up or down without changing its direction. So y = 2x + 2, y = 2x and y = 2x − 3 are all parallel (Figure 36.1). Lines with different gradients are not parallel and will cross somewhere.") +
    fig("fig36-1-family.png", 1, "Three lines with gradient 2. They have different y-intercepts but never meet.",
        "Grid from -4 to 4 across and -5 to 6 up. Three parallel lines: blue y = 2x + 2, green y = 2x and orange y = 2x - 3, each with its y-intercept marked.", 620) +
    worked(1, p("Which of these lines are parallel to y = 3x + 1?") +
              p("A: y = 1 − 3x &nbsp;&nbsp; B: 2y = 6x − 5 &nbsp;&nbsp; C: y = 3 + x/3 &nbsp;&nbsp; D: y − 3x = 8"),
           p("Write each as y = mx + c and read the gradient:") +
           p("A: y = −3x + 1, m = −3. &nbsp;B: y = 3x − 2.5, m = 3. &nbsp;C: y = ⅓x + 3, m = ⅓. &nbsp;D: y = 3x + 8, m = 3.") +
           p("<strong>B and D</strong> have gradient 3, so they are parallel to y = 3x + 1.") +
           p("Check: A has gradient −3, the right size but the wrong sign, so it slopes the other way ✗.", "color:#4A5568;")) +
    note("Take care", "y = 1 − 3x is <strong>not</strong> parallel to y = 3x + 1. The sign is part of the gradient: −3 means downhill, 3 means uphill."))

s2 = card(h2("2. The Equation of a Parallel Line Through a Point") +
    ul(["Find the gradient of the given line (rearrange it to y = mx + c if necessary).",
        "The new line has the <strong>same gradient</strong>: y = mx + c.",
        "Substitute the given point to find c, then write the equation."]) +
    fig("fig36-2-parallel-through-point.png", 2, "The line parallel to y = 4x − 1 through (1, −3) is y = 4x − 7.",
        "Grid from -2 to 3 across and -8 to 6 up. A blue line y = 4x - 1 and a parallel orange line y = 4x - 7 that passes through the red point (1, -3) and crosses the y-axis at (0, -7).", 600) +
    worked(2, p("Find the equation of the line parallel to y = 4x − 1 that passes through (1, −3)."),
           p("Parallel, so the gradient is 4: y = 4x + c.") +
           p("Substitute (1, −3): −3 = 4 × 1 + c, so c = −7.") +
           p("<strong>y = 4x − 7</strong>.") +
           p("Check: 4 × 1 − 7 = −3 ✓, and the gradient 4 matches the given line ✓.", "color:#4A5568;")) +
    worked(3, p("Find the equation of the line parallel to y = 2x − 1 that passes through (3, 8)."),
           p("Gradient 2: y = 2x + c. Substitute (3, 8): 8 = 6 + c, so c = 2.") +
           p("<strong>y = 2x + 2</strong>.") +
           p("Check: 2 × 3 + 2 = 8 ✓. If the point had been (3, 5), you would get c = −1 and the same line y = 2x − 1, because (3, 5) is already on it.", "color:#4A5568;")) +
    note("Take care", "Keep the gradient and change only c. A common slip is to keep c from the old line and change m."))

s3 = card(h2("3. Lines in the Form ax + by = c") +
    p("Extended questions often give lines as ax + by = c. Rearrange to y = mx + c to read the gradient. Two useful facts:") +
    ul(["Lines ax + by = c and ax + by = d (same a and b, different constant) are always parallel.",
        "So a line parallel to 2x + 3y = 6 can be written 2x + 3y = k: substitute the point to find k."]) +
    worked(4, p("Find the equation of the line parallel to 2x + 3y = 6 through the point (3, 4). Give your answer in the form ax + by = c."),
           p("<strong>Method 1.</strong> 3y = −2x + 6, so y = −⅔x + 2 and m = −⅔. New line y = −⅔x + c: 4 = −2 + c, c = 6. y = −⅔x + 6; multiply by 3: 3y = −2x + 18, so <strong>2x + 3y = 18</strong>.") +
           p("<strong>Method 2.</strong> The line is 2x + 3y = k. Substitute (3, 4): k = 6 + 12 = 18. <strong>2x + 3y = 18</strong>.") +
           p("Check: both methods agree ✓.", "color:#4A5568;")) +
    note("Take care", "In 6x − 2y = 7, moving 6x gives −2y = −6x + 7. Divide <strong>every</strong> term by −2: y = 3x − 3.5. Forgetting the negative sign flips the gradient."))

s4 = card(h2("4. Problems with Parallel Lines") +
    p("A <strong>parallelogram</strong> has two pairs of parallel sides, so opposite sides have equal gradients. To find a missing vertex, use the same step: in parallelogram ABCD, the move from B to C equals the move from A to D.") +
    fig("fig36-3-parallelogram.png", 3, "ABCD is a parallelogram: AB and DC have gradient ½; AD and BC have gradient 3.",
        "Grid from -1 to 6 across and 0 to 7 up. A blue parallelogram with vertices A(0, 1), B(4, 3), C(5, 6) and the red vertex D. Labels show gradient one half on the long sides and gradient 3 on the short sides.", 620) +
    worked(5, p("A(0, 1), B(4, 3) and C(5, 6) are three vertices of the parallelogram ABCD.") +
              p("(a) Find the coordinates of D. &nbsp;(b) Show that AB is parallel to DC."),
           p("(a) From B to C: 1 right, 3 up. From A, go 1 right and 3 up: <strong>D(1, 4)</strong>.") +
           p("(b) Gradient AB = (3 − 1) ÷ (4 − 0) = ½. Gradient DC = (6 − 4) ÷ (5 − 1) = ½. Equal gradients, so <strong>AB is parallel to DC</strong>.") +
           p("Check: gradient AD = 3 ÷ 1 = 3 and gradient BC = 3 ÷ 1 = 3, so the other pair is parallel too ✓.", "color:#4A5568;")) +
    worked(6, p("The line through (1, k) and (3, 7) is parallel to y = 2x + 5. Find k."),
           p("Gradient must be 2: (7 − k) ÷ (3 − 1) = 2, so 7 − k = 4 and <strong>k = 3</strong>.") +
           p("Check: (7 − 3) ÷ 2 = 2 ✓.", "color:#4A5568;")) +
    note("Take care", "Equal gradients show two lines are parallel. If they also share a point, they are the same line, not two parallel lines."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;y = 3x + 1 and y = 1 − 3x are parallel because they both contain 3x and 1.&rdquo;",
     "y = 1 − 3x has gradient <strong>−3</strong>. Parallel lines need exactly the same gradient, including the sign."),
    ("&ldquo;To find a parallel line through a point, change the gradient and keep c.&rdquo;",
     "Keep the <strong>gradient</strong> (that is what makes the lines parallel) and find a new <strong>c</strong> by substituting the point.")])

apps = applications([
    ("Road and rail design", "Lanes, tracks and parking bays are laid out on parallel lines so they stay the same distance apart."),
    ("Architecture", "Floors, beams and window frames are drawn parallel in plans; equal gradients in the drawing guarantee this."),
    ("Comparing rates", "Two phone tariffs with the same rate per minute give parallel cost lines: one is always cheaper by the difference in fixed charge."),
    ("Computer graphics", "Programs test whether edges are parallel by comparing gradients, for example when snapping shapes to a grid.")])

summ = summary([
    "Parallel lines have equal gradients; they differ only in their y-intercept.",
    "Rearrange each equation to y = mx + c to compare gradients, keeping the sign.",
    "Line parallel to y = mx + c through (x₁, y₁): keep m, substitute the point to find the new c.",
    "Lines ax + by = c and ax + by = k are parallel; substitute the point to find k.",
    "Opposite sides of a parallelogram are parallel: equal gradients, and equal steps between vertices.",
    "Equal gradient and a shared point means the same line."])

prac = practice([
    (p("Write down the gradient of any line parallel to y = 5 − 2x."),
     "<strong>−2</strong>"),
    (p("Find the equation of the line parallel to y = 2x − 1 that passes through the point (3, 8)."),
     "8 = 6 + c, c = 2: <strong>y = 2x + 2</strong>"),
    (p("Which two of these lines are parallel?") +
     p("A: y = ½x + 3 &nbsp;&nbsp; B: 2y − x = 8 &nbsp;&nbsp; C: y = 2x + 1 &nbsp;&nbsp; D: x + 2y = 4"),
     "<strong>A and B</strong>: B is y = ½x + 4, gradient ½ (D has gradient −½, C has gradient 2)"),
    (p("Find the equation of the line parallel to 3x + 4y = 12 that passes through (4, −1). Give your answer in the form ax + by = c."),
     "3x + 4y = k; k = 12 − 4 = 8: <strong>3x + 4y = 8</strong>"),
    (p("Line L passes through (−2, 1) and (2, 9). Line M is parallel to L and passes through (0, −3).") +
     p("(a) Find the equation of line M. &nbsp;(b) Find the coordinates of the point where M crosses the x-axis. &nbsp;(c) Show that (5, 7) lies on M."),
     "(a) gradient of L = 8 ÷ 4 = 2: <strong>y = 2x − 3</strong> &nbsp;(b) 0 = 2x − 3: <strong>(1.5, 0)</strong> &nbsp;(c) 2 × 5 − 3 = 7 ✓")])

book = bookrefs([{'section': 'Section 7.3 <em>The form y = mx + c</em> (gradients and parallel lines)', 'pages': '243&ndash;245', 'examples': 'Worked examples on pages 243&ndash;245', 'exercise': 'Section 7.3, Exercise 6 (page 245)'}])
res = resources(book, "C3.6 / E3.6", "20 (Core) and 44 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 37: Perpendicular Lines",
                     "You will find the gradient of a line perpendicular to a given line, and the equation of a perpendicular bisector. This is the last lesson of Topic 3.")]
HTML = lesson(N, "Parallel Lines", "Topic 3: Coordinate Geometry &middot; Lesson 36", parts)
