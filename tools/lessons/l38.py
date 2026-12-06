import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 38
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 38.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.1", name="Geometrical terms", page="21&ndash;22 (Core) and 45&ndash;46 (Extended)",
    core=[("Use and interpret the following geometrical terms: point; vertex; line; parallel; perpendicular; bearing; right angle; acute, obtuse and reflex angles; interior and exterior angles; similar; congruent; scale factor.",
           "Candidates are not expected to show that two shapes are congruent."),
          ("Use and interpret the vocabulary of: triangles; special quadrilaterals; polygons; nets; simple solids.",
           "Triangles: equilateral, isosceles, scalene, right-angled. Quadrilaterals: square, rectangle, kite, rhombus, parallelogram, trapezium. Polygons: regular and irregular polygons, pentagon, hexagon, octagon, decagon. Simple solids: cube, cuboid, prism, cylinder, pyramid, cone, sphere (term &lsquo;hemisphere&rsquo; not required), face, surface, edge."),
          ("Use and interpret the vocabulary of a circle.",
           "Includes: centre, radius (plural radii), diameter, circumference, semicircle, chord, tangent, arc, sector, segment.")],
    ext=[("The Extended list of terms also includes <strong>plane</strong> and <strong>perpendicular bisector</strong>.", ""),
         ("Solids (not only simple solids) also include <strong>hemisphere</strong> and <strong>frustum</strong>.", ""),
         ("Circle vocabulary includes <strong>major and minor arc</strong>.", "")],
    extra_note="The Extended statements are the Core statements with these extra terms.")],
    p("This is the first lesson of Topic 4: Geometry. You need:") +
    ul(["to know that a full turn is 360° and a right angle is 90°",
        "to use a ruler and protractor (Lesson 39 practises this)",
        "Lessons 36 and 37 for parallel and perpendicular lines on a grid"]))

intro = card(h2("Introduction") +
    p("Every subject has its own vocabulary, and geometry has more than most. An exam question might say &ldquo;ABCD is a kite and AC is a diameter of the circle; the tangent at C meets BD produced at E&rdquo;. If you know exactly what each word means, the diagram makes sense at once; if not, you cannot start.") +
    p("This lesson collects the words you will use throughout Topic 4 (Geometry), Topic 5 (Mensuration) and Topic 6 (Trigonometry): angles and lines, triangles and quadrilaterals, polygons, solids and nets, and the parts of a circle. Use the Key Terms table in Lesson 45 as a revision checklist."))

s1 = card(h2("1. Points, Lines and Angles") +
    ul(["A <strong>point</strong> marks a position. A <strong>vertex</strong> (plural vertices) is a corner, where lines or edges meet.",
        "A <strong>line</strong> is straight and has no ends; a <strong>line segment</strong> has two end points. A <strong>plane</strong> (Extended) is a flat surface, such as a table top, that goes on in every direction.",
        "<strong>Parallel</strong> lines stay the same distance apart and never meet; they are marked with matching arrows. <strong>Perpendicular</strong> lines meet at a <strong>right angle</strong> (90°), marked with a small square.",
        "The <strong>perpendicular bisector</strong> (Extended) of a line segment cuts it in half at right angles.",
        "A <strong>bearing</strong> is a direction given as an angle measured <strong>clockwise from north</strong>, written with three figures, e.g. 045° (Lesson 40)."]) +
    fig("fig38-1-angles.png", 1, "Angles are named by their size. A reflex angle is the larger angle, on the outside of the two arms.",
        "Six angle diagrams. Acute: less than 90 degrees. Right angle: exactly 90 degrees, marked with a small square. Obtuse: between 90 and 180 degrees. Straight: exactly 180 degrees. Reflex: between 180 and 360 degrees, with the arc drawn round the outside. Full turn: 360 degrees.", 700) +
    p("<strong>Interior angles</strong> are the angles inside a polygon at each vertex. If you extend one side, the angle between the extension and the next side is an <strong>exterior angle</strong>. At each vertex, interior angle + exterior angle = 180°.") +
    p("Two shapes are <strong>congruent</strong> if they are exactly the same shape and size (one fits exactly on the other, perhaps after turning it over). They are <strong>similar</strong> if one is an enlargement of the other: same angles, sides in the same ratio. That ratio is the <strong>scale factor</strong> (Lesson 41).") +
    worked(1, p("(a) Classify each angle: 35°, 90°, 145°, 180°, 210°.") +
              p("(b) What angle do the hands of a clock make at 3 o&rsquo;clock, and at 8 o&rsquo;clock? Name each type."),
           p("(a) 35° <strong>acute</strong>; 90° <strong>right angle</strong>; 145° <strong>obtuse</strong>; 180° <strong>straight</strong>; 210° <strong>reflex</strong>.") +
           p("(b) The 12 hours are 360° ÷ 12 = 30° apart. At 3:00 the hands are 3 × 30° = 90° apart: a <strong>right angle</strong>. At 8:00 they are 4 hours apart the short way, 4 × 30° = 120°, an <strong>obtuse</strong> angle; the other way round is 360° − 120° = 240°, a <strong>reflex</strong> angle.") +
           p("Check: 120° + 240° = 360° ✓.", "color:#4A5568;")) +
    note("Take care", "Every pair of arms makes two angles that add up to 360°. When a question asks for a reflex angle, it wants the larger one."))

s2 = card(h2("2. Triangles and Quadrilaterals") +
    table(["Triangle", "Properties"], [
        ["Equilateral", "3 equal sides; 3 equal angles of 60°"],
        ["Isosceles", "2 equal sides; the 2 angles opposite them (the base angles) are equal"],
        ["Scalene", "no equal sides and no equal angles"],
        ["Right-angled", "one angle is 90°; the longest side, opposite it, is the hypotenuse"]]) +
    fig("fig38-2-quadrilaterals.png", 2, "The special quadrilaterals. Dashes mark equal sides; arrows mark parallel sides.",
        "Six quadrilaterals. Square with four equal sides. Rectangle with opposite sides equal. Parallelogram with two pairs of parallel sides. Rhombus with four equal sides. Kite with two pairs of equal adjacent sides. Trapezium with one pair of parallel sides.", 700) +
    table(["Quadrilateral", "Sides", "Angles", "Diagonals"], [
        ["Square", "4 equal; opposite sides parallel", "all 90°", "equal, bisect each other at 90°"],
        ["Rectangle", "opposite sides equal and parallel", "all 90°", "equal, bisect each other"],
        ["Parallelogram", "opposite sides equal and parallel", "opposite angles equal", "bisect each other"],
        ["Rhombus", "4 equal; opposite sides parallel", "opposite angles equal", "bisect each other at 90°"],
        ["Kite", "2 pairs of equal adjacent sides", "one pair of opposite angles equal", "cross at 90°; one bisects the other"],
        ["Trapezium", "one pair of parallel sides", "&ndash;", "&ndash;"]]) +
    worked(2, p("Name each quadrilateral. (a) All four sides are 6 cm and no angle is 90°. (b) Exactly one pair of sides is parallel. (c) Its diagonals are equal and cross at right angles."),
           p("(a) <strong>Rhombus</strong> (a square would have right angles).") +
           p("(b) <strong>Trapezium</strong>.") +
           p("(c) <strong>Square</strong>: only a square has diagonals that are equal <strong>and</strong> perpendicular.") +
           p("Check (c): a rectangle has equal diagonals but not at 90°; a rhombus has perpendicular diagonals but not equal ✓.", "color:#4A5568;")) +
    note("Take care", "A square is a special rectangle and a special rhombus, so it has every property of both. A parallelogram is not a trapezium in the Cambridge sense: a trapezium has exactly one pair of parallel sides."))

s3 = card(h2("3. Polygons, Solids and Nets") +
    p("A <strong>polygon</strong> is a flat shape with straight sides. It is <strong>regular</strong> if all its sides <strong>and</strong> all its angles are equal; otherwise it is <strong>irregular</strong>.") +
    table(["Sides", "3", "4", "5", "6", "8", "10"], [["Name", "triangle", "quadrilateral", "pentagon", "hexagon", "octagon", "decagon"]]) +
    p("A <strong>solid</strong> is a three-dimensional shape. Its flat or curved outer parts are <strong>faces</strong> (or <strong>surfaces</strong> if curved); two faces meet at an <strong>edge</strong>; edges meet at a <strong>vertex</strong>.") +
    fig("fig38-3-solids.png", 3, "Solids you need to name. A prism has the same cross-section all the way through; a frustum (Extended) is a cone or pyramid with its top cut off parallel to the base.",
        "Eight solids: cube, cuboid, triangular prism, cylinder, square-based pyramid, cone, sphere, and frustum of a cone.", 700) +
    ul(["<strong>Prism</strong>: two identical parallel ends joined by rectangles; a cylinder is like a prism with a circular cross-section.",
        "<strong>Pyramid</strong>: a polygon base with triangular faces meeting at a point (the apex). A <strong>cone</strong> has a circular base.",
        "<strong>Sphere</strong>: a ball; half a sphere is a <strong>hemisphere</strong> (Extended).",
        "A <strong>net</strong> is a flat shape that folds up to make a solid, e.g. six squares in a cross shape fold into a cube (Lesson 39)."]) +
    worked(3, p("Copy and complete the table for a cube, a triangular prism and a square-based pyramid.") +
              table(["Solid", "Faces", "Edges", "Vertices"], [["Cube", "", "", ""], ["Triangular prism", "", "", ""], ["Square-based pyramid", "", "", ""]]),
           table(["Solid", "Faces", "Edges", "Vertices"], [["Cube", "6", "12", "8"], ["Triangular prism", "5", "9", "6"], ["Square-based pyramid", "5", "8", "5"]]) +
           p("Check with Euler&rsquo;s rule, faces + vertices − edges = 2: cube 6 + 8 − 12 = 2 ✓; prism 5 + 6 − 9 = 2 ✓; pyramid 5 + 5 − 8 = 2 ✓.", "color:#4A5568;")) +
    note("Take care", "A shape with equal sides is not necessarily regular: a rhombus has 4 equal sides but its angles are not all equal, so it is not a regular quadrilateral."))

s4 = card(h2("4. The Vocabulary of a Circle") +
    fig("fig38-4-circle.png", 4, "The parts of a circle.",
        "A circle with its centre marked. A blue diameter passes through the centre. An orange sector is bounded by two radii and an arc. A green segment is cut off by a chord. A red tangent touches the circle at one point. A key on the right defines radius, diameter, circumference, chord, arc, sector, segment and tangent.", 720) +
    ul(["The <strong>radius</strong> (plural radii) joins the centre to the circle; the <strong>diameter</strong> is a chord through the centre, so diameter = 2 × radius.",
        "The <strong>circumference</strong> is the perimeter of the circle. A <strong>semicircle</strong> is half a circle, cut off by a diameter.",
        "An <strong>arc</strong> is part of the circumference. A <strong>minor arc</strong> is less than half the circle and a <strong>major arc</strong> is more than half (Extended). The same words are used for sectors and segments.",
        "A <strong>tangent</strong> touches the circle at exactly one point; it is perpendicular to the radius there (Lesson 44)."]) +
    worked(4, p("AB is a chord of length 14 cm that passes through the centre O of a circle.") +
              p("(a) What is the special name for AB? &nbsp;(b) Write down the radius of the circle. &nbsp;(c) Name the region between a chord and the minor arc it cuts off."),
           p("(a) AB passes through the centre, so it is a <strong>diameter</strong>.") +
           p("(b) Radius = 14 ÷ 2 = <strong>7 cm</strong>.") +
           p("(c) The <strong>minor segment</strong>.") +
           p("Check: a sector is bounded by two radii, a segment by a chord ✓.", "color:#4A5568;")) +
    note("Take care", "Do not mix up sector and segment: a <strong>sector</strong> is a &ldquo;slice of pizza&rdquo; (two radii); a <strong>segment</strong> is cut off by a chord."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A rhombus is a regular quadrilateral because all its sides are equal.&rdquo;",
     "Regular means equal sides <strong>and</strong> equal angles. The only regular quadrilateral is the <strong>square</strong>."),
    ("&ldquo;A sector and a segment are the same thing.&rdquo;",
     "A <strong>sector</strong> is bounded by two radii and an arc; a <strong>segment</strong> is bounded by a chord and an arc.")])

apps = applications([
    ("Construction", "Builders and architects use exact terms (perpendicular, parallel, right angle) so plans are built correctly."),
    ("Packaging", "Boxes are cut from flat nets and folded into cuboids and prisms, so designers work with nets every day."),
    ("Navigation", "Pilots and sailors give directions as three-figure bearings, measured clockwise from north."),
    ("Engineering", "Wheels, gears and pipes are described with radius, diameter, chord and tangent.")])

summ = summary([
    "Acute < 90° < obtuse < 180° < reflex < 360°; a right angle is 90° and a straight angle 180°.",
    "Parallel lines never meet; perpendicular lines meet at 90°. A bearing is measured clockwise from north, with three figures.",
    "Congruent: same shape and size. Similar: same shape, sides in the same ratio (the scale factor).",
    "Know the properties of equilateral, isosceles, scalene and right-angled triangles, and of the six special quadrilaterals.",
    "Regular polygons have equal sides and equal angles: pentagon 5, hexagon 6, octagon 8, decagon 10 sides.",
    "Solids have faces, edges and vertices; a net folds into a solid.",
    "Circle: centre, radius, diameter, circumference, chord, arc, sector, segment, tangent, semicircle."])

prac = practice([
    (p("Classify each angle as acute, right, obtuse, straight or reflex: (a) 95° &nbsp;(b) 300° &nbsp;(c) 45° &nbsp;(d) 180°."),
     "(a) <strong>obtuse</strong> &nbsp;(b) <strong>reflex</strong> &nbsp;(c) <strong>acute</strong> &nbsp;(d) <strong>straight</strong>"),
    (p("A quadrilateral has two pairs of equal adjacent sides, and its diagonals cross at right angles. Only one diagonal is bisected. Name the quadrilateral."),
     "<strong>Kite</strong>"),
    (p("A hexagonal prism has two hexagonal ends. Find the number of (a) faces &nbsp;(b) edges &nbsp;(c) vertices."),
     "(a) 2 + 6 = <strong>8</strong> &nbsp;(b) 6 + 6 + 6 = <strong>18</strong> &nbsp;(c) <strong>12</strong> (check: 8 + 12 − 18 = 2)"),
    (p("In a circle with centre O, the chord PQ passes through O and is 9 cm long.") +
     p("(a) Write down the radius. &nbsp;(b) What name is given to each half of the circle cut off by PQ? &nbsp;(c) A line touches the circle at P only. What is it called?"),
     "(a) <strong>4.5 cm</strong> &nbsp;(b) <strong>semicircle</strong> &nbsp;(c) a <strong>tangent</strong>"),
    (p("(a) Name a polygon with 10 sides. &nbsp;(b) A hexagon has all its sides 5 cm long, but its angles are not all equal. Is it regular or irregular?") +
     p("(c) Triangle A has sides 3 cm, 4 cm, 5 cm. Triangle B has sides 6 cm, 8 cm, 10 cm. Are the triangles congruent, similar or neither? Give the scale factor if there is one."),
     "(a) <strong>decagon</strong> &nbsp;(b) <strong>irregular</strong> &nbsp;(c) <strong>similar</strong>, not congruent; scale factor <strong>2</strong>")])

book = bookrefs([{'section': 'Section 4.1 <em>Fundamental results</em>', 'pages': '137&ndash;140', 'examples': 'Worked example on page 139', 'exercise': 'Section 4.1, Exercise 1 (page 137)'},
                 {'section': 'Section 4.8 <em>Nets</em>', 'pages': '167', 'exercise': 'Section 4.8, Exercise 16 (page 167)'}])
res = resources(book, "C4.1 / E4.1", "21&ndash;22 (Core) and 45&ndash;46 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 39: Geometrical Constructions",
                     "You will measure and draw lines and angles, construct a triangle from three sides with a ruler and compasses, and draw and use nets.")]
HTML = lesson(N, "Geometrical Terms", "Topic 4: Geometry &middot; Lesson 38", parts)
