import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 56
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 56.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="6.6", name="Pythagoras&rsquo; theorem and trigonometry in 3D", page="52 (Extended)",
    core=[],
    ext=[("Carry out calculations and solve problems in three dimensions using Pythagoras&rsquo; theorem and trigonometry, including calculating the angle between a line and a plane.", "")],
    extra_note="E6.6 is Extended content only.")],
    p("You need Lesson 51 (Pythagoras&rsquo; theorem), Lesson 52 (sin, cos, tan) and Lesson 49 (cuboids, prisms and pyramids). You should also know:") +
    ul(["how to read a 3D diagram: dashed lines are hidden edges", "how to name a vertex with a letter and a line with two letters"]))

intro = card(h2("Introduction") +
    p("How long a pole fits in a box? How steep is the edge of a pyramid? These are 3D questions, but every one of them is solved with a <strong>2D right-angled triangle</strong> hidden inside the solid.") +
    p("In this lesson you will find the right triangle, draw it flat, and use Pythagoras and trigonometry on it. You will learn what the angle between a line and a plane means and how to calculate it."))

s1 = card(h2("1. Lengths in a Cuboid") +
    fig("fig56-1-cuboid.png", 1, "In cuboid ABCDEFGH, the base diagonal AC, the vertical edge CG and the space diagonal AG form a right-angled triangle.",
        "A cuboid ABCDEFGH with base ABCD (AB 5 cm, BC 4 cm) and height 3 cm. The green base diagonal AC, the orange vertical edge CG and the red space diagonal AG form a triangle with a right angle at C. The angle theta at A is between AG and AC.", 760) +
    p("Use Pythagoras <strong>twice</strong>: first on the base to get the base diagonal, then in the vertical triangle to get the space diagonal.") +
    formula("space diagonal of an a × b × c cuboid = √(a² + b² + c²)") +
    worked(1, p("Cuboid ABCDEFGH has AB = 5 cm, BC = 4 cm and CG = 3 cm (Figure 56.1). Find (a) AC, (b) AG."),
           p("(a) Triangle ABC, right angle at B: AC² = 5² + 4² = 41, AC = √41 = <strong>6.40 cm</strong>.") +
           p("(b) Triangle ACG, right angle at C: AG² = 41 + 3² = 50, AG = √50 = 5√2 = <strong>7.07 cm</strong>.") +
           p("Check: √(5² + 4² + 3²) = √50 ✓.", "color:#4A5568;")) +
    note("Take care", "Keep AC² = 41 exactly for the next step. Rounding AC to 6.4 first gives AG = 7.06, which loses accuracy."))

s2 = card(h2("2. The Angle Between a Line and a Plane") +
    p("To find the angle between a line and a plane:") +
    ul(["from the top end of the line, drop a <strong>perpendicular</strong> to the plane (this is the shortest distance to the plane, Lesson 52);",
        "join the foot of the perpendicular to where the line meets the plane: this is the <strong>projection</strong> of the line on the plane;",
        "the angle you want is between the line and its projection, in a right-angled triangle."]) +
    worked(2, p("Find the angle between the diagonal AG and the base ABCD of the cuboid in Figure 56.1."),
           p("G is above C, so the projection of AG on the base is AC. The angle is GAC, in triangle ACG with the right angle at C.") +
           p("tan θ = CG/AC = 3/√41, so θ = <strong>25.1°</strong>.") +
           p("Check: sin θ = 3/√50 gives the same 25.1° ✓.", "color:#4A5568;")) +
    note("Take care", "The angle with the base is <strong>not</strong> angle GAB. Use the projection (AC), which lies in the base directly under the line."))

s3 = card(h2("3. Pyramids") +
    fig("fig56-2-pyramid.png", 2, "In a right pyramid, the apex V is directly above the centre M of the base. Triangle VAM has a right angle at M.",
        "A square-based pyramid VABCD with base side 6 cm and the apex V above the centre M. The red dashed height VM is 4 cm. The green line AM is half the base diagonal. The orange sloping edge VA makes the angle theta with the base at A.", 760) +
    p("In a right pyramid, the apex is above the <strong>centre</strong> of the base. For a sloping edge VA, the right-angled triangle is VAM, where AM is <strong>half the diagonal</strong> of the base.") +
    worked(3, p("A pyramid has a square base of side 6 cm and height 4 cm. Find (a) the length of a sloping edge, (b) the angle between a sloping edge and the base."),
           p("Base diagonal = √(6² + 6²) = √72, so AM = ½√72 = √18 = 3√2 cm.") +
           p("(a) VA² = 18 + 4² = 34, VA = <strong>5.83 cm</strong>.") +
           p("(b) tan θ = 4/√18, θ = <strong>43.3°</strong>.") +
           p("Check: cos θ = √18/√34 gives 43.3° too ✓.", "color:#4A5568;")) +
    note("Take care", "Use half the <strong>diagonal</strong> (3√2 = 4.24 cm), not half the side (3 cm). Half the side gives the angle between a <strong>face</strong> and the base (53.1°), which is a different angle."))

s4 = card(h2("4. Solving 3D Problems") +
    p("Strategy: (1) identify the line or angle you want; (2) find a right-angled triangle that contains it; (3) draw that triangle flat with the lengths you know; (4) find any missing length first, usually on a horizontal face.") +
    worked(4, p("A wedge has a horizontal rectangular base ABCD with AB = 8 cm and BC = 6 cm. F is vertically above C with CF = 5 cm. Find (a) AF, (b) the angle between AF and the base."),
           p("AC² = 8² + 6² = 100, so AC = 10 cm.") +
           p("(a) AF² = 10² + 5² = 125, AF = <strong>11.2 cm</strong>.") +
           p("(b) tan θ = 5/10, θ = <strong>26.6°</strong>.") +
           p("Check: AF is longer than both AC and CF ✓.", "color:#4A5568;")) +
    worked(5, p("A vertical mast PQ is 20 m tall, with Q on level ground. A is 30 m due south of Q and B is 40 m due east of Q. Find (a) AB, (b) the angle of elevation of P from B."),
           p("(a) South and east are perpendicular: AB² = 30² + 40² = 2500, AB = <strong>50 m</strong>.") +
           p("(b) Triangle PQB, right angle at Q: tan θ = 20/40, θ = <strong>26.6°</strong>.") +
           p("Check: the elevation from A, tan⁻¹(20/30) = 33.7°, is larger because A is closer ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The angle between a line and the base is measured to any line in the base.&rdquo;",
     "It is measured to the line&rsquo;s <strong>projection</strong> on the base, the line directly underneath it. That gives a right-angled triangle."),
    ("&ldquo;In a pyramid, use half the base side to find the angle of a sloping edge.&rdquo;",
     "The apex is above the centre, so the horizontal distance to a corner is <strong>half the diagonal</strong>.")])

apps = applications([
    ("Packaging and removals", "The longest item that fits in a box is its space diagonal."),
    ("Architecture", "Roof pitches and the slopes of pyramid-shaped roofs are angles between lines and planes."),
    ("Engineering", "Cables from the top of a mast to the ground form 3D triangles; their lengths and angles are calculated this way."),
    ("Geology and mining", "The angle at which a rock layer dips below the horizontal is a line-plane angle.")])

summ = summary([
    "Find a right-angled triangle inside the solid and draw it flat.",
    "Cuboid space diagonal = √(a² + b² + c²); find the base diagonal first.",
    "Angle between a line and a plane: drop a perpendicular, use the projection, then trigonometry.",
    "Pyramid: apex above the centre; use half the base diagonal for edges.",
    "Keep exact values (surds or full calculator values) until the final answer."])

terms = key_terms(6, [
    ["Hypotenuse", "The longest side of a right-angled triangle, opposite the right angle"],
    ["Pythagoras&rsquo; theorem", "In a right-angled triangle, a² + b² = c², where c is the hypotenuse"],
    ["Opposite and adjacent", "The side across from a given angle, and the side next to it (not the hypotenuse)"],
    ["Sine, cosine, tangent", "sin = O/H, cos = A/H, tan = O/A in a right-angled triangle"],
    ["Inverse function (sin⁻¹)", "Turns a ratio back into an angle"],
    ["Angle of elevation / depression", "Angle measured up / down from the horizontal to a line of sight"],
    ["Asymptote", "A line that a graph gets closer and closer to but never meets, e.g. x = 90° for y = tan x"],
    ["Sine rule", "a/sin A = b/sin B = c/sin C"],
    ["Cosine rule", "a² = b² + c² − 2bc cos A"],
    ["Ambiguous case", "When the sine rule for an angle allows two triangles (θ or 180° − θ)"],
    ["Projection", "The shadow of a line on a plane, directly underneath it"],
    ["Angle between a line and a plane", "The angle between the line and its projection on the plane"]])

prac = practice([
    (p("A cube has side length 8 cm. Find the length of its space diagonal."),
     "√(3 × 64) = 8√3 = <strong>13.9 cm</strong>"),
    (p("A cuboid has dimensions 6 cm, 5 cm and 4 cm (height). Find the angle between the longest diagonal and the base."),
     "Base diagonal √61; tan θ = 4/√61, θ = <strong>27.1°</strong>"),
    (p("A pyramid has a square base with side length 10 cm. The height of the pyramid is 12 cm. Find the angle between a sloping edge and the base."),
     "Half diagonal 5√2 = 7.07; tan θ = 12/7.07, θ = <strong>59.5°</strong>"),
    (p("A cuboid is 12 cm long, 4 cm wide and 3 cm high. Will a thin rod 13.5 cm long fit inside it?"),
     "Space diagonal √(144 + 16 + 9) = √169 = 13 cm, so <strong>no</strong>"),
    (p("A vertical mast 20 m tall stands at Q on level ground. B is 40 m east of Q. A wire runs from the top of the mast to B. Find the length of the wire."),
     "√(20² + 40²) = √2000 = <strong>44.7 m</strong>")])

book = bookrefs([{'section': 'Section 6.3 <em>Three-dimensional problems</em>', 'pages': '220&ndash;221', 'examples': 'Worked examples on page 220', 'exercise': 'Section 6.3, Exercise 7 (page 221)'}])
res = resources(book, "E6.6", "52 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Lesson 57: Transformations",
                     "This lesson ends Topic 6: Trigonometry, and the Topic 6 quiz comes before Lesson 57. Topic 7 begins with reflections, rotations, enlargements and translations.")]
HTML = lesson(N, "Pythagoras' Theorem and Trigonometry in 3D", "Topic 6: Trigonometry &middot; Lesson 56", parts)
