import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 42
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 42.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.5", name="Symmetry", page="23 (Core) and 47 (Extended)",
    core=[("Recognise line symmetry and order of rotational symmetry in two dimensions.",
           "Includes properties of triangles, quadrilaterals and polygons directly related to their symmetries.")],
    ext=[("Recognise symmetry properties of prisms, cylinders, pyramids and cones.", "e.g. identify planes and axes of symmetry.")],
    extra_note="Statement 1 is the same for Core and Extended. Section 4 is Extended.")],
    p("You need Lesson 38 (names of triangles, quadrilaterals, polygons and solids). You should also know:") +
    ul(["that a full turn is 360°", "what a regular polygon is: all sides equal and all angles equal"]))

intro = card(h2("Introduction") +
    p("Butterflies, snowflakes, road signs, car wheels and company logos all have <strong>symmetry</strong>. Some can be folded so that one half lies exactly on the other; others look the same after a part turn.") +
    p("In this lesson you will find lines of symmetry and the order of rotational symmetry of 2D shapes, and link them to the properties of triangles, quadrilaterals and regular polygons. Extended candidates will also find planes and axes of symmetry of prisms, cylinders, pyramids and cones."))

s1 = card(h2("1. Line Symmetry") +
    p("A shape has <strong>line symmetry</strong> if a line (the <strong>line of symmetry</strong>, or mirror line) divides it into two halves that are mirror images. If you folded the shape along the line, the two halves would fit exactly on top of each other.") +
    fig("fig42-1-lines-of-symmetry.png", 1, "Lines of symmetry (red dashed lines) of four common shapes.",
        "Four shapes with their lines of symmetry drawn as red dashed lines. An isosceles triangle has 1 vertical line. An equilateral triangle has 3 lines, each from a vertex to the middle of the opposite side. A rectangle has 2 lines, one vertical and one horizontal, through the midpoints of the sides. A square has 4 lines: vertical, horizontal and both diagonals.", 720) +
    p("To check a line, use tracing paper or a mirror, or count squares on each side of the line on a grid: every point must have a matching point the <strong>same distance on the other side</strong>.") +
    worked(1, p("How many lines of symmetry does (a) a rectangle, (b) a regular pentagon have?"),
           p("(a) A rectangle has <strong>2</strong> lines: through the midpoints of opposite sides. The diagonals are <strong>not</strong> lines of symmetry (folding along one does not match the corners).") +
           p("(b) A regular pentagon has <strong>5</strong> lines, each from a vertex to the midpoint of the opposite side.") +
           p("Check: a regular polygon with n sides has n lines of symmetry ✓.", "color:#4A5568;")) +
    note("Take care", "The diagonal of a rectangle splits it into two congruent triangles, but they are not mirror images across the diagonal. Equal halves are not enough: one half must be the reflection of the other."))

s2 = card(h2("2. Rotational Symmetry") +
    p("A shape has <strong>rotational symmetry</strong> if it looks exactly the same after a turn of less than 360° about its centre. The <strong>order of rotational symmetry</strong> is the number of times it looks the same during one full turn.") +
    formula("order of rotational symmetry = number of positions that look the same in 360°", "Every shape fits onto itself after a full turn, so a shape with no rotational symmetry has order 1.") +
    fig("fig42-2-rotational.png", 2, "Lines of symmetry and order of rotational symmetry of four shapes. The dot marks the centre of rotation.",
        "Four shapes. A parallelogram has no lines of symmetry and rotational symmetry of order 2 about its centre. A rhombus has 2 lines of symmetry (its diagonals) and order 2. A regular hexagon has order 6; its 6 lines are not drawn. A kite has 1 line of symmetry (its long diagonal) and order 1.", 720) +
    worked(2, p("Find the order of rotational symmetry of (a) a parallelogram, (b) a regular hexagon. (c) Through what angle must a regular hexagon turn to look the same?"),
           p("(a) A parallelogram looks the same after a half turn (180°) and again at 360°: order <strong>2</strong>.") +
           p("(b) A regular hexagon looks the same 6 times in a full turn: order <strong>6</strong>.") +
           p("(c) 360° ÷ 6 = <strong>60°</strong>.") +
           p("Check: smallest angle of turn = 360° ÷ order ✓.", "color:#4A5568;")) +
    note("Take care", "Order 1 means no rotational symmetry. Do not answer &ldquo;order 0&rdquo;."))

s3 = card(h2("3. Symmetry of Triangles, Quadrilaterals and Polygons") +
    p("The syllabus links the symmetries of a shape to its properties. For example, the line of symmetry of an isosceles triangle shows why its two base angles are equal.") +
    table(["Shape", "Lines of symmetry", "Order of rotational symmetry"],
          [["Scalene triangle", "0", "1"], ["Isosceles triangle", "1", "1"], ["Equilateral triangle", "3", "3"],
           ["Square", "4", "4"], ["Rectangle", "2", "2"], ["Rhombus", "2 (the diagonals)", "2"],
           ["Parallelogram", "0", "2"], ["Kite", "1 (one diagonal)", "1"],
           ["Isosceles trapezium", "1", "1"], ["Regular polygon, n sides", "n", "n"]]) +
    worked(3, p("A quadrilateral has exactly 2 lines of symmetry, both passing through vertices, and rotational symmetry of order 2. Name it and explain one property its symmetry shows."),
           p("Lines through vertices are diagonals, so it is a <strong>rhombus</strong> (a rectangle&rsquo;s 2 lines pass through midpoints of sides instead).") +
           p("Reflecting in one diagonal swaps two adjacent sides, so <strong>all four sides are equal</strong>; it also shows that each diagonal bisects the angles at its ends.") +
           p("Check: a square also has its diagonals as lines of symmetry, but it has 4 lines and order 4 ✓.", "color:#4A5568;")) +
    note("Take care", "A general trapezium has no symmetry. Only an <strong>isosceles</strong> trapezium has a line of symmetry."))

s4 = card(h2("4. Symmetry of Solids (Extended)") +
    p("Solids have two kinds of symmetry:") +
    ul(["A <strong>plane of symmetry</strong> cuts a solid into two halves that are mirror images.",
        "An <strong>axis of rotational symmetry</strong> is a line through the solid. Turning the solid about it, it looks the same; the order is the number of positions in a full turn."]) +
    fig("fig42-3-solids.png", 3, "A plane of symmetry of a cuboid (red) and the axes of symmetry of a cylinder, a square-based pyramid and a cone.",
        "Four solids. A cuboid is cut by a red vertical plane through the middle of its length. A cylinder, a square-based pyramid and a cone each have a vertical red dashed axis through the centre of the base and the top. The pyramid's axis has order 4.", 720) +
    table(["Solid", "Planes of symmetry", "Axis of symmetry (order)"],
          [["Cuboid (all faces rectangles, not squares)", "3", "3 axes, each order 2"],
           ["Cube", "9", "13 axes (orders 4, 3 and 2)"],
           ["Prism with a regular n-gon cross-section", "n + 1", "main axis order n"],
           ["Right pyramid with a regular n-gon base", "n", "1 axis, order n"],
           ["Cylinder", "infinitely many through the axis, plus 1 across the middle", "main axis order infinite"],
           ["Cone", "infinitely many (all through the axis)", "1 axis, order infinite"]]) +
    worked(4, p("A right prism has a cross-section that is an equilateral triangle. (a) How many planes of symmetry does it have? (b) Describe its main axis of symmetry and give its order."),
           p("(a) Each of the 3 lines of symmetry of the triangle gives a plane along the length of the prism: 3 planes. One more plane cuts the prism in half across its middle, parallel to the ends: total <strong>4 planes</strong>.") +
           p("(b) The axis joins the centres of the two triangular ends; the prism looks the same 3 times in a full turn: <strong>order 3</strong>.") +
           p("Check: n + 1 = 3 + 1 = 4 planes ✓.", "color:#4A5568;")) +
    note("Take care", "For a pyramid, there is no plane across the middle: the top and bottom halves are different. That is why a pyramid has n planes, not n + 1."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The diagonals of a rectangle are lines of symmetry.&rdquo;",
     "Folding a rectangle along a diagonal does not match the corners. A rectangle has only <strong>2</strong> lines, through the midpoints of opposite sides."),
    ("&ldquo;A shape with no rotational symmetry has order 0.&rdquo;",
     "Every shape fits onto itself after one full turn, so the lowest order is <strong>1</strong>.")])

apps = applications([
    ("Design and logos", "Designers use line and rotational symmetry to make logos, tiles and fabric patterns balanced and easy to recognise."),
    ("Engineering", "Wheels, fan blades and turbines have rotational symmetry so that they are balanced when they spin."),
    ("Nature and science", "Flowers, snowflakes (order 6) and crystals show symmetry; chemists classify molecules by their symmetry."),
    ("Architecture", "Many buildings, bridges and windows have a vertical line or plane of symmetry, which makes them look stable.")])

summ = summary([
    "Line of symmetry: one half is the mirror image of the other.",
    "Order of rotational symmetry: number of times a shape looks the same in one full turn (lowest is 1).",
    "Regular polygon with n sides: n lines of symmetry, order n; smallest angle of turn 360° ÷ n.",
    "Rectangle 2 and 2; rhombus 2 and 2; parallelogram 0 and 2; kite 1 and 1; square 4 and 4.",
    "Extended: solids have planes of symmetry and axes of rotational symmetry; a regular n-gon prism has n + 1 planes, a right n-gon pyramid has n."])

prac = practice([
    (p("How many lines of symmetry does a regular pentagon have? What is its order of rotational symmetry?"),
     "<strong>5</strong> lines; order <strong>5</strong>"),
    (p("What is the order of rotational symmetry of a rectangle (not a square)?"),
     "Order <strong>2</strong> (it looks the same after 180° and 360°)"),
    (p("Name a quadrilateral with no lines of symmetry and rotational symmetry of order 2."),
     "A <strong>parallelogram</strong> (that is not a rectangle or a rhombus)"),
    (p("A regular polygon looks the same after a turn of 40°. How many sides does it have, and how many lines of symmetry?"),
     "360 ÷ 40 = 9: <strong>9 sides</strong>, <strong>9 lines</strong> of symmetry"),
    (p("(Extended) How many planes of symmetry does (a) a right prism with a regular hexagon cross-section, (b) a right pyramid with a square base have?"),
     "(a) 6 + 1 = <strong>7</strong> &nbsp;(b) <strong>4</strong>")])

book = bookrefs([{'section': 'Section 4.3 <em>Symmetry</em>', 'pages': '144&ndash;146', 'exercise': 'Section 4.3, Exercise 5 (page 145)'}])
res = resources(book, "C4.5 / E4.5", "23 (Core) and 47 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 43: Angles",
                     "You will calculate unknown angles using angles on a line, around a point, in triangles and quadrilaterals, on parallel lines and in polygons, and give geometric reasons.")]
HTML = lesson(N, "Symmetry", "Topic 4: Geometry &middot; Lesson 42", parts)
