import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 52
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 52.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="6.2", name="Right-angled triangles", page="27 (Core) and 51 (Extended)",
    core=[("Know and use the sine, cosine and tangent ratios for acute angles in calculations involving sides and angles of a right-angled triangle.",
           "Angles will be given in degrees and answers should be written in degrees, with decimals correct to one decimal place."),
          ("Solve problems in two dimensions using Pythagoras&rsquo; theorem and trigonometry.", "Knowledge of bearings may be required.")],
    ext=[("Statements 1 and 2 as Core.", ""),
         ("Know that the perpendicular distance from a point to a line is the shortest distance to the line.", ""),
         ("Carry out calculations involving angles of elevation and depression.", "")],
    extra_note="Extended adds statements 3 and 4 (Section 4). Core candidates meet angles of elevation in context too.")],
    p("You need Lesson 51 (Pythagoras&rsquo; theorem), Lesson 40 (bearings) and Lesson 22 (solving equations). You should also know:") +
    ul(["how to set your calculator to <strong>degrees</strong> (D or DEG on the screen)", "how to use the sin⁻¹, cos⁻¹ and tan⁻¹ keys (usually SHIFT + sin, cos, tan)"]))

intro = card(h2("Introduction") +
    p("Pythagoras&rsquo; theorem links the three sides of a right-angled triangle, but it says nothing about the angles. <strong>Trigonometry</strong> does: the ratios sine, cosine and tangent connect an angle to the lengths of two sides.") +
    p("In this lesson you will label the sides, choose the right ratio, find missing sides and angles, and solve problems with bearings. Extended candidates will add angles of elevation and depression and the shortest distance from a point to a line."))

s1 = card(h2("1. Sine, Cosine and Tangent") +
    p("Label the sides from the point of view of the angle θ you are using:") +
    fig("fig52-1-sides.png", 1, "The hypotenuse is opposite the right angle; the opposite side is opposite θ; the adjacent side is next to θ.",
        "A right-angled triangle with angle theta at the bottom left and the right angle at the bottom right. The red hypotenuse is the sloping side; the orange opposite side is the vertical side across from theta; the green adjacent side is the horizontal side next to theta. Beside it: sin theta equals O over H, cos theta equals A over H, tan theta equals O over A, SOH CAH TOA.", 720) +
    formula("sin θ = O/H &nbsp;&nbsp;&nbsp; cos θ = A/H &nbsp;&nbsp;&nbsp; tan θ = O/A", "Remember: SOH CAH TOA.") +
    p("To choose a ratio, tick the two sides that are involved (the one you know and the one you want), then pick the ratio that uses exactly those two.") +
    note("Take care", "Opposite and adjacent depend on <strong>which angle</strong> you are using. The hypotenuse never changes."))

s2 = card(h2("2. Finding a Missing Side") +
    worked(1, p("(a) A right-angled triangle has an angle of 30° and hypotenuse 10 cm. Find the side opposite the 30° angle. (b) A ladder makes an angle of 60° with the ground and its foot is 2 m from the wall. Find the length of the ladder. (c) In a right-angled triangle, an angle is 38° and the side adjacent to it is 7 cm. Find the opposite side."),
           p("(a) O and H: sin 30° = O/10, so O = 10 × sin 30° = 10 × 0.5 = <strong>5 cm</strong>.") +
           p("(b) A = 2 and H = ladder: cos 60° = 2/L, so L = 2 ÷ cos 60° = 2 ÷ 0.5 = <strong>4 m</strong>.") +
           p("(c) O and A: tan 38° = O/7, so O = 7 × tan 38° = <strong>5.47 cm</strong> (3 s.f.).") +
           p("Check (b): the ladder (hypotenuse) is longer than the 2 m base ✓.", "color:#4A5568;")) +
    note("Take care", "If the unknown is on the <strong>top</strong> of the fraction, multiply. If it is on the <strong>bottom</strong>, divide: L = 2 ÷ cos 60°, not 2 × cos 60°."))

s3 = card(h2("3. Finding a Missing Angle and Using Bearings") +
    p("If you know two sides, work out the ratio and then use the inverse key: θ = tan⁻¹(O/A), and so on. Give angles to 1 decimal place.") +
    worked(2, p("(a) In a right-angled triangle, the side opposite angle B is 8 cm and the adjacent side is 6 cm. Find angle B. (b) The hypotenuse is 9 cm and the side opposite angle x is 5 cm. Find x."),
           p("(a) tan B = 8/6, so B = tan⁻¹(8/6) = <strong>53.1°</strong>.") +
           p("(b) sin x = 5/9, so x = sin⁻¹(5/9) = <strong>33.7°</strong>.") +
           p("Check (a): 8 &gt; 6, so B should be more than 45° ✓.", "color:#4A5568;")) +
    fig("fig52-3-bearing-shortest.png", 2, "Left: a journey 10 km east then 8 km north; the bearing is measured clockwise from north. Right: the perpendicular from P is the shortest distance to the line.",
        "Left: a north line at the start point; the ship goes 10 km east and then 8 km north; a red dashed line joins start to finish; an orange arc shows the bearing measured clockwise from north to the dashed line. Right: a point P above a horizontal line; a red perpendicular from P to the line is marked shortest, and two grey dashed slanting lines from P to the line are longer.", 720) +
    worked(3, p("A ship sails 10 km due east and then 8 km due north. Find (a) its distance from the start, (b) its bearing from the start."),
           p("(a) d = √(10² + 8²) = √164 = <strong>12.8 km</strong>.") +
           p("(b) The angle north of east is tan⁻¹(8/10) = 38.7°. The bearing is measured clockwise from north: 90° − 38.7° = 51.3°, so the bearing is <strong>051.3°</strong>.") +
           p("Check: the ship is north-east of the start, so the bearing is between 000° and 090° ✓.", "color:#4A5568;")))

s4 = card(h2("4. Elevation, Depression and Shortest Distance (Extended)") +
    p("An <strong>angle of elevation</strong> is measured <strong>up</strong> from the horizontal to a line of sight. An <strong>angle of depression</strong> is measured <strong>down</strong> from the horizontal. The angle of depression from A to B equals the angle of elevation from B to A (alternate angles).") +
    fig("fig52-2-elevation-depression.png", 3, "Left: the angle of elevation of the top of a tree. Right: the angle of depression of a boat from the top of a cliff.",
        "Left: a tree on level ground; an orange line of sight from a point on the ground to the top of the tree makes the angle of elevation with the horizontal ground. Right: a cliff with a dashed horizontal line from its top; an orange line of sight down to a boat on the sea makes the angle of depression with the horizontal.", 720) +
    worked(4, p("(a) A tree casts a shadow 15 m long. The angle of elevation of the sun is 30°. Find the height of the tree. (b) From the top of an 80 m cliff, the angle of depression of a boat is 25°. How far is the boat from the foot of the cliff?"),
           p("(a) tan 30° = h/15, so h = 15 × tan 30° = <strong>8.66 m</strong>.") +
           p("(b) The angle of elevation of the cliff top from the boat is also 25°. tan 25° = 80/d, so d = 80 ÷ tan 25° = <strong>172 m</strong>.") +
           p("Check (b): a small angle means the boat is far away compared with the cliff height ✓.", "color:#4A5568;")) +
    p("The <strong>shortest distance</strong> from a point to a line is along the <strong>perpendicular</strong> (Figure 52.2). Any slanting line to the line is a hypotenuse, so it is longer.") +
    worked(5, p("(Extended) A straight road runs past a house H. A point R on the road is 12 km from H, and the angle between HR and the road is 52°. Find the shortest distance from the house to the road."),
           p("The shortest distance is the perpendicular HF, opposite the 52° angle in right-angled triangle HFR, with hypotenuse HR = 12 km.") +
           p("HF = 12 × sin 52° = <strong>9.46 km</strong>.") +
           p("Check: 9.46 &lt; 12, so it is shorter than HR ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The opposite side is always the vertical side.&rdquo;",
     "The opposite side is the one <strong>across from the angle you are using</strong>. If you use the other acute angle, opposite and adjacent swap."),
    ("&ldquo;sin⁻¹ means 1 ÷ sin.&rdquo;",
     "sin⁻¹ is the <strong>inverse</strong>: it turns a ratio back into an angle. Use SHIFT + sin, and make sure the calculator is in degrees.")])

apps = applications([
    ("Surveying", "Surveyors measure an angle of elevation and a distance to find the height of a building or mountain."),
    ("Navigation", "Pilots and sailors combine trigonometry with bearings to plot a course."),
    ("Construction", "The pitch of a roof or the slope of a ramp is an angle found with tan."),
    ("Physics", "Forces and velocities are split into horizontal and vertical parts using sin and cos.")])

summ = summary([
    "Label H (opposite the right angle), O (opposite θ) and A (next to θ).",
    "sin θ = O/H, cos θ = A/H, tan θ = O/A (SOH CAH TOA).",
    "Missing side: multiply or divide by the ratio; missing angle: use sin⁻¹, cos⁻¹ or tan⁻¹ and give 1 d.p.",
    "Bearings are measured clockwise from north as three figures.",
    "Extended: elevation is up, depression is down, both from the horizontal; the perpendicular is the shortest distance to a line."])

prac = practice([
    (p("A right-angled triangle has an angle of 45° and the hypotenuse is 12 cm. Find the length of the other two sides."),
     "12 × sin 45° = 12 × cos 45° = <strong>8.49 cm</strong> each"),
    (p("A tree casts a shadow 15 m long. If the angle of elevation of the sun is 30°, find the height of the tree."),
     "15 × tan 30° = <strong>8.66 m</strong>"),
    (p("A ship sails 10 km due east and then 8 km due north. Find the distance and bearing of the ship from its starting point."),
     "√164 = <strong>12.8 km</strong>; bearing 90° − tan⁻¹(0.8) = <strong>051.3°</strong>"),
    (p("In a right-angled triangle, the hypotenuse is 12 cm and an angle is 52°. Find the side adjacent to the 52° angle."),
     "12 × cos 52° = <strong>7.39 cm</strong>"),
    (p("A kite string 30 m long makes an angle of 62° with the horizontal ground. How high is the kite?"),
     "30 × sin 62° = <strong>26.5 m</strong>")])

book = bookrefs([{'section': 'Section 6.1 <em>Right-angled triangles</em>', 'pages': '208&ndash;218', 'examples': 'Worked examples on pages 209, 210, 212, 214 and 216', 'exercise': 'Section 6.1, Exercises 1&ndash;5 (pages 209&ndash;217)'}])
res = resources(book, "C6.2 / E6.2", "27 (Core) and 51 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 53: Exact Trigonometric Values",
                     "(Extended) You will learn the exact values of sin, cos and tan for 0°, 30°, 45°, 60° and 90°, and see where they come from.")]
HTML = lesson(N, "Right-angled Triangles", "Topic 6: Trigonometry &middot; Lesson 52", parts)
