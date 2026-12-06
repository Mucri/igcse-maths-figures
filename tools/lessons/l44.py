import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 44
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 44.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.7", name="Circle theorems (Core) / Circle theorems I (Extended)", page="24 (Core) and 48 (Extended)",
    core=[("Calculate unknown angles and give explanations using the following geometrical properties of circles: angle in a semicircle = 90°; angle between tangent and radius = 90°.",
           "Candidates will be expected to use the geometrical properties listed in the syllabus when giving reasons for answers.")],
    ext=[("Calculate unknown angles and give explanations using the following geometrical properties of circles: angle in a semicircle = 90°; angle between tangent and radius = 90°; angle at the centre is twice the angle at the circumference; angles in the same segment are equal; opposite angles of a cyclic quadrilateral sum to 180° (supplementary); alternate segment theorem.",
          "Candidates are expected to use the geometrical properties listed in the syllabus when giving reasons for answers.")],
    extra_note="Core: Sections 1 and 2. Extended: all four sections.")],
    p("You need Lesson 38 (parts of a circle: centre, radius, diameter, chord, tangent, arc, segment) and Lesson 43 (angle facts and reasons). You should also know:") +
    ul(["that two radii of the same circle are equal, so a triangle made by two radii and a chord is isosceles"]))

intro = card(h2("Introduction") +
    p("Circles appear in wheels, gears, clock faces, domes and satellite orbits. Whenever lines are drawn inside or around a circle, the angles they make follow a small set of rules called <strong>circle theorems</strong>.") +
    p("In this lesson you will use the two Core theorems (the angle in a semicircle and the angle between a tangent and a radius), and Extended candidates will add four more. As in Lesson 43, every step needs a reason written with the words of the theorem."))

s1 = card(h2("1. The Angle in a Semicircle") +
    p("A diameter AB divides a circle into two semicircles. If C is any point on the circle, the angle ACB is always a right angle.") +
    fig("fig44-1-semicircle-tangent.png", 1, "Left: the angle in a semicircle is 90°. Right: a tangent meets the radius at 90°.",
        "Left: a circle with centre O and diameter AB; C is a point on the circle and angle ACB is marked as a right angle. Right: a circle with centre O; a green tangent touches the circle at P and continues to T; the radius OP meets the tangent at a right angle.", 720) +
    formula("angle in a semicircle = 90°") +
    worked(1, p("AB is a diameter of a circle and C is a point on the circle. Angle CAB = 34°. Find angle ABC."),
           p("Angle ACB = 90° (angle in a semicircle).") +
           p("Angle ABC = 180° − 90° − 34° = <strong>56°</strong> (angle sum of a triangle).") +
           p("Check: 34 + 56 + 90 = 180 ✓.", "color:#4A5568;")) +
    note("Take care", "The theorem needs the chord to be a <strong>diameter</strong> (it passes through the centre). Do not assume a right angle in a triangle drawn from any chord."))

s2 = card(h2("2. Tangent and Radius") +
    p("A <strong>tangent</strong> touches a circle at exactly one point, P. The radius OP is perpendicular to the tangent.") +
    formula("angle between tangent and radius = 90°") +
    worked(2, p("PT is a tangent to a circle, centre O, at P. Angle POT = 52°. Find angle OTP."),
           p("Angle OPT = 90° (angle between tangent and radius).") +
           p("Angle OTP = 180° − 90° − 52° = <strong>38°</strong> (angle sum of a triangle).") +
           p("Check: 52 + 38 + 90 = 180 ✓.", "color:#4A5568;")) +
    worked(3, p("A circle has centre O and radius 5 cm. A tangent from the point T touches the circle at P, and OT = 13 cm. Find the length PT."),
           p("Angle OPT = 90° (tangent and radius), so triangle OPT is right-angled at P and Pythagoras&rsquo; theorem (Lesson 51) applies.") +
           p("PT² = 13² − 5² = 169 − 25 = 144, so PT = <strong>12 cm</strong>.") +
           p("Check: 5² + 12² = 25 + 144 = 169 = 13² ✓.", "color:#4A5568;")) +
    note("Take care", "The right angle is at the point of contact P, between the radius and the tangent, not at the centre."))

s3 = card(h2("3. Angles at the Centre and in the Same Segment (Extended)") +
    fig("fig44-2-centre-segment.png", 2, "Left: the angle at the centre is twice the angle at the circumference. Right: angles in the same segment are equal.",
        "Left: points A, B and C on a circle with centre O. Angle AOB at the centre is marked 2x and angle ACB at the circumference is marked x. Right: chord AB with points C and D on the same side; angles ACB and ADB are shaded and equal.", 720) +
    ul(["<strong>Angle at the centre is twice the angle at the circumference</strong>: both angles stand on the same arc AB.",
        "<strong>Angles in the same segment are equal</strong>: angles ACB and ADB stand on the same chord AB, on the same side of it."]) +
    p("The angle in a semicircle is a special case: the angle at the centre on a diameter is 180°, so the angle at the circumference is 90°.") +
    worked(4, p("A, B and C lie on a circle with centre O. (a) Angle AOB = 120°, and C is on the major arc. Find angle ACB. (b) D is another point on the major arc. Find angle ADB."),
           p("(a) Angle ACB = 120° ÷ 2 = <strong>60°</strong> (angle at the centre is twice the angle at the circumference).") +
           p("(b) Angle ADB = angle ACB = <strong>60°</strong> (angles in the same segment are equal).") +
           p("Check: if C were on the minor arc it would face the reflex angle 240°, giving 120°; the question puts C on the major arc ✓.", "color:#4A5568;")) +
    note("Take care", "Both angles must stand on the <strong>same arc</strong>. If the point is on the other side of the chord, use the reflex angle at the centre."))

s4 = card(h2("4. Cyclic Quadrilaterals and the Alternate Segment Theorem (Extended)") +
    p("A <strong>cyclic quadrilateral</strong> has all four vertices on a circle. Its opposite angles add up to 180°.") +
    fig("fig44-3-cyclic-alternate.png", 3, "Left: opposite angles of a cyclic quadrilateral add up to 180°. Right: the alternate segment theorem.",
        "Left: quadrilateral ABCD with all four vertices on a circle; opposite angles A and C are shaded orange and B and D are shaded blue. Right: a tangent touches the circle at T; chords TB and TC form triangle CBT. The angle between the tangent and chord TB is shaded and equal to angle TCB in the other segment.", 720) +
    ul(["<strong>Opposite angles of a cyclic quadrilateral sum to 180°</strong> (they are supplementary).",
        "<strong>Alternate segment theorem</strong>: the angle between a tangent and a chord at the point of contact equals the angle in the alternate segment (on the other side of the chord)."]) +
    worked(5, p("ABCD is a cyclic quadrilateral with angle DAB = 105° and angle ABC = 78°. Find angles BCD and CDA."),
           p("Angle BCD = 180° − 105° = <strong>75°</strong> (opposite angles of a cyclic quadrilateral sum to 180°).") +
           p("Angle CDA = 180° − 78° = <strong>102°</strong> (same reason).") +
           p("Check: 105 + 78 + 75 + 102 = 360 ✓ (angle sum of a quadrilateral).", "color:#4A5568;")) +
    worked(6, p("A tangent touches a circle at T. B and C are points on the circle. The angle between the tangent and the chord TB is 58° and angle CTB = 64°. Find angle TCB and angle CBT."),
           p("Angle TCB = <strong>58°</strong> (alternate segment theorem).") +
           p("Angle CBT = 180° − 58° − 64° = <strong>58°</strong> (angle sum of a triangle).") +
           p("Check: 58 + 64 + 58 = 180 ✓.", "color:#4A5568;")) +
    note("Take care", "In the alternate segment theorem the matching angle is in the segment on the <strong>other</strong> side of the chord from the angle you know."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The angle at the circumference is twice the angle at the centre.&rdquo;",
     "It is the other way round: the angle at the <strong>centre</strong> is the bigger one, twice the angle at the circumference."),
    ("&ldquo;Opposite angles of any quadrilateral in a circle diagram add up to 180°.&rdquo;",
     "Only when all <strong>four</strong> vertices are on the circle. If one vertex is the centre, the shape is not cyclic.")])

apps = applications([
    ("Engineering", "Belts and chains leave a pulley along a tangent, at right angles to the radius; engineers use this to work out belt lengths."),
    ("Architecture", "Arches and domes are designed using circle geometry so that the loads are shared evenly."),
    ("Finding the centre", "A carpenter can find the centre of a round table with a set square, using the angle in a semicircle."),
    ("Astronomy and navigation", "A line of sight that just grazes the Earth is a tangent, perpendicular to the Earth&rsquo;s radius; this gives the distance to the horizon.")])

summ = summary([
    "Angle in a semicircle = 90°.",
    "Angle between a tangent and a radius = 90°.",
    "Extended: angle at the centre = 2 × angle at the circumference (on the same arc).",
    "Extended: angles in the same segment are equal; opposite angles of a cyclic quadrilateral sum to 180°.",
    "Extended: alternate segment theorem: the tangent-chord angle equals the angle in the alternate segment."])

prac = practice([
    (p("In a circle with centre O, AB is a diameter of length 10 cm and C is a point on the circle. Find angle ACB."),
     "<strong>90°</strong> (angle in a semicircle); the length of the diameter is not needed"),
    (p("PT is a tangent to a circle with centre O at P. Angle OTP = 30°. Find angle POT."),
     "Angle OPT = 90° (tangent and radius), so angle POT = 180 − 90 − 30 = <strong>60°</strong>"),
    (p("(Extended) A, B and C lie on a circle with centre O, and C is on the major arc. Angle AOB = 120°. Find angle ACB."),
     "120 ÷ 2 = <strong>60°</strong> (angle at the centre is twice the angle at the circumference)"),
    (p("(Extended) PQRS is a cyclic quadrilateral. Angle P = 2x and angle R = x + 30°. Find x."),
     "2x + x + 30 = 180 (opposite angles of a cyclic quadrilateral), so 3x = 150 and x = <strong>50°</strong>"),
    (p("(Extended) A tangent touches a circle at A. AB is a chord and C is a point on the circle in the alternate segment. The angle between the tangent and AB is 47°. Find angle ACB."),
     "<strong>47°</strong> (alternate segment theorem)")])

book = bookrefs([{'section': 'Section 4.6 <em>Circle theorems</em>', 'pages': '158&ndash;165', 'examples': 'Worked examples on pages 158, 159, 161, 163 and 164', 'exercise': 'Section 4.6, Exercises 11&ndash;14 (pages 159&ndash;165)'}])
res = resources(book, "C4.7 / E4.7", "24 (Core) and 48 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 45: Circle Theorems II",
                     "(Extended) You will use the symmetry properties of circles: equal chords, the perpendicular bisector of a chord, and the two tangents from an external point.")]
HTML = lesson(N, "Circle Theorems I", "Topic 4: Geometry &middot; Lesson 44", parts)
