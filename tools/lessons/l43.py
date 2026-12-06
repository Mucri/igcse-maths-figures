import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 43
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 43.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.6", name="Angles", page="23 (Core) and 48 (Extended)",
    core=[("Calculate unknown angles and give simple explanations using: angles at a point sum to 360°; angles at a point on a straight line sum to 180°; vertically opposite angles are equal; the angle sum of a triangle is 180° and of a quadrilateral is 360°.",
           "Knowledge of three-letter notation for angles is required, e.g. angle ABC. Candidates are expected to use the correct geometrical terminology when giving reasons for answers."),
          ("Calculate unknown angles and give geometric explanations for angles formed within parallel lines: corresponding angles are equal; alternate angles are equal; co-interior angles sum to 180° (supplementary).", ""),
          ("Know and use angle properties of regular polygons.", "Includes exterior and interior angles, and angle sum.")],
    ext=[("Statements 1 and 2 as Core.", ""),
         ("Know and use angle properties of regular and irregular polygons.", "Includes exterior and interior angles, and angle sum.")],
    extra_note="Extended statement 3 adds irregular polygons (Section 4, Worked Example 7).")],
    p("You need Lesson 38 (types of angle, triangles, quadrilaterals and polygons) and Lesson 22 (solving linear equations). You should also know:") +
    ul(["how to measure and name an angle with three letters (Lesson 39)", "that parallel lines are marked with matching arrows"]))

intro = card(h2("Introduction") +
    p("Builders, carpenters and surveyors work out angles they cannot measure directly from angles they can. A roof truss, a staircase or a tiled floor all depend on a few simple angle facts.") +
    p("In this lesson you will use angle facts at a point, on a straight line, in triangles and quadrilaterals, on parallel lines and in polygons. In the exam you must also <strong>give a reason</strong> for each step, in the correct words, so each worked example shows the reasons as well as the numbers."))

s1 = card(h2("1. Angles at a Point, on a Line and Vertically Opposite") +
    p("Angles are named with three letters: <strong>angle ABC</strong> is the angle at B, between BA and BC. The middle letter is always the vertex.") +
    fig("fig43-1-point-line-opposite.png", 1, "Angles at a point, angles on a straight line and vertically opposite angles.",
        "Three diagrams. Left: three lines from a point make angles of 90 degrees, 120 degrees and x. Middle: a line meets a straight line making angles 60 degrees and y. Right: two straight lines cross; the opposite angles a and a are equal and the opposite angles b and b are equal.", 720) +
    table(["Fact", "Reason to write"],
          [["Angles around a point add up to 360°", "angles at a point sum to 360°"],
           ["Angles on a straight line add up to 180°", "angles on a straight line sum to 180°"],
           ["Opposite angles where two lines cross are equal", "vertically opposite angles are equal"]]) +
    worked(1, p("In Figure 43.1, find (a) x, (b) y."),
           p("(a) 90° + 120° + x = 360° (angles at a point sum to 360°), so x = 360° − 210° = <strong>150°</strong>.") +
           p("(b) 60° + y = 180° (angles on a straight line sum to 180°), so y = <strong>120°</strong>.") +
           p("Check: 90 + 120 + 150 = 360 ✓ and 60 + 120 = 180 ✓.", "color:#4A5568;")) +
    worked(2, p("Two straight lines cross. One of the angles is 47°. Find the other three angles, giving reasons."),
           p("The angle opposite the 47° is <strong>47°</strong> (vertically opposite angles are equal).") +
           p("Each angle next to it is 180° − 47° = <strong>133°</strong> (angles on a straight line sum to 180°); there are two of these.") +
           p("Check: 47 + 133 + 47 + 133 = 360 ✓ (angles at a point).", "color:#4A5568;")))

s2 = card(h2("2. Angles in Triangles and Quadrilaterals") +
    formula("triangle: a + b + c = 180° &nbsp;&nbsp;&nbsp; quadrilateral: a + b + c + d = 360°",
            "A quadrilateral splits into two triangles along a diagonal, so its angles add up to 2 × 180° = 360°.") +
    p("In an <strong>isosceles</strong> triangle the two base angles are equal; in an <strong>equilateral</strong> triangle every angle is 60°.") +
    worked(3, p("(a) A triangle has angles 70° and 45°. Find the third angle. (b) A quadrilateral has angles 90°, 120° and 80°. Find the fourth angle."),
           p("(a) 180° − 70° − 45° = <strong>65°</strong> (angle sum of a triangle is 180°).") +
           p("(b) 360° − 90° − 120° − 80° = <strong>70°</strong> (angle sum of a quadrilateral is 360°).") +
           p("Check: 70 + 45 + 65 = 180 ✓; 90 + 120 + 80 + 70 = 360 ✓.", "color:#4A5568;")) +
    worked(4, p("Triangle ABC is isosceles with AB = AC and angle BAC = 40°. Find angle ABC."),
           p("Angle ABC = angle ACB (base angles of an isosceles triangle are equal).") +
           p("2 × angle ABC = 180° − 40° = 140° (angle sum of a triangle), so angle ABC = <strong>70°</strong>.") +
           p("Check: 40 + 70 + 70 = 180 ✓.", "color:#4A5568;")) +
    note("Take care", "The equal angles of an isosceles triangle are the ones opposite the equal sides, not the angle between them."))

s3 = card(h2("3. Angles and Parallel Lines") +
    p("A line that crosses two parallel lines is called a <strong>transversal</strong>. It makes three pairs of related angles:") +
    fig("fig43-2-parallel-lines.png", 2, "Corresponding, alternate and co-interior angles on parallel lines.",
        "Three diagrams, each with two parallel horizontal lines marked with arrows and a green transversal. Left: the two shaded angles are in matching positions (corresponding, F shape). Middle: the shaded angles are on opposite sides of the transversal, between the lines (alternate, Z shape). Right: the shaded angles are on the same side of the transversal, between the lines (co-interior, C shape).", 720) +
    table(["Pair", "Rule", "Reason to write"],
          [["Corresponding (F shape)", "equal", "corresponding angles are equal"],
           ["Alternate (Z shape)", "equal", "alternate angles are equal"],
           ["Co-interior (C shape)", "add to 180°", "co-interior angles sum to 180°"]]) +
    worked(5, p("Two parallel lines are cut by a transversal. One of the angles between the parallel lines, to the right of the transversal on the lower line, is 65°. Find (a) the alternate angle, (b) the co-interior angle, (c) the corresponding angle on the upper line."),
           p("(a) <strong>65°</strong> (alternate angles are equal).") +
           p("(b) 180° − 65° = <strong>115°</strong> (co-interior angles sum to 180°).") +
           p("(c) <strong>65°</strong> (corresponding angles are equal).") +
           p("Check: on the upper line, 65° + 115° = 180° (angles on a straight line) ✓.", "color:#4A5568;")) +
    note("Take care", "These rules only work when the lines are parallel. Look for the arrow marks, or for the words &ldquo;is parallel to&rdquo; in the question."))

s4 = card(h2("4. Angles in Polygons") +
    p("Join one vertex of an n-sided polygon to every other vertex and it splits into <strong>n − 2 triangles</strong>.") +
    fig("fig43-3-polygons.png", 3, "A hexagon splits into 4 triangles. The exterior angles of any polygon add up to 360°.",
        "Left: a hexagon with dashed lines from one vertex to the three non-adjacent vertices, making 4 triangles, so the interior angles add to 720 degrees. Right: a regular pentagon with each side extended; the five exterior angles are shaded and add up to 360 degrees.", 720) +
    formula("sum of interior angles = (n − 2) × 180° &nbsp;&nbsp;&nbsp; sum of exterior angles = 360°",
            "At each vertex, interior angle + exterior angle = 180°. For a regular polygon: exterior angle = 360° ÷ n.") +
    worked(6, p("(a) Find the sum of the interior angles of an octagon. (b) Find each exterior and interior angle of a regular hexagon. (c) Each interior angle of a regular polygon is 144°. How many sides does it have?"),
           p("(a) (8 − 2) × 180° = <strong>1080°</strong>.") +
           p("(b) Exterior angle = 360° ÷ 6 = <strong>60°</strong>; interior angle = 180° − 60° = <strong>120°</strong>.") +
           p("(c) Exterior angle = 180° − 144° = 36°, so n = 360° ÷ 36° = <strong>10 sides</strong>.") +
           p("Check (b): 6 × 120° = 720° = (6 − 2) × 180° ✓.", "color:#4A5568;")) +
    worked(7, p("(Extended) A pentagon has interior angles 100°, 120°, 95°, 2x and x. Find x."),
           p("The angles of a pentagon add up to (5 − 2) × 180° = 540°.") +
           p("100 + 120 + 95 + 3x = 540, so 3x = 225 and x = <strong>75°</strong>. The angles are 150° and 75°.") +
           p("Check: 100 + 120 + 95 + 150 + 75 = 540 ✓.", "color:#4A5568;")) +
    note("Take care", "To find the number of sides, use the <strong>exterior</strong> angle: n = 360° ÷ exterior angle. It is quicker and safer than solving (n − 2) × 180 ÷ n = interior angle."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The interior angles of every polygon add up to 360°.&rdquo;",
     "Only quadrilaterals have an interior angle sum of 360°. It is the <strong>exterior</strong> angles of every polygon that add up to 360°; interior angles add up to (n − 2) × 180°."),
    ("&ldquo;Co-interior angles are equal.&rdquo;",
     "Co-interior angles (C shape) <strong>add up to 180°</strong>. It is corresponding (F) and alternate (Z) angles that are equal.")])

apps = applications([
    ("Construction", "Carpenters use angle sums to cut roof trusses and stair stringers so that the pieces meet exactly."),
    ("Tiling and design", "Regular hexagons tessellate because three interior angles of 120° make 360° at a point."),
    ("Roads and railways", "Engineers use parallel-line angle facts where roads cross railway lines or other roads."),
    ("Navigation", "Bearings problems (Lesson 40) use alternate and co-interior angles on north lines, which are parallel.")])

summ = summary([
    "Angles at a point 360°; on a straight line 180°; vertically opposite angles are equal.",
    "Triangle 180°; quadrilateral 360°; base angles of an isosceles triangle are equal.",
    "Parallel lines: corresponding equal, alternate equal, co-interior sum to 180°.",
    "Polygon with n sides: interior sum (n − 2) × 180°; exterior sum 360°; interior + exterior = 180°.",
    "Give a reason for every step, using the exact words, and name angles with three letters."])

prac = practice([
    (p("Three angles at a point are 95°, 140° and x. Find x, giving a reason."),
     "x = 360 − 95 − 140 = <strong>125°</strong> (angles at a point sum to 360°)"),
    (p("Find the size of each exterior angle of a regular hexagon."),
     "360 ÷ 6 = <strong>60°</strong>"),
    (p("Find the sum of the interior angles of an octagon, and the size of each interior angle of a regular octagon."),
     "(8 − 2) × 180 = <strong>1080°</strong>; 1080 ÷ 8 = <strong>135°</strong>"),
    (p("PQ is parallel to RS. A transversal makes angle 3x + 10 and its co-interior angle 2x − 5 between the lines. Find x."),
     "3x + 10 + 2x − 5 = 180, so 5x = 175 and x = <strong>35</strong> (co-interior angles sum to 180°)"),
    (p("(Extended) A hexagon has five interior angles of 110°, 125°, 130°, 115° and 120°. Find the sixth angle."),
     "Sum = 720°; 720 − 600 = <strong>120°</strong>")])

book = bookrefs([{'section': 'Section 4.1 <em>Fundamental results</em>', 'pages': '137&ndash;140', 'examples': 'Worked examples on page 139', 'exercise': 'Section 4.1, Exercises 1 and 2 (pages 137 and 139)'}])
res = resources(book, "C4.6 / E4.6", "23 (Core) and 48 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 44: Circle Theorems I",
                     "You will use the angle in a semicircle and the angle between a tangent and a radius, and (Extended) the angle at the centre, angles in the same segment, cyclic quadrilaterals and the alternate segment theorem.")]
HTML = lesson(N, "Angles", "Topic 4: Geometry &middot; Lesson 43", parts)
