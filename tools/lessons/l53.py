import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 53
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 53.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="6.3", name="Exact trigonometric values", page="51 (Extended)",
    core=[],
    ext=[("Know the exact values of sin x and cos x for x = 0°, 30°, 45°, 60° and 90°.", ""),
         ("Know the exact values of tan x for x = 0°, 30°, 45° and 60°.", "")],
    extra_note="E6.3 is Extended content only. These values are not in the List of formulas: learn them, or learn how to rebuild them from the two triangles in Section 1.")],
    p("You need Lesson 52 (sin, cos and tan), Lesson 51 (Pythagoras&rsquo; theorem) and Lesson 17 (surds, including rationalising a denominator). You should also know:") +
    ul(["that an equilateral triangle has three 60° angles", "that √3 × √3 = 3 and 1/√2 = √2/2"]))

intro = card(h2("Introduction") +
    p("A calculator gives sin 60° = 0.8660254… but that is only an approximation. The <strong>exact</strong> value is √3/2. In a non-calculator question, or when an answer must be exact, you need these values by heart.") +
    p("In this lesson you will build the exact values from two special triangles, collect them in a table, and use them to find exact lengths and angles."))

s1 = card(h2("1. Two Special Triangles") +
    fig("fig53-1-special-triangles.png", 1, "Left: half of an equilateral triangle of side 2 gives the 30° and 60° values. Right: an isosceles right-angled triangle gives the 45° values.",
        "Left: an equilateral triangle of side 2 cut in half by a dashed height; the orange half is a right-angled triangle with hypotenuse 2, base 1, height root 3, and angles 30 and 60 degrees. Right: a green right-angled triangle with two sides of 1, hypotenuse root 2, and two 45 degree angles.", 720) +
    p("<strong>30° and 60°</strong>: cut an equilateral triangle of side 2 in half. The base is 1 and the hypotenuse is 2, so by Pythagoras the height is √(2² − 1²) = √3.") +
    p("<strong>45°</strong>: a right-angled triangle with two sides of 1 has two 45° angles, and hypotenuse √(1² + 1²) = √2.") +
    worked(1, p("Use the triangles in Figure 53.1 to find sin 30°, cos 30° and tan 45°."),
           p("In the 30-60-90 triangle, from the 30° angle: opposite = 1, adjacent = √3, hypotenuse = 2.") +
           p("sin 30° = 1/2, cos 30° = <strong>√3/2</strong>, and from the 45° triangle tan 45° = 1/1 = <strong>1</strong>.") +
           p("Check: calculator sin 30° = 0.5 and cos 30° = 0.866… = √3 ÷ 2 ✓.", "color:#4A5568;")))

s2 = card(h2("2. The Table of Exact Values") +
    table(["x", "0°", "30°", "45°", "60°", "90°"],
          [["sin x", "0", "1/2", "√2/2", "√3/2", "1"],
           ["cos x", "1", "√3/2", "√2/2", "1/2", "0"],
           ["tan x", "0", "√3/3 (= 1/√3)", "1", "√3", "not defined"]]) +
    p("Patterns that help you remember: sin goes up 0, 1/2, √2/2, √3/2, 1 (or √0/2, √1/2, √2/2, √3/2, √4/2), and cos is the same list backwards. tan x = sin x ÷ cos x.") +
    fig("fig53-2-unit-circle.png", 2, "On a circle of radius 1, the point at angle θ is (cos θ, sin θ). This gives the values for 0° and 90°.",
        "A circle of radius 1 centred at the origin. A radius at angle theta from the positive x-axis ends at the point labelled cos theta, sin theta; the green horizontal distance is cos theta and the red vertical distance is sin theta. Notes: at 0 degrees the point is (1, 0), so cos 0 = 1 and sin 0 = 0; at 90 degrees the point is (0, 1), so cos 90 = 0 and sin 90 = 1.", 720) +
    note("Take care", "tan 90° is not defined: the adjacent side (cos 90°) is 0, and you cannot divide by 0. That is why the syllabus lists tan only up to 60°."))

s3 = card(h2("3. Exact Calculations") +
    worked(2, p("Find the exact value of (a) sin 60° + cos 30°, (b) 2 sin 45° cos 45°, (c) tan² 60° − tan² 30°."),
           p("(a) √3/2 + √3/2 = <strong>√3</strong>.") +
           p("(b) 2 × (√2/2) × (√2/2) = 2 × 2/4 = <strong>1</strong>.") +
           p("(c) (√3)² − (1/√3)² = 3 − 1/3 = <strong>8/3</strong>.") +
           p("Check (a): 0.866 + 0.866 = 1.732 = √3 ✓.", "color:#4A5568;")) +
    worked(3, p("(a) A right-angled triangle has hypotenuse 8 cm and an angle of 60°. Find the exact length of the side opposite the 60°. (b) A ramp rises at 30° and has horizontal length 6 m. Find the exact height of the ramp."),
           p("(a) O = 8 × sin 60° = 8 × √3/2 = <strong>4√3 cm</strong>.") +
           p("(b) h = 6 × tan 30° = 6 × √3/3 = <strong>2√3 m</strong>.") +
           p("Check (b): 2√3 = 3.46, and calculator 6 × tan 30° = 3.46 ✓.", "color:#4A5568;")) +
    note("Take care", "Simplify surds fully and rationalise: 6/√3 = 6√3/3 = 2√3."))

s4 = card(h2("4. Finding Angles from Exact Values") +
    p("If a ratio is one of the exact values, read the angle from the table, for 0° ≤ θ ≤ 90°.") +
    worked(4, p("Find θ, where 0° ≤ θ ≤ 90°: (a) tan θ = √3, (b) 2 cos θ = √2, (c) sin θ = 1."),
           p("(a) tan 60° = √3, so θ = <strong>60°</strong>.") +
           p("(b) cos θ = √2/2, so θ = <strong>45°</strong>.") +
           p("(c) sin 90° = 1, so θ = <strong>90°</strong>.") +
           p("Check (b): calculator cos⁻¹(0.7071) = 45° ✓.", "color:#4A5568;")) +
    worked(5, p("In triangle ABC, angle B = 90°, AB = 5 cm and BC = 5√3 cm. Find angle BAC without a calculator."),
           p("From A: opposite = BC = 5√3, adjacent = AB = 5. tan(BAC) = 5√3/5 = √3.") +
           p("So angle BAC = <strong>60°</strong>.") +
           p("Check: AC = √(25 + 75) = 10 = 2 × AB, matching the 1 : √3 : 2 triangle ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;sin 60° = 1/2 and sin 30° = √3/2.&rdquo;",
     "It is the other way round. sin increases with the angle, so sin 30° is the smaller value: sin 30° = 1/2 and sin 60° = √3/2."),
    ("&ldquo;tan 90° = 1 because sin 90° = 1.&rdquo;",
     "tan 90° = sin 90° ÷ cos 90° = 1 ÷ 0, which is <strong>not defined</strong>.")])

apps = applications([
    ("Engineering drawing", "30° and 60° set squares and isometric paper rely on the 1 : √3 : 2 triangle."),
    ("Architecture", "Roofs and ramps at 30° or 45° have heights that can be written exactly with surds."),
    ("Physics", "Forces at 30°, 45° and 60° are split into exact horizontal and vertical parts."),
    ("Computer graphics", "Rotations by 30°, 45° and 60° use these exact values to avoid rounding errors.")])

summ = summary([
    "Half an equilateral triangle of side 2 has sides 1, √3, 2 and angles 30°, 60°, 90°.",
    "An isosceles right-angled triangle has sides 1, 1, √2 and angles 45°, 45°, 90°.",
    "sin: 0, 1/2, √2/2, √3/2, 1 for 0°, 30°, 45°, 60°, 90°; cos is the reverse.",
    "tan: 0, √3/3, 1, √3 for 0°, 30°, 45°, 60°; tan 90° is not defined.",
    "Give exact answers as simplified surds; read angles back from the table."])

prac = practice([
    (p("Find the exact value of sin 60° + cos 30°."),
     "√3/2 + √3/2 = <strong>√3</strong>"),
    (p("If tan θ = √3, find θ, where 0° ≤ θ ≤ 90°."),
     "<strong>θ = 60°</strong>"),
    (p("Find the exact value of cos² 45° + sin² 30°."),
     "1/2 + 1/4 = <strong>3/4</strong>"),
    (p("A right-angled triangle has hypotenuse 10 cm and an angle of 45°. Find the exact length of each shorter side."),
     "10 × √2/2 = <strong>5√2 cm</strong>"),
    (p("Solve 2 sin θ − 1 = 0 for 0° ≤ θ ≤ 90°."),
     "sin θ = 1/2, so <strong>θ = 30°</strong>")])

book = bookrefs([{'section': 'Section 6.4 <em>Sine, cosine and tangent for any angle</em>', 'pages': '222&ndash;224', 'examples': '', 'exercise': 'Section 6.4, Exercise 8 (page 224)'},
                 {'section': 'Section 1.2 <em>Number facts and sequences</em> (surds)', 'pages': '9&ndash;10', 'examples': '', 'exercise': ''}])
res = resources(book, "E6.3", "51 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 54: Trigonometric Functions",
                     "(Extended) You will sketch the graphs of y = sin x, y = cos x and y = tan x for 0° ≤ x ≤ 360°, and use them to solve trigonometric equations.")]
HTML = lesson(N, "Exact Trigonometric Values", "Topic 6: Trigonometry &middot; Lesson 53", parts)
