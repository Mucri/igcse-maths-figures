import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 48
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 48.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="5.3", name="Circles, arcs and sectors", page="25 (Core) and 49 (Extended)",
    core=[("Carry out calculations involving the circumference and area of a circle.", "Answers may be asked for in terms of π. Formulas are given in the List of formulas."),
          ("Carry out calculations involving arc length and sector area as fractions of the circumference and area of a circle, where the sector angle is a factor of 360°.", "")],
    ext=[("Carry out calculations involving the circumference and area of a circle.", "Answers may be asked for in terms of π. Formulas are given in the List of formulas."),
         ("Carry out calculations involving arc length and sector area as fractions of the circumference and area of a circle.", "Includes minor and major sectors.")],
    extra_note="Core sector angles are factors of 360° (e.g. 30°, 45°, 60°, 90°, 120°). Extended uses any angle, and major sectors.")],
    p("You need Lesson 38 (radius, diameter, arc, sector) and Lesson 9 (rounding to 3 significant figures). You should also know:") +
    ul(["how to use the π key on your calculator", "how to simplify a fraction such as 60/360 = 1/6"]))

intro = card(h2("Introduction") +
    p("Wheels, pizzas, running tracks and clock faces are all circles or parts of circles. The number <strong>π</strong> (pi, about 3.142) links the distance around a circle to its diameter, and it appears in every circle formula.") +
    p("In this lesson you will calculate the circumference and area of a circle, then the arc length and area of a sector as a fraction of the whole circle. You will also give exact answers in terms of π."))

s1 = card(h2("1. Circumference of a Circle") +
    fig("fig48-1-circle.png", 1, "Radius, diameter and circumference, with the two circle formulas.",
        "A circle with a red radius r from the centre and an orange diameter d through the centre; the green edge is the circumference. Beside it: circumference C equals 2 pi r equals pi d; area A equals pi r squared; pi is about 3.142.", 720) +
    formula("C = 2πr = πd") +
    worked(1, p("(a) A circle has a radius of 8 cm. Find its circumference in terms of π. (b) Find the circumference of a circle with a diameter of 12 cm, correct to 3 significant figures. (c) A circle has a circumference of 20π cm. Find its radius."),
           p("(a) C = 2 × π × 8 = <strong>16π cm</strong>.") +
           p("(b) C = π × 12 = 37.699… = <strong>37.7 cm</strong>.") +
           p("(c) 2πr = 20π, so r = <strong>10 cm</strong>.") +
           p("Check (b): about 3 × 12 = 36, close to 37.7 ✓.", "color:#4A5568;")) +
    note("Take care", "Check whether you are given the radius or the diameter. Using the diameter in 2πr doubles the answer."))

s2 = card(h2("2. Area of a Circle") +
    formula("A = πr²", "Square the radius first, then multiply by π.") +
    worked(2, p("(a) Find the area of a circle with radius 8 cm, in terms of π. (b) Calculate the area of a circle with a radius of 5 cm, to 3 s.f. (c) A circle has area 50 cm². Find its radius."),
           p("(a) A = π × 8² = <strong>64π cm²</strong>.") +
           p("(b) A = π × 5² = 25π = 78.539… = <strong>78.5 cm²</strong>.") +
           p("(c) πr² = 50, so r² = 50 ÷ π = 15.915…, r = √15.915… = <strong>3.99 cm</strong>.") +
           p("Check (c): π × 3.99² = 50.0 ✓.", "color:#4A5568;")) +
    note("Take care", "πr² means π × r × r, not (πr)² and not 2πr. On a calculator, type π × 5 x² or π × 5 ^ 2."))

s3 = card(h2("3. Arc Length and Sector Area") +
    p("A <strong>sector</strong> is a &ldquo;slice&rdquo; of a circle between two radii; its curved edge is an <strong>arc</strong>. A sector with angle θ is the fraction θ/360 of the whole circle.") +
    fig("fig48-2-sector.png", 2, "A minor sector with angle θ and its arc. The rest of the circle is the major sector.",
        "A circle with a small orange minor sector of angle theta at the centre; its curved edge, the minor arc, is red. The rest of the circle is the blue major sector. Beside it: arc length equals theta over 360 times 2 pi r; sector area equals theta over 360 times pi r squared; for the major sector use 360 minus theta.", 720) +
    formula("arc length = (θ/360) × 2πr &nbsp;&nbsp;&nbsp; sector area = (θ/360) × πr²") +
    worked(3, p("A sector has radius 6 cm and angle 60°. Find (a) the arc length, (b) the sector area, (c) the perimeter of the sector, giving (a) and (b) in terms of π."),
           p("60/360 = 1/6 of the circle.") +
           p("(a) Arc = (1/6) × 2π × 6 = <strong>2π cm</strong>. &nbsp;(b) Area = (1/6) × π × 36 = <strong>6π cm²</strong>.") +
           p("(c) Perimeter = arc + two radii = 2π + 12 = <strong>18.3 cm</strong> (3 s.f.).") +
           p("Check: six of these sectors make the whole circle: 6 × 6π = 36π = π × 6² ✓.", "color:#4A5568;")) +
    note("Take care", "The perimeter of a sector includes the <strong>two radii</strong> as well as the arc."))

s4 = card(h2("4. Working Backwards and Major Sectors (Extended)") +
    p("Use the formulas as equations to find the angle or the radius. For a <strong>major sector</strong>, the angle is 360° − θ.") +
    worked(4, p("A sector has an arc length of 5π cm and a radius of 10 cm. Find the sector angle."),
           p("(θ/360) × 2π × 10 = 5π, so (θ/360) × 20π = 5π.") +
           p("θ/360 = 5π ÷ 20π = 1/4, so θ = <strong>90°</strong>.") +
           p("Check: a quarter of the circumference 20π is 5π ✓.", "color:#4A5568;")) +
    worked(5, p("(Extended) A circle has radius 9 cm. A minor sector has angle 80°. Find the area of the major sector, to 3 s.f."),
           p("Major sector angle = 360° − 80° = 280°.") +
           p("Area = (280/360) × π × 9² = (7/9) × 81π = 63π = <strong>198 cm²</strong>.") +
           p("Check: minor sector = (80/360) × 81π = 18π, and 18π + 63π = 81π, the whole circle ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Area = 2πr and circumference = πr².&rdquo;",
     "Circumference is a <strong>length</strong>, 2πr (one r). Area has <strong>squared</strong> units, so it needs r²: πr²."),
    ("&ldquo;The perimeter of a sector is just the arc length.&rdquo;",
     "A sector is bounded by the arc <strong>and two radii</strong>, so perimeter = arc + 2r.")])

apps = applications([
    ("Wheels and distance", "One turn of a wheel moves it forward one circumference; bicycle computers use this to measure distance."),
    ("Food and packaging", "Pizza slices and cake portions are sectors; their area tells you how much you get."),
    ("Sport", "Running tracks have semicircular ends, so lanes are staggered using the circumference formula."),
    ("Engineering", "Sprinklers water a sector of lawn; the area depends on the angle they turn through.")])

summ = summary([
    "Circumference C = 2πr = πd; area A = πr².",
    "Arc length = (θ/360) × 2πr; sector area = (θ/360) × πr².",
    "Perimeter of a sector = arc length + 2r.",
    "Exact answers are left in terms of π; otherwise round to 3 s.f.",
    "Extended: major sector angle = 360° − θ; rearrange the formulas to find r or θ."])

prac = practice([
    (p("Find the circumference of a circle with a diameter of 12 cm. Give your answer in terms of π."),
     "<strong>12π cm</strong> (37.7 cm)"),
    (p("Calculate the area of a circle with a radius of 5 cm, in terms of π."),
     "<strong>25π cm²</strong> (78.5 cm²)"),
    (p("Find the arc length of a sector with a radius of 8 cm and a sector angle of 90°."),
     "(1/4) × 16π = <strong>4π cm</strong> (12.6 cm)"),
    (p("Calculate the area of a sector with a radius of 10 cm and a sector angle of 120°."),
     "(1/3) × 100π = <strong>100π/3 cm²</strong> (104.7… ≈ 105 cm²)"),
    (p("A sector of a circle has an arc length of 5π cm and a radius of 10 cm. Find the sector angle."),
     "(θ/360) × 20π = 5π, so θ = <strong>90°</strong>")])

book = bookrefs([{'section': 'Section 3.2 <em>The circle</em>', 'pages': '108&ndash;111', 'examples': 'Worked examples on pages 109 and 110', 'exercise': 'Section 3.2, Exercises 3 and 4 (pages 109 and 110)'},
                 {'section': 'Section 3.3 <em>Arc length and sector area</em>', 'pages': '112&ndash;114', 'examples': 'Worked examples on page 113', 'exercise': 'Section 3.3, Exercise 5 (page 113)'}])
res = resources(book, "C5.3 / E5.3", "25 (Core) and 49 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 49: Surface Area and Volume",
                     "You will calculate the surface area and volume of cuboids, prisms, cylinders, spheres, pyramids and cones.")]
HTML = lesson(N, "Circles, Arcs and Sectors", "Topic 5: Mensuration &middot; Lesson 48", parts)
