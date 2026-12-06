import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 45
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 45.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.8", name="Circle theorems II", page="48 (Extended)",
    core=[],
    ext=[("Use the following symmetry properties of circles: equal chords are equidistant from the centre; the perpendicular bisector of a chord passes through the centre; tangents from an external point are equal in length.",
          "Candidates are expected to use the geometrical properties listed in the syllabus when giving reasons for answers.")],
    extra_note="E4.8 is Extended content only. Core candidates can use Section 3 as extra practice with tangents and radii.")],
    p("You need Lesson 44 (circle theorems I, especially tangent and radius = 90°), Lesson 39 (constructing a perpendicular bisector) and Lesson 43 (angle facts). Pythagoras&rsquo; theorem is taught fully in Lesson 51; here you only need:") +
    ul(["in a right-angled triangle, (hypotenuse)² = (one side)² + (other side)²"]))

intro = card(h2("Introduction") +
    p("A circle is perfectly symmetrical: every diameter is a line of symmetry. That symmetry gives three more useful facts about <strong>chords</strong> and <strong>tangents</strong>, which let you find lengths as well as angles.") +
    p("In this lesson you will use the three symmetry properties in the syllabus, combine them with right-angled triangles, and finish Topic 4 by solving problems that need more than one theorem."))

s1 = card(h2("1. Equal Chords and the Distance from the Centre") +
    p("The perpendicular from the centre O to a chord <strong>bisects</strong> the chord (cuts it into two equal halves). The length of this perpendicular is the <strong>distance</strong> of the chord from the centre.") +
    fig("fig45-1-chords.png", 1, "Left: equal chords AB and CD are the same distance from O. Right: the perpendicular bisector of chord AB passes through O.",
        "Left: a circle with centre O and two equal chords AB and CD. Dashed red perpendiculars from O to the midpoints of the chords have equal tick marks and right-angle marks. Right: a circle with chord AB and midpoint M; AM and MB have double tick marks; a red dashed line perpendicular to AB at M passes through the centre O.", 720) +
    formula("equal chords are equidistant from the centre", "And the converse: chords that are the same distance from the centre are equal.") +
    worked(1, p("A circle has centre O and radius 10 cm. Chord AB = 16 cm. (a) Find the distance of AB from O. (b) Chord CD is also 16 cm. How far is CD from O?"),
           p("(a) Let M be the midpoint of AB, so AM = 8 cm and angle OMA = 90°. In triangle OMA, OA = 10 cm (radius).") +
           p("OM² = 10² − 8² = 100 − 64 = 36, so OM = <strong>6 cm</strong>.") +
           p("(b) <strong>6 cm</strong> (equal chords are equidistant from the centre).") +
           p("Check: 6² + 8² = 36 + 64 = 100 = 10² ✓.", "color:#4A5568;")))

s2 = card(h2("2. The Perpendicular Bisector of a Chord") +
    p("Because O is the same distance from A and from B, it lies on the perpendicular bisector of AB (Lesson 39). So:") +
    formula("the perpendicular bisector of a chord passes through the centre") +
    p("This gives a way to <strong>find the centre</strong> of a circle: draw two chords, construct the perpendicular bisector of each, and the centre is where they cross.") +
    worked(2, p("EF and GH are two chords of a circle that are not parallel. Their perpendicular bisectors meet at the point X. What is X?"),
           p("The perpendicular bisector of every chord passes through the centre, so both bisectors pass through the centre.") +
           p("Two different lines meet at only one point, so <strong>X is the centre</strong> of the circle.") +
           p("Check: this is the construction used to find the centre of a circle from three points on it ✓.", "color:#4A5568;")) +
    note("Take care", "Use this property only when the line is both <strong>perpendicular</strong> to the chord and passes through its <strong>midpoint</strong>. A line that is just perpendicular to a chord need not pass through the centre."))

s3 = card(h2("3. Tangents from an External Point") +
    p("From a point P outside a circle you can draw exactly two tangents, touching the circle at A and B.") +
    fig("fig45-2-tangents.png", 2, "The two tangents from P are equal in length, and the radii meet them at right angles.",
        "A circle with centre O and an external point P. Green tangents PA and PB have single tick marks showing they are equal. Orange radii OA and OB meet the tangents at right angles. A dashed line joins O to P.", 680) +
    formula("tangents from an external point are equal in length: PA = PB",
            "Triangles OAP and OBP are congruent (right angle, common hypotenuse OP, equal radii), so OP also bisects angle APB and angle AOB.") +
    worked(3, p("PA and PB are tangents from P to a circle with centre O. Angle APB = 50°. (a) Find angle PAB. (b) Find angle AOB."),
           p("(a) PA = PB (tangents from an external point are equal), so triangle PAB is isosceles: angle PAB = (180° − 50°) ÷ 2 = <strong>65°</strong>.") +
           p("(b) Angles OAP and OBP are 90° (tangent and radius), so in quadrilateral OAPB, angle AOB = 360° − 90° − 90° − 50° = <strong>130°</strong>.") +
           p("Check: angle OAB = 90° − 65° = 25°, and triangle OAB is isosceles with 25 + 25 + 130 = 180 ✓.", "color:#4A5568;")) +
    worked(4, p("Point H lies outside a circle. Tangents HJ and HK are drawn from H. HJ = 8 cm and the radius is 6 cm. Find (a) HK, (b) the distance from H to the centre O."),
           p("(a) HK = HJ = <strong>8 cm</strong> (tangents from an external point are equal).") +
           p("(b) Angle OJH = 90° (tangent and radius), so OH² = 6² + 8² = 100 and OH = <strong>10 cm</strong>.") +
           p("Check: 6, 8, 10 is a multiple of the 3, 4, 5 right-angled triangle ✓.", "color:#4A5568;")))

s4 = card(h2("4. Problems Using Several Circle Properties") +
    p("Exam questions often need two or three facts from Lessons 43 to 45. Mark every right angle and every pair of equal lengths on the diagram first, then work one step at a time, with a reason for each.") +
    worked(5, p("O is the centre of a circle. TA and TB are tangents from T. C is a point on the major arc AB. Angle ATB = 40°. Find angle ACB."),
           p("Angle OAT = angle OBT = 90° (tangent and radius).") +
           p("Angle AOB = 360° − 90° − 90° − 40° = 140° (angle sum of a quadrilateral).") +
           p("Angle ACB = 140° ÷ 2 = <strong>70°</strong> (angle at the centre is twice the angle at the circumference).") +
           p("Check: by the alternate segment theorem, angle TAB = angle ACB = 70°, and in isosceles triangle TAB, 70 + 70 + 40 = 180 ✓.", "color:#4A5568;")) +
    note("Take care", "Radii are always equal, so any triangle with two radii as sides is isosceles. This hidden isosceles triangle is the key to many circle questions."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A chord that is closer to the centre is shorter.&rdquo;",
     "It is the other way round: the closer a chord is to the centre, the <strong>longer</strong> it is. The longest chord, the diameter, passes through the centre."),
    ("&ldquo;Tangents PA and PB are equal, so angle APB is 90°.&rdquo;",
     "Equal tangents make triangle PAB <strong>isosceles</strong>; the right angles are between each tangent and its <strong>radius</strong>, at A and B.")])

apps = applications([
    ("Finding the centre", "Archaeologists find the size of a broken plate or wheel from a fragment by bisecting two chords to locate the centre."),
    ("Belts and pulleys", "The two straight parts of a belt around a pulley meet at a point outside it and are equal tangents."),
    ("Bridges and tunnels", "The height of an arched tunnel above a road of given width is found with the chord and radius right-angled triangle."),
    ("Sports and design", "Running tracks, roundabouts and logos use tangent lines that join smoothly to circular arcs.")])

summ = summary([
    "The perpendicular from the centre to a chord bisects the chord.",
    "Equal chords are equidistant from the centre.",
    "The perpendicular bisector of a chord passes through the centre; two such bisectors locate the centre.",
    "Tangents from an external point are equal in length, and the line to the centre bisects the angle between them.",
    "Combine with tangent-radius = 90° and Pythagoras to find lengths; give a reason for every step."])

terms = key_terms(4, [
    ["Acute, right, obtuse, reflex", "Angles less than 90°, exactly 90°, between 90° and 180°, and between 180° and 360°"],
    ["Parallel and perpendicular", "Parallel lines never meet; perpendicular lines meet at 90°"],
    ["Congruent and similar", "Congruent shapes are identical in shape and size; similar shapes have equal angles and sides in the same ratio"],
    ["Scale factor", "The number every length is multiplied by in an enlargement or between similar shapes"],
    ["Bearing", "A direction measured clockwise from north, written with three figures, e.g. 045°"],
    ["Line of symmetry", "A line that divides a shape into two halves that are mirror images"],
    ["Order of rotational symmetry", "The number of times a shape looks the same in one full turn"],
    ["Corresponding, alternate, co-interior", "Angle pairs on parallel lines: equal, equal, and adding to 180°"],
    ["Interior and exterior angle", "The angle inside a polygon at a vertex, and the angle between one side and the extension of the next; they add to 180°"],
    ["Chord, tangent, segment", "A line joining two points on a circle; a line touching it at one point; the region between a chord and an arc"],
    ["Cyclic quadrilateral", "A quadrilateral with all four vertices on a circle"],
    ["Perpendicular bisector", "The line at right angles to a segment through its midpoint"]])

prac = practice([
    (p("In a circle, chords AB and CD are equal in length. The distance from the centre to the midpoint of AB is 5 cm. What is the distance from the centre to the midpoint of CD?"),
     "<strong>5 cm</strong> (equal chords are equidistant from the centre)"),
    (p("A circle has radius 13 cm. A chord is 5 cm from the centre. Find the length of the chord."),
     "Half-chord = √(13² − 5²) = √144 = 12 cm, so the chord is <strong>24 cm</strong>"),
    (p("Point H lies outside a circle. Tangents HJ and HK are drawn from H to the circle. If HJ = 8 cm, what is the length of HK?"),
     "<strong>8 cm</strong> (tangents from an external point are equal)"),
    (p("PA and PB are tangents to a circle with centre O. Angle AOB = 110°. Find angle APB."),
     "360 − 90 − 90 − 110 = <strong>70°</strong>"),
    (p("TA and TB are tangents to a circle with centre O. Angle TAB = 72°. Find (a) angle ATB, (b) angle OAB."),
     "(a) TA = TB, so angle TBA = 72° and angle ATB = 180 − 144 = <strong>36°</strong> &nbsp;(b) 90 − 72 = <strong>18°</strong>")])

book = bookrefs([{'section': 'Section 4.6 <em>Circle theorems</em> (symmetry properties and tangents)', 'pages': '158&ndash;165', 'examples': 'Worked examples on pages 158, 159, 161, 163 and 164', 'exercise': 'Section 4.6, Exercises 11&ndash;14 (pages 159&ndash;165)'},
                 {'section': 'Section 3.4 <em>Chord of a circle</em>', 'pages': '115&ndash;117', 'examples': 'Worked example on page 115', 'exercise': 'Section 3.4, Exercise 6 (page 116)'}])
res = resources(book, "E4.8", "48 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Lesson 46: Units of Measure",
                     "This lesson ends Topic 4: Geometry, and the Topic 4 quiz comes before Lesson 46. Topic 5 begins with metric units of length, area, volume, mass and capacity, and converting between them.")]
HTML = lesson(N, "Circle Theorems II", "Topic 4: Geometry &middot; Lesson 45", parts)
