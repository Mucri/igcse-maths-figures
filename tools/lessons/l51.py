import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 51
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 51.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="6.1", name="Pythagoras&rsquo; theorem", page="27 (Core) and 51 (Extended)",
    core=[("Know and use Pythagoras&rsquo; theorem.", "")],
    ext=[("Same as Core.", "")],
    extra_note="C6.1 and E6.1 have the same wording. Pythagoras&rsquo; theorem is not in the List of formulas, so learn it.")],
    p("You need Lesson 3 (squares and square roots) and Lesson 9 (rounding to 3 significant figures). Extended candidates also use Lesson 17 (surds) for exact answers. You should also know:") +
    ul(["that a right angle is 90° and is marked with a small square", "how to rearrange a simple equation such as 100 = 36 + b²"]))

intro = card(h2("Introduction") +
    p("Builders have used the 3, 4, 5 triangle for thousands of years to set out right angles. The rule behind it, <strong>Pythagoras&rsquo; theorem</strong>, links the three sides of every right-angled triangle.") +
    p("In this lesson you will use the theorem to find the longest side, then a shorter side, and then solve problems with ladders, journeys and shapes. You will also use it backwards to test whether a triangle has a right angle. Topic 6 builds on this lesson all the way to three dimensions."))

s1 = card(h2("1. Pythagoras&rsquo; Theorem: Finding the Hypotenuse") +
    p("In a right-angled triangle, the longest side is the <strong>hypotenuse</strong>. It is always opposite the right angle.") +
    fig("fig51-1-squares.png", 1, "The squares on the two shorter sides of a 3, 4, 5 triangle have areas 9 and 16, which add up to the area 25 of the square on the hypotenuse.",
        "A right-angled triangle with sides 3, 4 and 5. A green square of area 9 is on the side of length 3, a blue square of area 16 on the side of length 4, and an orange square of area 25 on the hypotenuse. Beside it: 9 plus 16 equals 25, and a squared plus b squared equals c squared, where c is the hypotenuse opposite the right angle.", 720) +
    formula("a² + b² = c²", "c is the hypotenuse; a and b are the two shorter sides.") +
    worked(1, p("(a) A right-angled triangle has shorter sides 3 cm and 4 cm. Find the hypotenuse. (b) The shorter sides are 6.5 cm and 7.2 cm. Find the hypotenuse."),
           p("(a) c² = 3² + 4² = 9 + 16 = 25, so c = √25 = <strong>5 cm</strong>.") +
           p("(b) c² = 6.5² + 7.2² = 42.25 + 51.84 = 94.09, so c = √94.09 = <strong>9.7 cm</strong>.") +
           p("Check: the hypotenuse is longer than each of the other sides ✓.", "color:#4A5568;")) +
    note("Take care", "Square, then add, then square root. 3 + 4 = 7 is <strong>not</strong> the answer."))

s2 = card(h2("2. Finding a Shorter Side") +
    p("If you know the hypotenuse, rearrange: subtract the square of the known short side from the square of the hypotenuse.") +
    formula("a² = c² − b²") +
    worked(2, p("(a) A right-angled triangle has hypotenuse 10 cm and one side 6 cm. Find the other side. (b) The hypotenuse is 13.4 cm and one side is 9.1 cm. Find the other side, to 3 s.f."),
           p("(a) b² = 10² − 6² = 100 − 36 = 64, so b = √64 = <strong>8 cm</strong>.") +
           p("(b) b² = 13.4² − 9.1² = 179.56 − 82.81 = 96.75, so b = √96.75 = 9.836… = <strong>9.84 cm</strong>.") +
           p("Check (a): 6² + 8² = 36 + 64 = 100 = 10² ✓.", "color:#4A5568;")) +
    note("Take care", "Before you start, ask: am I finding the hypotenuse (add) or a shorter side (subtract)? A shorter side must come out <strong>less</strong> than the hypotenuse."))

s3 = card(h2("3. Solving Problems") +
    p("Look for a right angle in the situation: walls and floors, north and east, the sides and diagonal of a rectangle, or the height of an isosceles triangle. Draw a sketch and label the hypotenuse.") +
    fig("fig51-2-problems.png", 2, "Left: a ladder makes a right-angled triangle with a wall and the ground. Right: a journey east then north.",
        "Left: a 5 m orange ladder leans against a vertical wall; its foot is 3 m from the wall; the height h up the wall is unknown; the wall meets the ground at a right angle. Right: a ship sails 12 km east then 5 km north; the red dashed line d joins the start to the end.", 720) +
    worked(3, p("(a) A ladder 5 m long leans against a wall. The foot of the ladder is 3 m from the wall. How high up the wall does it reach? (b) A ship sails 12 km due east and then 5 km due north. How far is it from its starting point?"),
           p("(a) The ladder is the hypotenuse: h² = 5² − 3² = 25 − 9 = 16, so h = <strong>4 m</strong>.") +
           p("(b) East and north are at right angles: d² = 12² + 5² = 144 + 25 = 169, so d = <strong>13 km</strong>.") +
           p("Check: 3, 4, 5 and 5, 12, 13 are both Pythagorean triples ✓.", "color:#4A5568;")) +
    worked(4, p("An isosceles triangle has two sides of 8.5 cm and a base of 8 cm. Find its perpendicular height and its area."),
           p("The height bisects the base, making two right-angled triangles with hypotenuse 8.5 cm and base 4 cm.") +
           p("h² = 8.5² − 4² = 72.25 − 16 = 56.25, so h = <strong>7.5 cm</strong>. Area = ½ × 8 × 7.5 = <strong>30 cm²</strong>.") +
           p("Check: 4² + 7.5² = 16 + 56.25 = 72.25 = 8.5² ✓.", "color:#4A5568;")))

s4 = card(h2("4. Is the Triangle Right-angled? Exact Answers") +
    p("The theorem also works backwards: if the square of the longest side equals the sum of the squares of the other two, the triangle <strong>has</strong> a right angle (opposite the longest side). If not, it does not.") +
    worked(5, p("Which of these triangles is right-angled? (a) sides 7, 24, 25 (b) sides 6, 8, 11"),
           p("(a) 7² + 24² = 49 + 576 = 625 = 25². <strong>Right-angled</strong>.") +
           p("(b) 6² + 8² = 36 + 64 = 100, but 11² = 121. <strong>Not right-angled</strong> (121 &gt; 100, so the largest angle is obtuse).") +
           p("Check: always compare with the <strong>longest</strong> side ✓.", "color:#4A5568;")) +
    worked(6, p("(Extended) Find the distance between the points (2, 1) and (5, 7), as an exact surd in its simplest form."),
           p("Across 3, up 6: d² = 3² + 6² = 9 + 36 = 45.") +
           p("d = √45 = √9 × √5 = <strong>3√5</strong> units (≈ 6.71).") +
           p("Check: (3√5)² = 9 × 5 = 45 ✓.", "color:#4A5568;")) +
    note("Take care", "Do not round until the very end. Keep the full calculator value of c² or use the answer key."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Pythagoras&rsquo; theorem works for any triangle.&rdquo;",
     "It only works when there is a <strong>right angle</strong>. For other triangles, Extended candidates use the sine and cosine rules (Lesson 55)."),
    ("&ldquo;Always add the squares.&rdquo;",
     "Add only when finding the <strong>hypotenuse</strong>. To find a shorter side, subtract: a² = c² − b².")])

apps = applications([
    ("Building", "Builders check that corners are square by measuring a 3, 4, 5 (or 6, 8, 10) triangle."),
    ("Navigation", "The straight-line distance after travelling east and then north is found with Pythagoras."),
    ("Screens", "A TV&rsquo;s size is its diagonal: a 48 cm by 27 cm screen has a diagonal of about 55 cm."),
    ("Coordinates and maps", "The distance between two points on a grid or map uses the horizontal and vertical differences (Lesson 34).")])

summ = summary([
    "In a right-angled triangle, a² + b² = c², where c is the hypotenuse (opposite the right angle).",
    "Finding the hypotenuse: add the squares, then square root.",
    "Finding a shorter side: subtract the squares, then square root.",
    "Sketch the situation and find the right angle first; isosceles triangles split into two right-angled triangles.",
    "If (longest side)² = sum of the squares of the other two, the triangle is right-angled."])

prac = practice([
    (p("A ladder 5 m long leans against a wall. The foot of the ladder is 3 m from the wall. How high up the wall does the ladder reach?"),
     "√(25 − 9) = <strong>4 m</strong>"),
    (p("A rectangular field is 80 m by 60 m. Find the length of the diagonal of the field."),
     "√(6400 + 3600) = √10 000 = <strong>100 m</strong>"),
    (p("A ship sails 12 km due east and then 5 km due north. How far is the ship from its starting point?"),
     "√(144 + 25) = <strong>13 km</strong>"),
    (p("A right-angled triangle has hypotenuse 15 cm and one side 9 cm. Find the third side."),
     "√(225 − 81) = √144 = <strong>12 cm</strong>"),
    (p("Is a triangle with sides 9 cm, 12 cm and 16 cm right-angled? Show your working."),
     "9² + 12² = 81 + 144 = 225, but 16² = 256: <strong>not right-angled</strong>")])

book = bookrefs([{'section': 'Section 4.2 <em>Pythagoras&rsquo; theorem</em>', 'pages': '141&ndash;143', 'examples': 'Worked examples on page 142', 'exercise': 'Section 4.2, Exercises 3 and 4 (pages 141 and 142)'}])
res = resources(book, "C6.1 / E6.1", "27 (Core) and 51 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 52: Right-angled Triangles",
                     "You will use sine, cosine and tangent to find missing sides and angles in right-angled triangles, including bearings and (Extended) angles of elevation and depression.")]
HTML = lesson(N, "Pythagoras' Theorem", "Topic 6: Trigonometry &middot; Lesson 51", parts)
