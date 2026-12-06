import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 57
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 57.%d" % k, cap, alt, width)
cv = colvec

obj = objectives([dict(
    code="7.1", name="Transformations", page="28 (Core) and 53 (Extended)",
    core=[("Recognise, describe and draw reflections of a shape in a vertical or horizontal line.", "Questions will not involve combinations of transformations. A ruler must be used for all straight edges."),
          ("Recognise, describe and draw rotations about the origin, vertices or midpoints of edges of the shape, through multiples of 90°.", ""),
          ("Recognise, describe and draw enlargements from a centre by a scale factor.", "Positive and fractional scale factors only."),
          ("Recognise, describe and draw translations by a column vector.", "")],
    ext=[("Reflection in any straight line; rotation about any centre through multiples of 90°.", "Questions may involve combinations of transformations."),
         ("Enlargement by a negative scale factor.", "Positive, fractional and negative scale factors may be used.")])],
    p("You need Lesson 31 (coordinates), Lesson 32 (straight-line graphs such as x = 2, y = −1 and y = x) and Lesson 41 (similar shapes and scale factors). You should also know:") +
    ul(["the meaning of clockwise and anticlockwise", "how to plot and read coordinates in all four quadrants"]))

intro = card(h2("Introduction") +
    p("A <strong>transformation</strong> moves or changes a shape. The original shape is the <strong>object</strong> and the new shape is the <strong>image</strong>.") +
    p("There are four transformations in the syllabus. Reflections, rotations and translations keep the shape and size the same (the image is <strong>congruent</strong>). Enlargements change the size but keep the shape (the image is <strong>similar</strong>).") +
    table(["Transformation", "To describe it fully, give"],
          [["Reflection", "the equation of the mirror line"],
           ["Rotation", "the centre, the angle and the direction"],
           ["Enlargement", "the centre and the scale factor"],
           ["Translation", "the column vector"]]) +
    note("Take care", "In an exam, &ldquo;describe fully&rdquo; means name <strong>one</strong> single transformation and give every detail in the table. Missing one detail loses a mark."))

s1 = card(h2("1. Reflection") +
    fig("fig57-1-reflections.png", 1, "Left: triangle T reflected in the line x = −1 gives A. Right: triangle P reflected in the line y = x gives B.",
        "Two coordinate grids from −6 to 6. Left: blue triangle T with vertices (1, 1), (4, 1), (1, 3), a red dashed vertical line x = −1 and the orange image A with vertices (−3, 1), (−6, 1), (−3, 3). Right: blue triangle P with vertices (2, −4), (5, −4), (5, −2), a red dashed line y = x and the green image B with vertices (−4, 2), (−4, 5), (−2, 5).", 760) +
    p("Each point of the image is the same distance from the mirror line as the object, on the other side, measured at right angles to the line.") +
    worked(1, p("Reflect triangle T with vertices (1, 1), (4, 1) and (1, 3) in the line x = −1."),
           p("x = −1 is a vertical line. (1, 1) is 2 squares to the right of it, so its image is 2 squares to the left: (−3, 1).") +
           p("(4, 1) is 5 to the right, so its image is (−6, 1). (1, 3) maps to (−3, 3).") +
           p("Image A: <strong>(−3, 1), (−6, 1), (−3, 3)</strong> (Figure 57.1, left).") +
           p("Check: the midpoint of (1, 1) and (−3, 1) is (−1, 1), which lies on the mirror line ✓.", "color:#4A5568;")) +
    worked(2, p("Describe fully the single transformation that maps P onto B in Figure 57.1 (right)."),
           p("P (2, −4) maps to (−4, 2), (5, −4) maps to (−4, 5) and (5, −2) maps to (−2, 5). The coordinates swap: (x, y) → (y, x).") +
           p("<strong>Reflection in the line y = x.</strong>") +
           p("Check: the midpoint of (2, −4) and (−4, 2) is (−1, −1), which is on y = x ✓.", "color:#4A5568;")) +
    note("Useful rules", "Reflection in the x-axis: (x, y) → (x, −y). In the y-axis: (x, y) → (−x, y). In y = x: (x, y) → (y, x). In y = −x: (x, y) → (−y, −x)."))

s2 = card(h2("2. Rotation") +
    fig("fig57-2-rotations.png", 2, "Triangle T rotated 90° clockwise about the origin gives C, and rotated 180° about the origin gives D.",
        "A coordinate grid with blue triangle T at (1, 1), (4, 1), (1, 3). The orange image C at (1, −1), (1, −4), (3, −1) is T turned 90 degrees clockwise about the red dot at the origin. The green image D at (−1, −1), (−4, −1), (−1, −3) is T turned through 180 degrees. Text at the side gives the rules (x, y) to (y, −x) and (x, y) to (−x, −y).", 760) +
    p("A rotation turns a shape about a fixed point, the <strong>centre of rotation</strong>. Give the angle (90°, 180° or 270°) and the direction (clockwise or anticlockwise). A 180° turn needs no direction.") +
    worked(3, p("Rotate T, with vertices (1, 1), (4, 1) and (1, 3), through 90° clockwise about the origin."),
           p("Use tracing paper, or the rule for 90° clockwise about (0, 0): (x, y) → (y, −x).") +
           p("(1, 1) → (1, −1); (4, 1) → (1, −4); (1, 3) → (3, −1).") +
           p("Image C: <strong>(1, −1), (1, −4), (3, −1)</strong> (Figure 57.2).") +
           p("Check: the side from (1, 1) to (4, 1) was horizontal and pointing right; after a quarter turn clockwise it points straight down, from (1, −1) to (1, −4) ✓.", "color:#4A5568;")) +
    p("<strong>Finding the centre (Extended).</strong> If the centre is not given, use tracing paper to try points, or draw the perpendicular bisector of the line joining a point to its image. Do this for two pairs of points: the centre is where the bisectors cross.") +
    note("Useful rules about (0, 0)", "90° anticlockwise (or 270° clockwise): (x, y) → (−y, x). 180°: (x, y) → (−x, −y). 90° clockwise: (x, y) → (y, −x)."))

s3 = card(h2("3. Enlargement") +
    fig("fig57-3-enlargements.png", 3, "Left: S enlarged by scale factor 2, centre (0, 0), gives E. Right: S₂ enlarged by scale factor −½, centre (0, 0), gives F on the other side of the centre.",
        "Two grids. Left: blue triangle S at (1, 1), (3, 1), (1, 2) and orange image E at (2, 2), (6, 2), (2, 4), with grey dashed rays from the origin through matching corners. Right: blue triangle S2 at (2, 2), (4, 2), (2, 4) and a small green image F at (−1, −1), (−2, −1), (−1, −2) on the opposite side of the origin, with grey rays through the origin.", 760) +
    p("An enlargement multiplies every distance from the <strong>centre of enlargement</strong> by the <strong>scale factor</strong> k. Lengths are multiplied by k; angles do not change.") +
    formula("image = centre + k × (object − centre)", "Apply it to the x- and y-coordinates separately.") +
    ul(["k &gt; 1: the image is bigger.", "0 &lt; k &lt; 1 (fractional): the image is smaller, and closer to the centre.",
        "k negative (Extended): the image is on the <strong>opposite side</strong> of the centre and upside down."]) +
    worked(4, p("Enlarge the point (3, 3) by scale factor 2 with centre (1, 2)."),
           p("From the centre to the point: 3 − 1 = 2 across, 3 − 2 = 1 up.") +
           p("Double it: 4 across, 2 up. From the centre: (1 + 4, 2 + 2) = <strong>(5, 4)</strong>.") +
           p("Check: (5, 4) lies on the line from (1, 2) through (3, 3), twice as far from the centre ✓.", "color:#4A5568;")) +
    worked(5, p("Triangle S₂ has vertices (2, 2), (4, 2) and (2, 4). Enlarge it by scale factor −½ with centre (0, 0)."),
           p("Multiply each coordinate by −½: (2, 2) → (−1, −1); (4, 2) → (−2, −1); (2, 4) → (−1, −2).") +
           p("Image F: <strong>(−1, −1), (−2, −1), (−1, −2)</strong> (Figure 57.3, right).") +
           p("Check: the side of length 2 in S₂ has length 1 in F, which is ½ × 2 ✓.", "color:#4A5568;")) +
    note("Finding the centre", "Join each vertex of the object to the matching vertex of the image and extend the lines. They meet at the centre. The scale factor is image length ÷ object length."))

s4 = card(h2("4. Translation and Combined Transformations") +
    fig("fig57-4-translation.png", 4, "Triangle T translated by the column vector with top −5 and bottom 2 gives G.",
        "A coordinate grid with blue triangle T at (1, 1), (4, 1), (1, 3) and green triangle G at (−4, 3), (−1, 3), (−4, 5). A red arrow goes from (1, 1) to (−4, 3). Beside the grid is the column vector with −5 on top and 2 underneath, read as 5 left and 2 up.", 760) +
    p("A translation slides every point the same distance in the same direction. It is described by a <strong>column vector</strong> " + cv("x", "y") + ": the top number is the move right (negative means left), the bottom number is the move up (negative means down).") +
    worked(6, p("Translate T, with vertices (1, 1), (4, 1) and (1, 3), by the vector " + cv("−5", "2") + "."),
           p("Subtract 5 from each x-coordinate and add 2 to each y-coordinate.") +
           p("Image G: <strong>(−4, 3), (−1, 3), (−4, 5)</strong> (Figure 57.4).") +
           p("Check: every vertex has moved by the same vector ✓.", "color:#4A5568;")) +
    p("<strong>Combined transformations (Extended).</strong> Do the first transformation, then apply the second one to the image.") +
    worked(7, p("Reflect the point (3, 2) in the x-axis, then reflect the image in the y-axis. Which single transformation does the same?"),
           p("x-axis: (3, 2) → (3, −2). Then y-axis: (3, −2) → (−3, −2).") +
           p("In general (x, y) → (x, −y) → (−x, −y), which is the rule for a 180° rotation. Single transformation: <strong>rotation through 180° about (0, 0)</strong>.") +
           p("Check: (3, 2) and (−3, −2) have the origin as their midpoint ✓.", "color:#4A5568;")) +
    note("Take care", "In a combination the order can matter. When a question says &ldquo;A followed by B&rdquo;, do A first."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A rotation is described by its angle only.&rdquo;",
     "A full description needs the <strong>centre</strong>, the <strong>angle</strong> and the <strong>direction</strong>. Without the centre, many different rotations fit."),
    ("&ldquo;A scale factor of ½ makes the shape bigger by a half.&rdquo;",
     "A fractional scale factor makes the image <strong>smaller</strong>: each length is multiplied by ½, and the image is half as far from the centre.")])

apps = applications([
    ("Computer graphics and games", "Every move, turn and zoom of a sprite or 3D model is a translation, rotation or enlargement."),
    ("Design and art", "Patterns, logos and tiling use reflections and rotations to create symmetry."),
    ("Maps and photographs", "Scaling a map or zooming a photo is an enlargement from a centre."),
    ("Robotics and engineering", "Robot arms and machine tools are programmed with sequences of rotations and translations.")])

summ = summary([
    "Reflection: give the mirror line. Rotation: centre, angle, direction. Enlargement: centre, scale factor. Translation: column vector.",
    "Reflections, rotations and translations give congruent images; enlargements give similar images.",
    "In a column vector, the top is right (+) or left (−), the bottom is up (+) or down (−).",
    "Scale factor between 0 and 1 makes the image smaller; a negative scale factor puts it on the other side of the centre.",
    "Extended: combinations of transformations, any mirror line, any centre and negative scale factors."])

prac = practice([
    (p("Reflect the point (2, 5) in the line y = 1."),
     "5 is 4 above y = 1, so the image is 4 below: <strong>(2, −3)</strong>"),
    (p("Rotate the point (3, 1) through 90° anticlockwise about the origin."),
     "(x, y) → (−y, x): <strong>(−1, 3)</strong>"),
    (p("Enlarge the point (4, 6) by scale factor ½ with centre (0, 0)."),
     "<strong>(2, 3)</strong>"),
    (p("Translate the point (−2, 3) by the vector " + cv("4", "−5") + "."),
     "(−2 + 4, 3 − 5) = <strong>(2, −2)</strong>"),
    (p("(Extended) Enlarge the point (5, 3) by scale factor −2 with centre (1, 1)."),
     "Centre to point: " + cv("4", "2") + "; × −2 gives " + cv("−8", "−4") + "; image (1 − 8, 1 − 4) = <strong>(−7, −3)</strong>")])

book = bookrefs([{'section': 'Section 8.7 <em>Simple transformations</em>', 'pages': '310&ndash;319', 'examples': 'Worked examples on pages 313, 317 and 318', 'exercise': 'Section 8.7, Exercises 13&ndash;19 (pages 311&ndash;319)'},
                 {'section': 'Section 8.8 <em>Combined transformations</em> (Extended)', 'pages': '320&ndash;323', 'examples': '', 'exercise': 'Section 8.8, Exercises 20 and 21 (page 322)'}])
res = resources(book, "C7.1/E7.1", "28 (Core) and 53 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 58: Vectors in Two Dimensions",
                     "Next you will describe translations with vectors and learn to add, subtract and multiply vectors by a scalar.")]
HTML = lesson(N, "Transformations", "Topic 7: Transformations and Vectors &middot; Lesson 57", parts)
