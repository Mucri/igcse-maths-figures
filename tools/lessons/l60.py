import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 60
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 60.%d" % k, cap, alt, width)
cv = colvec
def ov(s): return "<span style=\"text-decoration:overline;\">%s</span>" % s
B = lambda s: "<strong>%s</strong>" % s
a, b, c = B("a"), B("b"), B("c")

obj = objectives([dict(
    code="7.4", name="Vector geometry", page="53 (Extended)",
    core=[],
    ext=[("Represent vectors by directed line segments.", ""),
         ("Use position vectors.", ""),
         ("Use the sum and difference of two or more vectors to express given vectors in terms of two coplanar vectors.", ""),
         ("Use vectors to reason and to solve geometric problems.", "Examples include: show that vectors are parallel; show that 3 points are collinear; solve vector problems involving ratio and similarity.")],
    extra_note="C7.4 is Extended content only.")],
    p("You need Lesson 58 (adding, subtracting and multiplying vectors) and Lesson 11 (ratio). You should also know:") +
    ul(["that k" + a + " is parallel to " + a, "how to simplify expressions such as 2(" + b + " − " + a + ") + " + a]))

intro = card(h2("Introduction") +
    p("In Lessons 58 and 59 the vectors had numbers in them. In vector geometry the vectors are letters, such as " + a + " and " + b + ", and you build every other vector in a diagram from them.") +
    p("This lets you <strong>prove</strong> things: that two lines are parallel, that three points lie on a straight line, or where a point divides a line. The key idea is a <strong>route</strong>: to get from one point to another, follow known vectors along the sides of the shape."))

s1 = card(h2("1. Vector Routes in a Shape") +
    fig("fig60-1-parallelogram.png", 1, "In parallelogram OABC, " + ov("OA") + " = a and " + ov("OC") + " = c. Opposite sides are equal vectors. M is where the diagonals meet.",
        "Parallelogram OABC with O at bottom left, A at bottom right, B at top right and C at top left. Side OA is a blue arrow labelled a and side OC is a green arrow labelled c. The opposite sides CB and AB are labelled a and c in grey. The dashed diagonals OB and AC cross at M.", 760) +
    p("Equal vectors have the same length and direction, so opposite sides of a parallelogram are the same vector. Going <strong>against</strong> an arrow gives a minus sign.") +
    worked(1, p("OABC is a parallelogram with " + ov("OA") + " = " + a + " and " + ov("OC") + " = " + c + " (Figure 60.1). Find " + ov("OB") + ", " + ov("AC") + " and " + ov("OM") + ", where M is the midpoint of AC."),
           p(ov("OB") + " = " + ov("OA") + " + " + ov("AB") + " = <strong>a + c</strong>.") +
           p(ov("AC") + " = " + ov("AO") + " + " + ov("OC") + " = −" + a + " + " + c + " = <strong>c − a</strong>.") +
           p(ov("OM") + " = " + ov("OA") + " + ½" + ov("AC") + " = " + a + " + ½(" + c + " − " + a + ") = <strong>½(a + c)</strong>.") +
           p("Check: " + ov("OM") + " = ½" + ov("OB") + ", so M is also the midpoint of OB: the diagonals of a parallelogram bisect each other ✓.", "color:#4A5568;")))

s2 = card(h2("2. Position Vectors") +
    p("The <strong>position vector</strong> of a point A is " + ov("OA") + ", the vector from the origin O to A. It is usually written with the matching small letter: " + ov("OA") + " = " + a + ". Its column vector has the same numbers as the coordinates of A.") +
    formula(ov("AB") + " = " + b + " − " + a + " &nbsp;&nbsp;&nbsp; position vector of the midpoint of AB = ½(" + a + " + " + b + ")") +
    worked(2, p("A is (1, 2) and B is (7, −1). Find " + ov("AB") + " and the position vector of the midpoint M of AB."),
           p(ov("AB") + " = " + b + " − " + a + " = " + cv("7", "−1") + " − " + cv("1", "2") + " = <strong>" + cv("6", "−3") + "</strong>.") +
           p(ov("OM") + " = ½(" + a + " + " + b + ") = ½" + cv("8", "1") + " = <strong>" + cv("4", "0.5") + "</strong>, so M is (4, 0.5).") +
           p("Check: " + a + " + ½" + ov("AB") + " = " + cv("1 + 3", "2 − 1.5") + " = " + cv("4", "0.5") + " ✓.", "color:#4A5568;")))

s3 = card(h2("3. Parallel Vectors and Collinear Points") +
    ul(["Two vectors are <strong>parallel</strong> if one is a multiple of the other: " + ov("PQ") + " = k" + ov("RS") + ".",
        "Three points A, B and C are <strong>collinear</strong> (on one straight line) if " + ov("AB") + " = k" + ov("BC") + " <strong>and</strong> the vectors share the point B."]) +
    worked(3, p("Show that " + cv("2", "4") + " and " + cv("1", "2") + " are parallel."),
           p(cv("2", "4") + " = 2" + cv("1", "2") + ", a multiple, so they are <strong>parallel</strong> and the first is twice as long.") +
           p("Check: both have gradient 4/2 = 2/1 = 2 ✓.", "color:#4A5568;")) +
    worked(4, p("Show that A(1, 2), B(3, 4) and C(5, 6) are collinear."),
           p(ov("AB") + " = " + cv("2", "2") + " and " + ov("BC") + " = " + cv("2", "2") + ", so " + ov("AB") + " = " + ov("BC") + ".") +
           p("The lines AB and BC are parallel <strong>and</strong> share the point B, so A, B and C are <strong>collinear</strong>.") +
           p("Check: all three points lie on y = x + 1 ✓.", "color:#4A5568;")) +
    note("Take care", "Parallel alone is not enough for collinear. You must also say the two vectors share a common point."))

s4 = card(h2("4. Ratio and Similarity Problems") +
    fig("fig60-2-triangle.png", 2, "Left: P divides AB in the ratio 1 : 2. Right: M and N are the midpoints of OA and OB.",
        "Two copies of triangle OAB with " + "OA labelled a (blue) and OB labelled b (green). Left: point P on AB, one part from A and two parts from B, with a red dashed line OP. Right: red points M halfway along OA and N halfway along OB, joined by a red line MN.", 760) +
    p("If P divides AB in the ratio m : n, then AP is m/(m + n) of AB. Write the route O → A → P.") +
    worked(5, p("In triangle OAB, " + ov("OA") + " = " + a + " and " + ov("OB") + " = " + b + ". P lies on AB with AP : PB = 1 : 2. Find " + ov("OP") + " in terms of " + a + " and " + b + "."),
           p(ov("AB") + " = " + b + " − " + a + ", and AP = ⅓ of AB.") +
           p(ov("OP") + " = " + a + " + ⅓(" + b + " − " + a + ") = <strong>⅔a + ⅓b</strong>.") +
           p("Check: the coefficients add to 1, as they must for a point on AB; P is nearer A, so " + a + " has the bigger share ✓.", "color:#4A5568;")) +
    worked(6, p("M and N are the midpoints of OA and OB (Figure 60.2, right). Show that MN is parallel to AB and find the ratio MN : AB."),
           p(ov("MN") + " = " + ov("MO") + " + " + ov("ON") + " = −½" + a + " + ½" + b + " = ½(" + b + " − " + a + ") = ½" + ov("AB") + ".") +
           p(ov("MN") + " is a multiple of " + ov("AB") + ", so <strong>MN is parallel to AB</strong>, and <strong>MN : AB = 1 : 2</strong>.") +
           p("Check: triangles OMN and OAB are similar with scale factor ½ (Lesson 41) ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;" + ov("AB") + " = " + a + " − " + b + ".&rdquo;",
     ov("AB") + " = " + ov("AO") + " + " + ov("OB") + " = <strong>b − a</strong>: the position vector of the <strong>end</strong> minus the position vector of the <strong>start</strong>."),
    ("&ldquo;" + ov("AB") + " = 2" + ov("BC") + ", so A, B and C are collinear. Done.&rdquo;",
     "A multiple shows the lines are <strong>parallel</strong>. You must also state that they share the point B; then they lie on one line.")])

apps = applications([
    ("Engineering and architecture", "Forces in frames and bridges are added as vectors along the members."),
    ("Computer graphics", "Points on a line between two positions are found with ratio formulas like ⅔a + ⅓b."),
    ("Navigation", "A route made of several legs is the sum of their displacement vectors."),
    ("Physics", "Centres of mass are weighted averages of position vectors.")])

summ = summary([
    "Build vectors by routes along known sides; going against an arrow gives a minus sign.",
    "Position vectors: " + ov("OA") + " = " + a + "; " + ov("AB") + " = " + b + " − " + a + "; midpoint of AB = ½(" + a + " + " + b + ").",
    "Parallel: one vector is a multiple of the other.",
    "Collinear: " + ov("AB") + " = k" + ov("BC") + " and the vectors share the point B.",
    "If AP : PB = m : n, then " + ov("AP") + " = m/(m + n) × " + ov("AB") + "."])

terms = key_terms(7, [
    ["Object / image", "The shape before / after a transformation"],
    ["Reflection", "A flip in a mirror line; describe it by the equation of the line"],
    ["Rotation", "A turn about a centre; describe it by centre, angle and direction"],
    ["Enlargement", "A change of size from a centre by a scale factor"],
    ["Translation", "A slide; describe it by a column vector"],
    ["Vector", "A quantity with size and direction"],
    ["Scalar", "A quantity with size only, such as a number"],
    ["Column vector", "A vector written as x (across) over y (up)"],
    ["Resultant", "The single vector equal to two or more vectors added together"],
    ["Magnitude", "The length of a vector, |a| = √(x² + y²)"],
    ["Position vector", "The vector from the origin O to a point"],
    ["Collinear", "Lying on the same straight line"]])

prac = practice([
    (p(ov("OA") + " = " + a + " and " + ov("OB") + " = " + b + ". Write " + ov("BA") + " in terms of " + a + " and " + b + "."),
     "<strong>a − b</strong>"),
    (p("For the same points, M is the midpoint of AB. Find " + ov("OM") + "."),
     "<strong>½(a + b)</strong>"),
    (p("Is " + cv("6", "−9") + " parallel to " + cv("−2", "3") + "? Give a reason."),
     "<strong>Yes</strong>: " + cv("6", "−9") + " = −3" + cv("−2", "3")),
    (p("Show that A(0, 1), B(2, 4) and C(6, 10) are collinear."),
     ov("AB") + " = " + cv("2", "3") + ", " + ov("BC") + " = " + cv("4", "6") + " = 2" + ov("AB") + "; parallel with common point B, so <strong>collinear</strong>"),
    (p("OABC is a parallelogram with " + ov("OA") + " = " + a + " and " + ov("OC") + " = " + c + ". X lies on CB with CX : XB = 1 : 3. Find " + ov("OX") + "."),
     ov("OX") + " = " + c + " + ¼" + a + " = <strong>c + ¼a</strong>")])

book = bookrefs([{'section': 'Section 8.5 <em>Vector geometry</em>', 'pages': '301&ndash;304', 'examples': 'Worked example on page 301', 'exercise': 'Section 8.5, Exercise 10 (page 302)'}])
res = resources(book, "E7.4", "53 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Lesson 61: Introduction to Probability",
                     "This lesson ends Topic 7: Transformations and Vectors, and the Topic 7 quiz comes before Lesson 61. Topic 8 begins with probability.")]
HTML = lesson(N, "Vector Geometry", "Topic 7: Transformations and Vectors &middot; Lesson 60", parts)
