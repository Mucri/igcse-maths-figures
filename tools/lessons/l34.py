import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 34
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 34.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="3.4", name="Length and midpoint", page="43 (Extended)",
    core=[],
    ext=[("Calculate the length of a line segment.", ""),
         ("Find the coordinates of the midpoint of a line segment.", "")],
    extra_note="C3.4 is Extended content only.")],
    p("You need Lesson 31 (coordinates), Lesson 3 (squares and square roots) and Lesson 17 (simplifying surds). Pythagoras&rsquo; theorem is taught fully in Lesson 51; here you only need:") +
    ul(["in a right-angled triangle, (hypotenuse)² = (one side)² + (other side)²",
        "that a negative number squared is positive, e.g. (−6)² = 36"]))

intro = card(h2("Introduction") +
    p("A delivery drone flies in a straight line from a warehouse at grid position (1, −3) to a house at (4, 3), where each unit is 1 km. How far does it fly, and where is it halfway through the journey? Coordinates answer both questions without any measuring.") +
    p("In Lesson 31 you found the distance between two points by drawing a right-angled triangle. In this lesson you will turn that into a method that works for any two points, give lengths exactly or to 3 significant figures, find the <strong>midpoint</strong> of a line segment, and use both ideas to solve problems about shapes."))

s1 = card(h2("1. The Length of a Line Segment") +
    p("A <strong>line segment</strong> is the part of a line between two end points. To find its length, make it the hypotenuse of a right-angled triangle whose other sides are horizontal and vertical:") +
    ul(["horizontal side = difference of the x-coordinates;",
        "vertical side = difference of the y-coordinates;",
        "length = √(horizontal² + vertical²) by Pythagoras&rsquo; theorem."]) +
    formula("length of AB = √[(x₂ − x₁)² + (y₂ − y₁)²]", "for A(x₁, y₁) and B(x₂, y₂)") +
    fig("fig34-1-length.png", 1, "PQ is the hypotenuse of a right-angled triangle with horizontal side 3 and vertical side 6.",
        "Grid from -2 to 6 across and -4 to 4 up. P(1, -3) and Q(4, 3) are joined by a red line. Green dashed lines form a right-angled triangle with horizontal side 4 - 1 = 3 and vertical side 3 - (-3) = 6. The red line is labelled PQ = root of 3 squared plus 6 squared.", 620) +
    worked(1, p("A is the point (−2, 1) and B is the point (4, 9). Calculate the length of AB."),
           p("Horizontal: 4 − (−2) = 6. Vertical: 9 − 1 = 8.") +
           p("AB = √(6² + 8²) = √(36 + 64) = √100 = <strong>10 units</strong>.") +
           p("Check: AB must be longer than either side of the triangle, 6 or 8 ✓.", "color:#4A5568;")) +
    note("Take care", "Square each difference first, then add, then take the square root. √(6² + 8²) = 10, but 6 + 8 = 14 is wrong."))

s2 = card(h2("2. Exact and Rounded Lengths") +
    p("Most lengths are not whole numbers. A question may ask for the answer <strong>correct to 3 significant figures</strong>, or in <strong>exact form</strong> as a surd in its simplest form (Lesson 17).") +
    worked(2, p("P is the point (1, −3) and Q is the point (4, 3).") +
              p("Find the length of PQ (a) in the form k√5 &nbsp;(b) correct to 3 significant figures."),
           p("Horizontal: 4 − 1 = 3. Vertical: 3 − (−3) = 6.") +
           p("(a) PQ = √(3² + 6²) = √(9 + 36) = √45 = √9 × √5 = <strong>3√5</strong>.") +
           p("(b) 3√5 = 6.7082&hellip; = <strong>6.71 units</strong> (3 s.f.).") +
           p("Check: 6.71² ≈ 45.0 ✓.", "color:#4A5568;")) +
    worked(3, p("Determine the distance between R(4, −5) and S(1, 2), correct to 3 significant figures."),
           p("Horizontal: 1 − 4 = −3, and (−3)² = 9. Vertical: 2 − (−5) = 7, and 7² = 49.") +
           p("RS = √(9 + 49) = √58 = 7.6157&hellip; = <strong>7.62 units</strong>.") +
           p("Check: √49 = 7 and √64 = 8, so √58 is between 7 and 8 ✓.", "color:#4A5568;")) +
    note("Take care", "Keep the bracket when you square a negative difference on a calculator: (−3)² = 9, but −3² keyed without brackets gives −9."))

s3 = card(h2("3. The Midpoint of a Line Segment") +
    p("The <strong>midpoint</strong> M of AB is halfway between A and B. Its x-coordinate is halfway between the x-coordinates, and its y-coordinate is halfway between the y-coordinates: it is the <strong>mean</strong> of the coordinates.") +
    formula("midpoint of AB = ( (x₁ + x₂) ÷ 2 , (y₁ + y₂) ÷ 2 )") +
    fig("fig34-2-midpoint.png", 2, "The midpoint of A(2, 3) and B(8, −1) is M(5, 1): add the coordinates and halve.",
        "Grid from 0 to 9 across and -2 to 4 up. A blue segment joins A(2, 3) to B(8, -1). Its midpoint M(5, 1) is marked in red, with working (2 + 8) divided by 2 = 5 and (3 + (-1)) divided by 2 = 1.", 620) +
    worked(4, p("Find the coordinates of the midpoint of the line segment joining A(2, 3) and B(8, −1)."),
           p("x: (2 + 8) ÷ 2 = 5. &nbsp;y: (3 + (−1)) ÷ 2 = 1.") +
           p("Midpoint <strong>(5, 1)</strong>.") +
           p("Check: from A to M is 3 right and 2 down; from M to B is also 3 right and 2 down ✓.", "color:#4A5568;")) +
    worked(5, p("A line segment has end points A(2a, 3b) and B(4a, −b). Find the coordinates of its midpoint."),
           p("x: (2a + 4a) ÷ 2 = 6a ÷ 2 = 3a. &nbsp;y: (3b + (−b)) ÷ 2 = 2b ÷ 2 = b.") +
           p("Midpoint <strong>(3a, b)</strong>.") +
           p("Check with a = 1, b = 1: A(2, 3), B(4, −1), midpoint (3, 1) ✓.", "color:#4A5568;")) +
    note("Take care", "For the midpoint you <strong>add</strong> the coordinates and halve. For the length you <strong>subtract</strong>. Mixing these up is the most common error."))

s4 = card(h2("4. Problems Using Length and Midpoint") +
    p("<strong>Finding an end point.</strong> If M is the midpoint of AB and you know A, then the step from A to M is repeated from M to B. So B = M + (M − A).") +
    worked(6, p("M(1, 4) is the midpoint of AB, where A is (−3, 7). Find the coordinates of B."),
           p("From A to M: x goes from −3 to 1 (+4) and y from 7 to 4 (−3).") +
           p("From M, repeat the step: x = 1 + 4 = 5, y = 4 − 3 = 1. <strong>B(5, 1)</strong>.") +
           p("Check: midpoint of (−3, 7) and (5, 1) is (1, 4) ✓.", "color:#4A5568;")) +
    p("<strong>Shapes.</strong> Lengths show whether a triangle is isosceles or a quadrilateral is a rhombus; midpoints give the centre of a circle from the ends of a diameter.") +
    fig("fig34-3-triangle.png", 3, "Triangle ABC with M the midpoint of BC. AB = AC, so AM is the line of symmetry.",
        "Grid from -3 to 6 across and 0 to 6 up. An orange triangle has vertices A(1, 1), B(5, 4) and C(-2, 5). M(1.5, 4.5), the midpoint of BC, is marked in red and joined to A by a green dashed line.", 620) +
    worked(7, p("A(1, 1), B(5, 4) and C(−2, 5) are the vertices of a triangle.") +
              p("(a) Show that the triangle is isosceles. &nbsp;(b) M is the midpoint of BC. Find M and the length AM. &nbsp;(c) Find the area of the triangle."),
           p("(a) AB = √(4² + 3²) = √25 = 5. AC = √((−3)² + 4²) = √25 = 5. AB = AC, so the triangle is <strong>isosceles</strong>.") +
           p("(b) M = ((5 + (−2)) ÷ 2, (4 + 5) ÷ 2) = <strong>(1.5, 4.5)</strong>. AM = √(0.5² + 3.5²) = √12.5 = 3.535&hellip; = <strong>3.54 units</strong> (3 s.f.).") +
           p("(c) In an isosceles triangle AM is perpendicular to BC. BC = √(7² + 1²) = √50. Area = ½ × √50 × √12.5 = ½ × √625 = ½ × 25 = <strong>12.5 square units</strong>.") +
           p("Check: the triangle fits in a 7 × 4 rectangle (area 28); subtracting the three corner right-angled triangles, 6 + 3.5 + 6 = 15.5, leaves 28 − 15.5 = 12.5 ✓.", "color:#4A5568;")) +
    note("Take care", "When a question says &ldquo;show that&rdquo;, write every step, including the squares and the square root, so the examiner can see how you got the answer."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The midpoint of (2, 3) and (8, −1) is ((8 − 2) ÷ 2, (3 − (−1)) ÷ 2) = (3, 2).&rdquo;",
     "For a midpoint, <strong>add</strong> then halve: ((2 + 8) ÷ 2, (3 + (−1)) ÷ 2) = (5, 1). Subtracting gives half the horizontal and vertical distances, not a position."),
    ("&ldquo;The length from (1, −3) to (4, 3) is 3 + 6 = 9.&rdquo;",
     "That is the distance along two sides of the triangle. The straight-line length is <strong>√(3² + 6²) = √45 ≈ 6.71</strong>.")])

apps = applications([
    ("Navigation", "Map apps work out straight-line distances between grid positions with the same Pythagoras method."),
    ("Meeting points", "The midpoint of two towns on a map is a fair meeting point, the same distance from both."),
    ("Engineering and design", "Designers find the centre of a beam or the midpoint of a cable to place supports evenly."),
    ("Computer games", "Games compute the distance between characters from their coordinates to decide whether they collide or can see each other.")])

summ = summary([
    "A line segment is the part of a line between two end points.",
    "Length AB = √[(x₂ − x₁)² + (y₂ − y₁)²]: Pythagoras on the horizontal and vertical differences.",
    "Give lengths exactly as a simplified surd, e.g. √45 = 3√5, or to 3 significant figures if asked.",
    "Midpoint = ((x₁ + x₂) ÷ 2, (y₁ + y₂) ÷ 2): the mean of the coordinates.",
    "To find an end point B from A and the midpoint M, repeat the step from A to M once more from M.",
    "Use lengths to show triangles are isosceles or right-angled, and midpoints to find centres."])

prac = practice([
    (p("Find the length of the line segment joining P(−1, 2) and Q(3, −1)."),
     "√(4² + (−3)²) = √(16 + 9) = √25 = <strong>5 units</strong>"),
    (p("R is the point (1, −6) and S is the point (7, 2).") +
     p("(a) Find the coordinates of the midpoint of RS. &nbsp;(b) Calculate the length of RS."),
     "(a) <strong>(4, −2)</strong> &nbsp;(b) √(6² + 8²) = √100 = <strong>10 units</strong>"),
    (p("A is the point (−3, 4) and B is the point (5, −2).") +
     p("(a) Find the midpoint of AB. &nbsp;(b) Find the length of AB. &nbsp;(c) C is the point (6, 5). Show that AC = 3√10."),
     "(a) <strong>(1, 1)</strong> &nbsp;(b) √(8² + 6²) = <strong>10 units</strong> &nbsp;(c) AC = √(9² + 1²) = √90 = √9 × √10 = 3√10 ✓"),
    (p("M(3, −1) is the midpoint of the line segment CD, where C is the point (−1, 4). Find the coordinates of D."),
     "From C to M: +4 in x, −5 in y. From M: (3 + 4, −1 − 5) = <strong>D(7, −6)</strong>"),
    (p("The points (−3, 8) and (9, −2) are the ends of a diameter of a circle.") +
     p("(a) Find the coordinates of the centre of the circle. &nbsp;(b) Find the radius, correct to 3 significant figures. &nbsp;(c) Show that the point (−2, 9) lies on the circle."),
     "(a) <strong>(3, 3)</strong> &nbsp;(b) diameter √(12² + 10²) = √244, radius = ½√244 = √61 = <strong>7.81 units</strong> &nbsp;(c) distance from (3, 3) = √((−5)² + 6²) = √61, equal to the radius ✓")])

book = bookrefs([{'section': 'Section 4.2 <em>Pythagoras&rsquo; theorem</em> (the theorem used for lengths)', 'pages': '141&ndash;143', 'examples': 'Worked example on page 142'},
                 {'section': 'Section 7.1 <em>Drawing accurate graphs</em> (plotting points)', 'pages': '239&ndash;240'}])
res = resources(book, "E3.4", "43 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 35: Equations of Linear Graphs",
                     "You will find the equation of a straight line from its graph or from two points, and read the gradient and y-intercept from equations such as 5x + 4y = 8.")]
HTML = lesson(N, "Length and Midpoint", "Topic 3: Coordinate Geometry &middot; Lesson 34", parts)
