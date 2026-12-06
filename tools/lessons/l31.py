import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 31
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 31.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="3.1", name="Coordinates", page="20 (Core) and 43 (Extended)",
    core=[("Use and interpret Cartesian coordinates in two dimensions.", "")],
    ext=[],
    extra_note="E3.1 has exactly the same wording as C3.1, so this lesson is the same for Core and Extended candidates. Coordinates are used in every lesson of Topic 3: drawing lines (Lesson 32), gradients (Lesson 33), length and midpoint (Lesson 34) and equations of lines (Lessons 35&ndash;37).")],
    p("This is the first lesson of Topic 3: Coordinate Geometry. You need:") +
    ul(["to place positive and negative integers and decimals on a number line",
        "to add and subtract negative numbers, e.g. 4 − (−3) = 7",
        "for Section 4, squares and square roots (Lesson 3)"]))

intro = card(h2("Introduction") +
    p("Geometry studies points, lines and shapes; algebra studies symbols, expressions and equations. For a long time they were separate subjects. In the seventeenth century the French mathematician and philosopher René Descartes (1596&ndash;1650), whose Latin name was Renatus Cartesius, joined them together. His idea was to give every point a pair of numbers, so that shapes could be described with algebra and equations could be drawn as pictures. This is <strong>coordinate geometry</strong>, and the grid it uses is named the <strong>Cartesian plane</strong> after him.") +
    p("On a number line one number is enough to fix a position, such as 5, −3 or 0. On a flat surface you need two numbers: how far across and how far up. Maps, computer screens, games and satellite navigation all work this way.") +
    p("In this lesson you will use the Cartesian plane in all four quadrants, plot and read points (including points on the axes and points with decimal coordinates), use coordinates to describe and complete shapes, and find horizontal, vertical and slanting distances between points."))

s1 = card(h2("1. The Cartesian Plane") +
    p("The Cartesian plane is made of two perpendicular number lines that cross at zero. The horizontal one is the <strong>x-axis</strong> and the vertical one is the <strong>y-axis</strong>. They meet at the <strong>origin</strong>, O, which has coordinates (0, 0).") +
    p("Every point has two <strong>coordinates</strong>, written in brackets and separated by a comma: (x, y). The first number is the x-coordinate (the distance across from the origin, to the right if positive, to the left if negative). The second is the y-coordinate (up if positive, down if negative). The order matters, so (x, y) is called an <strong>ordered pair</strong>.") +
    fig("fig31-1-cartesian-plane.png", 1, "The axes divide the plane into four quadrants. To reach A(3, 4), go 3 across from the origin and then 4 up.",
        "Cartesian plane with x and y from -5 to 5. Quadrant labels: first quadrant top right with signs (+, +); second quadrant top left (-, +); third quadrant bottom left (-, -); fourth quadrant bottom right (+, -). The point A(3, 4) is marked, with arrows showing 3 across from the origin and 4 up, and dashed lines to the axes.", 620) +
    table(["Where the point is", "Signs of (x, y)", "Example"], [
        ["First quadrant", "(+, +)", "(3, 4)"],
        ["Second quadrant", "(−, +)", "(−1, 4)"],
        ["Third quadrant", "(−, −)", "(−3, −2)"],
        ["Fourth quadrant", "(+, −)", "(5, −1)"],
        ["On the x-axis", "y = 0", "(−2.5, 0)"],
        ["On the y-axis", "x = 0", "(0, −3)"]]) +
    p("All the points with the same x-coordinate lie on a vertical line: (3, −1), (3, 0) and (3, 5) all lie on the line <strong>x = 3</strong>. All the points with the same y-coordinate lie on a horizontal line, such as <strong>y = −2</strong>. You will draw lines like these in Lesson 32.") +
    worked(1, p("(a) Describe how to plot the point (−4, 2) starting from the origin, and name its quadrant.") +
              p("(b) Write down the quadrant, or the axis, on which each point lies: P(6, −7), Q(−1, −1), R(0, 8), S(−5, 0)."),
           p("(a) Go 4 units to the <strong>left</strong> (x is negative), then 2 units <strong>up</strong>. The point is in the <strong>second quadrant</strong>.") +
           p("(b) P: <strong>fourth quadrant</strong>. Q: <strong>third quadrant</strong>. R: x = 0, so on the <strong>y-axis</strong>. S: y = 0, so on the <strong>x-axis</strong>.") +
           p("Check: a point on an axis is not in any quadrant; the quadrants are the regions between the axes.", "color:#4A5568;")) +
    note("Take care", "Always go <strong>across first, then up or down</strong>: &ldquo;along the corridor, then up the stairs&rdquo;. (2, 5) and (5, 2) are different points."))

s2 = card(h2("2. Reading and Plotting Points") +
    p("Before you read or plot a point, check the <strong>scale</strong> on each axis. On the grid in Figure 31.2 each small square is 0.5 units, so a point can be halfway between two numbered grid lines. Cambridge expects points to be plotted and read to within half of the smallest square.") +
    fig("fig31-2-reading-points.png", 2, "Seven points to read. Each small square on the grid is 0.5 units.",
        "Cartesian plane from -5 to 5 on both axes with a half-unit grid. Points marked: A at (2, 3), B at (-1, 4), C at (-3, -2), D at (5, -1), E at (0, -3) on the y-axis, F at (-2.5, 0) on the x-axis and G at (1.5, -4.5).", 620) +
    worked(2, p("Write down the coordinates of each of the points A to G in Figure 31.2."),
           p("Read across to find x, then up or down to find y.") +
           p("<strong>A(2, 3)</strong>, <strong>B(−1, 4)</strong>, <strong>C(−3, −2)</strong>, <strong>D(5, −1)</strong>.") +
           p("E is on the y-axis: <strong>E(0, −3)</strong>. F is on the x-axis, halfway between −3 and −2: <strong>F(−2.5, 0)</strong>. G is halfway between 1 and 2 across and halfway between −4 and −5 down: <strong>G(1.5, −4.5)</strong>.") +
           p("Check: B is in the second quadrant, so its x-coordinate must be negative and its y-coordinate positive ✓.", "color:#4A5568;")) +
    note("Take care", "A point on the y-axis has <strong>x = 0</strong>, not y = 0. E is written (0, −3), not (−3, 0); (−3, 0) is a point on the x-axis."))

s3 = card(h2("3. Coordinates and Shapes") +
    p("Coordinates let you describe shapes exactly. Two points with the <strong>same y-coordinate</strong> are on a horizontal line, and the distance between them is the difference of their x-coordinates. Two points with the <strong>same x-coordinate</strong> are on a vertical line, and the distance between them is the difference of their y-coordinates.") +
    fig("fig31-3-shapes.png", 3, "Rectangle ABCD and parallelogram PQRS drawn on a coordinate grid.",
        "Coordinate grid. A blue rectangle has vertices A(-2, 1), B(4, 1), C(4, -3) and D(-2, -3). An orange parallelogram has vertices P(1, 2), Q(5, 3), R(4, 6) and S(0, 5).", 620) +
    worked(3, p("A(−2, 1), B(4, 1) and C(4, −3) are three vertices of the rectangle ABCD.") +
              p("(a) Write down the coordinates of D. &nbsp;(b) Work out the length of AB and of BC. &nbsp;(c) Work out the area and the perimeter of the rectangle. The units are centimetres."),
           p("(a) D is below A and level with C: same x as A, same y as C. <strong>D(−2, −3)</strong>.") +
           p("(b) AB is horizontal (both y = 1): AB = 4 − (−2) = <strong>6 cm</strong>. BC is vertical (both x = 4): BC = 1 − (−3) = <strong>4 cm</strong>.") +
           p("(c) Area = 6 × 4 = <strong>24 cm²</strong>. Perimeter = 2(6 + 4) = <strong>20 cm</strong>.") +
           p("Check: counting squares on Figure 31.3, AB covers 6 squares and BC covers 4 ✓.", "color:#4A5568;")) +
    worked(4, p("P(1, 2), Q(5, 3) and R(4, 6) are three vertices of the parallelogram PQRS. Find the coordinates of S."),
           p("In a parallelogram, opposite sides are parallel and equal, so the move from Q to R is the same as the move from P to S.") +
           p("From Q(5, 3) to R(4, 6): 1 left and 3 up. From P(1, 2), go 1 left and 3 up: <strong>S(0, 5)</strong>.") +
           p("Check: from P to Q is 4 right and 1 up; from S(0, 5) to R(4, 6) is also 4 right and 1 up ✓.", "color:#4A5568;")) +
    note("Take care", "When you subtract coordinates to find a length, take care with negatives: from x = −2 to x = 4 is 4 − (−2) = 6 units, not 4 − 2 = 2."))

s4 = card(h2("4. Distance Between Two Points") +
    p("When two points are on neither the same horizontal nor the same vertical line, draw the horizontal and vertical sides of a right-angled triangle between them. Pythagoras&rsquo; theorem then gives the slanting distance. Lesson 34 develops this method, and the midpoint of a line, in full.") +
    fig("fig31-4-distance.png", 4, "From (2, 3) to (5, 7): 3 across and 4 up, so the distance is √(3² + 4²) = 5.",
        "Grid from 0 to 7 across and 0 to 8 up. The points (2, 3) and (5, 7) are joined by a red line. Dashed green lines form a right-angled triangle: horizontal side 5 - 2 = 3 and vertical side 7 - 3 = 4. The red line is labelled root of 3 squared plus 4 squared equals 5.", 600) +
    worked(5, p("Work out the distance between the points (2, 3) and (5, 7)."),
           p("Horizontal distance = 5 − 2 = 3. Vertical distance = 7 − 3 = 4.") +
           p("Distance = √(3² + 4²) = √(9 + 16) = √25 = <strong>5 units</strong>.") +
           p("Check: the slanting side is the longest side of the triangle, so it must be more than 4 ✓.", "color:#4A5568;")) +
    note("Take care", "Do not add the horizontal and vertical distances (3 + 4 = 7). That is the distance along two sides of the triangle, not the straight-line distance."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;(3, 4) and (4, 3) are the same point, because they use the same numbers.&rdquo;",
     "Coordinates are an <strong>ordered pair</strong>: x first, then y. (3, 4) is 3 across and 4 up; (4, 3) is 4 across and 3 up, a different point."),
    ("&ldquo;Points on the y-axis have y-coordinate 0.&rdquo;",
     "Points on the <strong>y-axis</strong> have <strong>x = 0</strong>, e.g. (0, −3). Points on the x-axis have y = 0, e.g. (−2.5, 0).")])

apps = applications([
    ("Maps and navigation", "Grid references on maps and latitude and longitude on GPS devices are coordinates that fix a position on the Earth."),
    ("Computer screens", "Every pixel on a screen has coordinates; games and graphics programs move objects by changing their x- and y-coordinates."),
    ("Design and engineering", "Computer-aided design software stores every corner of a drawing as coordinates, so machines can cut parts exactly."),
    ("Air traffic control", "Radar shows each aircraft as a point with coordinates, so controllers can calculate the distance between planes.")])

summ = summary([
    "The x-axis is horizontal, the y-axis vertical; they cross at the origin O(0, 0).",
    "A point is written (x, y): across first, then up or down. Negative x is left; negative y is down.",
    "The axes make four quadrants: (+, +), (−, +), (−, −), (+, −), counting anticlockwise from the top right.",
    "Points on the x-axis have y = 0; points on the y-axis have x = 0. Points with the same x lie on a vertical line x = k.",
    "Check the scale before reading or plotting; read to within half a small square.",
    "Horizontal distance: difference of x-coordinates. Vertical distance: difference of y-coordinates. Slanting distance: Pythagoras."])

prac = practice([
    (p("The points A(2, 3), B(−1, 4), C(−3, −2), D(5, −1) and E(0, 6) are plotted on a grid.") +
     p("(a) Write down the quadrant in which each of A, B, C and D lies. &nbsp;(b) On which axis does E lie?"),
     "(a) A <strong>first</strong>, B <strong>second</strong>, C <strong>third</strong>, D <strong>fourth</strong> &nbsp;(b) the <strong>y-axis</strong> (x = 0)"),
    (p("P is the point (−3, 5) and Q is the point (4, 5).") +
     p("(a) Work out the length of PQ. &nbsp;(b) Write down the coordinates of the point halfway between P and Q.") +
     p("(c) R is 3 units directly below Q. Write down the coordinates of R."),
     "(a) 4 − (−3) = <strong>7 units</strong> &nbsp;(b) <strong>(0.5, 5)</strong> &nbsp;(c) <strong>(4, 2)</strong>"),
    (p("A(−2, −1), B(3, −1) and C(3, 4) are three vertices of the square ABCD.") +
     p("(a) Write down the coordinates of D. &nbsp;(b) Work out the area of the square. &nbsp;(c) Write down the coordinates of the centre of the square."),
     "(a) <strong>D(−2, 4)</strong> &nbsp;(b) side 3 − (−2) = 5, area <strong>25 square units</strong> &nbsp;(c) <strong>(0.5, 1.5)</strong>"),
    (p("E(−1, 0), F(3, 1) and G(5, 4) are three vertices of the parallelogram EFGH.") +
     p("Find the coordinates of H."),
     "From F to G is 2 right and 3 up, so from E go 2 right and 3 up: <strong>H(1, 3)</strong> (check: H to G is 4 right and 1 up, the same as E to F)"),
    (p("A is the point (2, 3) and B is the point (5, 7).") +
     p("(a) Work out the length of AB.") +
     p("(b) C is the point (2, k). Triangle ABC is isosceles with AC = AB. Find the two possible values of k."),
     "(a) √(3² + 4²) = <strong>5 units</strong> &nbsp;(b) AC is vertical, so it is 5 units up or down from A: <strong>k = 8 or k = −2</strong>")])

book = bookrefs([{'section': 'Section 7.1 <em>Drawing accurate graphs</em>: plotting points from coordinates on a set of axes', 'pages': '239&ndash;240'}])
res = resources(book, "C3.1 / E3.1", "20 (Core) and 43 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 32: Drawing Linear Graphs",
                     "You will make a table of values from an equation such as y = −2x + 5 or 3x + 2y = 5, plot the points and draw the straight-line graph.")]
HTML = lesson(N, "Coordinates", "Topic 3: Coordinate Geometry &middot; Lesson 31", parts)
