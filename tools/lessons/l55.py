import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 55
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 55.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="6.5", name="Non-right-angled triangles", page="52 (Extended)",
    core=[],
    ext=[("Use the sine and cosine rules in calculations involving lengths and angles for any triangle.", "Includes problems involving obtuse angles and the ambiguous case."),
         ("Use the formula area of triangle = ½ab sin C.", "The sine and cosine rules and the formula for area of a triangle are given in the List of formulas.")],
    extra_note="E6.5 is Extended content only. The three formulas are given in the exam; you must choose the right one.")],
    p("You need Lesson 52 (sin, cos and tan), Lesson 54 (sin x = k has two solutions between 0° and 180°: x and 180° − x) and Lesson 43 (angles in a triangle add up to 180°). You should also know:") +
    ul(["how to rearrange a formula such as b/sin 60° = 8/sin 40°"]))

intro = card(h2("Introduction") +
    p("SOH CAH TOA only works in right-angled triangles. Surveyors, navigators and engineers often have triangles with no right angle at all. For those, there are two rules, the <strong>sine rule</strong> and the <strong>cosine rule</strong>, and a formula for the area.") +
    p("In this lesson you will decide which rule to use, find missing sides and angles (including obtuse angles), find areas, and meet the ambiguous case, where the information fits two different triangles."))

s1 = card(h2("1. The Sine Rule") +
    p("Label the triangle so that side <strong>a</strong> is opposite angle <strong>A</strong>, b opposite B and c opposite C.") +
    fig("fig55-1-labels.png", 1, "Side a is opposite angle A, side b opposite B and side c opposite C.",
        "A triangle with vertices A, B and C. Side a is opposite A, side b is opposite B, side c is opposite C. Beside it: a over sin A equals b over sin B equals c over sin C; a squared equals b squared plus c squared minus 2bc cos A; area equals one half ab sin C.", 720) +
    formula("a/sin A = b/sin B = c/sin C &nbsp;&nbsp;&nbsp; or &nbsp;&nbsp;&nbsp; sin A/a = sin B/b = sin C/c",
            "Use it when you know a side and the angle opposite it (a matching pair), plus one more side or angle.") +
    worked(1, p("(a) In triangle ABC, A = 40°, B = 60° and a = 8 cm. Find b. (b) In triangle PQR, P = 40°, p = 12 cm and q = 9 cm. Find angle Q."),
           p("(a) b/sin 60° = 8/sin 40°, so b = 8 × sin 60° ÷ sin 40° = <strong>10.8 cm</strong> (3 s.f.).") +
           p("(b) sin Q/9 = sin 40°/12, so sin Q = 9 × sin 40° ÷ 12 = 0.4820…, Q = <strong>28.8°</strong>.") +
           p("Check (a): the larger angle B is opposite the longer side b ✓. (b): Q &lt; P because q &lt; p ✓.", "color:#4A5568;")) +
    note("Take care", "Put the unknown on top: use a/sin A for a side and sin A/a for an angle."))

s2 = card(h2("2. The Cosine Rule") +
    formula("a² = b² + c² − 2bc cos A &nbsp;&nbsp;&nbsp; cos A = (b² + c² − a²) ÷ 2bc",
            "Use it when you know two sides and the angle between them (to find the third side), or all three sides (to find an angle).") +
    worked(2, p("(a) In triangle ABC, a = 7 cm, b = 5 cm and C = 75°. Find c. (b) Triangle PQR has p = 7 cm, q = 9 cm and r = 11 cm. Find the largest angle."),
           p("(a) c² = 7² + 5² − 2 × 7 × 5 × cos 75° = 74 − 18.117… = 55.88…, so c = <strong>7.48 cm</strong>.") +
           p("(b) The largest angle is opposite the longest side, R. cos R = (7² + 9² − 11²) ÷ (2 × 7 × 9) = 9/126, R = <strong>85.9°</strong>.") +
           p("Check (a): c is between |7 − 5| and 7 + 5 ✓.", "color:#4A5568;")) +
    worked(3, p("A triangle has sides 5 cm, 6 cm and 10 cm. Find its largest angle."),
           p("cos θ = (5² + 6² − 10²) ÷ (2 × 5 × 6) = (25 + 36 − 100) ÷ 60 = −0.65.") +
           p("θ = cos⁻¹(−0.65) = <strong>130.5°</strong>, an obtuse angle.") +
           p("Check: a negative cosine always means an obtuse angle, and the calculator gives it directly ✓.", "color:#4A5568;")) +
    note("Take care", "Work out 2bc cos A as one term, then subtract. Typing b² + c² − 2bc then × cos A gives the wrong answer."))

s3 = card(h2("3. Area of a Triangle") +
    formula("Area = ½ab sin C", "a and b are two sides and C is the angle <strong>between</strong> them.") +
    worked(4, p("(a) Find the area of triangle ABC with a = 6 cm, b = 8 cm and C = 50°. (b) A triangle has sides 8 cm and 10 cm and area 30 cm². Find the acute angle between those sides."),
           p("(a) Area = ½ × 6 × 8 × sin 50° = <strong>18.4 cm²</strong>.") +
           p("(b) ½ × 8 × 10 × sin θ = 30, so sin θ = 0.75 and θ = <strong>48.6°</strong>. (The obtuse angle 131.4° would give the same area.)") +
           p("Check (a): it is less than ½ × 6 × 8 = 24, the area when C = 90° ✓.", "color:#4A5568;")))

s4 = card(h2("4. The Ambiguous Case") +
    p("When you use the sine rule to find an <strong>angle</strong>, sin B = k has two answers between 0° and 180°: B and 180° − B (Lesson 54). Both may give a valid triangle.") +
    fig("fig55-2-ambiguous.png", 2, "With A = 30°, b = 8 and a = 5, side a can swing to two positions, B₁ and B₂.",
        "Triangle with angle A of 30 degrees and side AC of 8. A side of length 5 from C can meet the base line at two points: B1 (making an obtuse angle, orange triangle) and B2 (making an acute angle, blue triangle). A dashed arc of radius 5 centred at C cuts the base line at both points. Note: B equals 53.1 or 126.9 degrees.", 720) +
    worked(5, p("Investigate the number of possible triangles: (a) a = 5 cm, b = 8 cm, A = 30°; (b) x = 7 cm, y = 4 cm, Y = 35°."),
           p("(a) sin B = 8 × sin 30° ÷ 5 = 0.8, so B = 53.1° or 180° − 53.1° = 126.9°. Then C = 96.9° or 23.1°, both positive: <strong>two triangles</strong>.") +
           p("(b) sin X = 7 × sin 35° ÷ 4 = 1.004, which is more than 1. No angle has this sine: <strong>no triangle</strong>.") +
           p("Check (a): for each value of B, A + B &lt; 180° ✓.", "color:#4A5568;")) +
    note("Take care", "Only check for a second answer when finding an angle with the sine rule. The cosine rule never has this problem."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Use the sine rule whenever there is no right angle.&rdquo;",
     "The sine rule needs a <strong>matching pair</strong> (a side and its opposite angle). With two sides and the angle between them, or three sides, use the <strong>cosine rule</strong>."),
    ("&ldquo;sin⁻¹ gives the only possible angle.&rdquo;",
     "It gives an acute angle; 180° minus that angle has the same sine and may also fit (the ambiguous case).")])

apps = applications([
    ("Surveying", "Surveyors measure one baseline and two angles, then use the sine rule to find distances to far points (triangulation)."),
    ("Navigation", "Ships and aircraft combine two legs of a journey at an angle using the cosine rule."),
    ("Land area", "The area of a triangular field with two measured sides and the angle between them is ½ab sin C."),
    ("Engineering", "Forces in roof trusses and cranes form non-right-angled triangles.")])

summ = summary([
    "Label side a opposite angle A, and so on.",
    "Sine rule a/sin A = b/sin B = c/sin C: use with a matching side-angle pair.",
    "Cosine rule a² = b² + c² − 2bc cos A: use with two sides and the included angle, or three sides.",
    "Area = ½ab sin C, where C is between sides a and b.",
    "Ambiguous case: finding an angle with the sine rule may give two triangles (θ and 180° − θ), or none if sin θ &gt; 1."])

prac = practice([
    (p("Triangle ABC: A = 30°, B = 70°, a = 5 cm. Find b and c."),
     "b = 5 sin 70°/sin 30° = <strong>9.40 cm</strong>; C = 80°, c = 5 sin 80°/sin 30° = <strong>9.85 cm</strong>"),
    (p("Triangle XYZ: x = 8 cm, y = 10 cm, Z = 60°. Find z."),
     "z² = 64 + 100 − 160 cos 60° = 84, z = <strong>9.17 cm</strong>"),
    (p("Triangle DEF: d = 6 cm, e = 4 cm, F = 45°. Find f, then angle E."),
     "f² = 36 + 16 − 48 cos 45° = 18.06…, f = <strong>4.25 cm</strong>; sin E = 4 sin 45°/4.25, E = <strong>41.7°</strong>"),
    (p("Find the area of triangle ABC with a = 12 cm, b = 10 cm and C = 55°, and of triangle XYZ with x = 8 cm, y = 6 cm and Z = 70°."),
     "<strong>49.1 cm²</strong> and <strong>22.6 cm²</strong>"),
    (p("Triangle PQR has PQ = 9 cm, QR = 7 cm and angle P = 40°. Find the two possible sizes of angle R."),
     "sin R = 9 sin 40°/7 = 0.826…, R = <strong>55.7°</strong> or <strong>124.3°</strong>")])

book = bookrefs([{'section': 'Section 6.5 <em>The sine rule</em>', 'pages': '225&ndash;226', 'examples': 'Worked examples on pages 225 and 226', 'exercise': 'Section 6.5, Exercise 9 (page 226)'},
                 {'section': 'Section 6.6 <em>The cosine rule</em>', 'pages': '227&ndash;230', 'examples': 'Worked examples on pages 228 and 229', 'exercise': 'Section 6.6, Exercises 10 and 11 (pages 228 and 230)'}])
res = resources(book, "E6.5", "52 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 56: Pythagoras&rsquo; Theorem and Trigonometry in 3D",
                     "(Extended) You will use Pythagoras and trigonometry in cuboids, prisms and pyramids, including the angle between a line and a plane.")]
HTML = lesson(N, "Non-right-angled Triangles", "Topic 6: Trigonometry &middot; Lesson 55", parts)
