import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 58
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 58.%d" % k, cap, alt, width)
cv = colvec
AB = "<span style=\"text-decoration:overline;\">AB</span>"
def AB_(s): return "<span style=\"text-decoration:overline;\">%s</span>" % s

obj = objectives([dict(
    code="7.2", name="Vectors in two dimensions", page="53 (Extended)",
    core=[],
    ext=[("Describe a translation using a vector represented by a column vector, " + AB + " or <strong>a</strong>.", "Vectors will be printed as " + AB + " or <strong>a</strong>."),
         ("Add and subtract vectors.", ""),
         ("Multiply a vector by a scalar.", "")],
    extra_note="C7.2 is Extended content only.")],
    p("You need Lesson 57 (translations and column vectors) and Lesson 6 (the four operations with negative numbers). You should also know:") +
    ul(["how to read coordinates and count squares on a grid", "how to add, subtract and multiply negative numbers"]))

intro = card(h2("Introduction") +
    p("A <strong>vector</strong> has both a size and a direction. &ldquo;6 squares right and 4 squares up&rdquo; is a vector; &ldquo;7.2 squares&rdquo; on its own is not, because it has no direction. A quantity with size only is a <strong>scalar</strong>.") +
    p("In Lesson 57 you used a column vector to describe a translation. In this lesson you will write vectors in three ways, and add, subtract and multiply them by numbers.") +
    note("Notation", "In print a vector is shown in <strong>bold</strong> (<strong>a</strong>) or with an arrow over two letters (" + AB + " means from A to B). In handwriting, underline the letter: a with a line or a wavy line under it."))

s1 = card(h2("1. Writing Vectors") +
    fig("fig58-1-column-vectors.png", 1, "The vector from A to B is 6 right and 4 up. Vector a is 3 right and 5 down.",
        "A grid with an orange arrow from A to B with grey dashed legs marked 6 right and 4 up, and a blue arrow labelled a with dashed legs 3 right and 5 down. On the right, AB with an arrow over it equals the column vector 6 over 4, and a equals the column vector 3 over negative 5.", 760) +
    p("A column vector " + cv("x", "y") + " means x units across (positive is right) and y units up (positive is up, negative is down). The arrow on a diagram points in the direction of travel.") +
    p("To find " + AB + " from coordinates, subtract: " + AB + " = (x of B − x of A, y of B − y of A), written as a column.") +
    worked(1, p("P is (2, 5) and Q is (7, 1). Describe the translation that maps P onto Q as a column vector."),
           p("Across: 7 − 2 = 5. Up: 1 − 5 = −4.") +
           p(AB_("PQ") + " = <strong>" + cv("5", "−4") + "</strong>") +
           p("Check: (2 + 5, 5 − 4) = (7, 1) = Q ✓.", "color:#4A5568;")) +
    note("Take care", AB_("QP") + " goes the other way, so " + AB_("QP") + " = " + cv("−5", "4") + " = −" + AB_("PQ") + ". Reversing a vector changes the sign of both numbers."))

s2 = card(h2("2. Adding and Subtracting Vectors") +
    fig("fig58-2-add-subtract.png", 2, "Left: a followed by b gives the resultant a + b. Right: a − b is the vector from the tip of b to the tip of a.",
        "Two grids. Left: a blue arrow a, then a green arrow b starting where a ends, and a red arrow a + b from the start of a to the end of b, forming a triangle. Right: blue a and green b start at the same point; a red arrow labelled a minus b goes from the tip of b to the tip of a.", 760) +
    p("Add or subtract the top numbers, then the bottom numbers.") +
    formula(cv("a", "b") + " + " + cv("c", "d") + " = " + cv("a + c", "b + d") + " &nbsp;&nbsp;&nbsp; " + cv("a", "b") + " − " + cv("c", "d") + " = " + cv("a − c", "b − d")) +
    p("On a diagram, <strong>a</strong> + <strong>b</strong> means &ldquo;go along <strong>a</strong>, then along <strong>b</strong>&rdquo;. The single vector for the whole journey is the <strong>resultant</strong>. Subtracting <strong>b</strong> means adding −<strong>b</strong>: go along <strong>b</strong> backwards.") +
    worked(2, p("<strong>a</strong> = " + cv("2", "−1") + " and <strong>b</strong> = " + cv("−3", "4") + ". Find (a) <strong>a</strong> + <strong>b</strong>, (b) <strong>a</strong> − <strong>b</strong>."),
           p("(a) " + cv("2 + (−3)", "−1 + 4") + " = <strong>" + cv("−1", "3") + "</strong>") +
           p("(b) " + cv("2 − (−3)", "−1 − 4") + " = <strong>" + cv("5", "−5") + "</strong>") +
           p("Check: (<strong>a</strong> − <strong>b</strong>) + <strong>b</strong> = " + cv("5 − 3", "−5 + 4") + " = " + cv("2", "−1") + " = <strong>a</strong> ✓.", "color:#4A5568;")))

s3 = card(h2("3. Multiplying by a Scalar") +
    fig("fig58-3-scalar-multiples.png", 3, "Multiples of a are all parallel to a. A negative multiple points the opposite way.",
        "A grid with parallel arrows: blue a (2 right, 1 up), orange 2a twice as long, green negative a pointing the opposite way, a short navy half a, and a long red negative 3a pointing down-left. On the right, a = column 2, 1; 2a = column 4, 2; negative a = column negative 2, negative 1.", 760) +
    p("Multiply both numbers by the scalar k.") +
    formula("k" + cv("x", "y") + " = " + cv("kx", "ky")) +
    ul(["k &gt; 1: same direction, longer.", "0 &lt; k &lt; 1: same direction, shorter.", "k negative: opposite direction.",
        "k<strong>a</strong> is always <strong>parallel</strong> to <strong>a</strong>. This is the key fact for vector geometry in Lesson 60."]) +
    worked(3, p("<strong>a</strong> = " + cv("3", "−2") + ". Find 2<strong>a</strong> and −3<strong>a</strong>."),
           p("2<strong>a</strong> = <strong>" + cv("6", "−4") + "</strong>; &nbsp; −3<strong>a</strong> = <strong>" + cv("−9", "6") + "</strong>") +
           p("Check: −3<strong>a</strong> has the opposite signs to <strong>a</strong>, so it points the opposite way ✓.", "color:#4A5568;")))

s4 = card(h2("4. Combining the Rules") +
    p("Do the scalar multiplications first, then add or subtract, one row at a time.") +
    worked(4, p("<strong>c</strong> = " + cv("5", "−2") + " and <strong>d</strong> = " + cv("−1", "3") + ". Find 2<strong>c</strong> − <strong>d</strong>."),
           p("2<strong>c</strong> = " + cv("10", "−4") + ".") +
           p("2<strong>c</strong> − <strong>d</strong> = " + cv("10 − (−1)", "−4 − 3") + " = <strong>" + cv("11", "−7") + "</strong>") +
           p("Check: 11 + (−1) = 10 and −7 + 3 = −4, so adding <strong>d</strong> back gives 2<strong>c</strong> ✓.", "color:#4A5568;")) +
    worked(5, p("Find x and y if " + cv("x", "3") + " + 2" + cv("1", "y") + " = " + cv("7", "−1") + "."),
           p("Top row: x + 2 = 7, so <strong>x = 5</strong>.") +
           p("Bottom row: 3 + 2y = −1, so 2y = −4, <strong>y = −2</strong>.") +
           p("Check: " + cv("5", "3") + " + " + cv("2", "−4") + " = " + cv("7", "−1") + " ✓.", "color:#4A5568;")) +
    note("Take care", "Subtracting a negative: 10 − (−1) = 11. Put brackets round negative entries before you subtract."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;" + AB_("AB") + " is the coordinates of B.&rdquo;",
     AB_("AB") + " is the <strong>movement</strong> from A to B: subtract the coordinates of A from those of B. A column vector is never a point."),
    ("&ldquo;The top number of a column vector is the up-down movement.&rdquo;",
     "The <strong>top</strong> number is across (x) and the <strong>bottom</strong> number is up or down (y), in the same order as coordinates.")])

apps = applications([
    ("Navigation", "A pilot adds the plane&rsquo;s velocity vector and the wind vector to find the actual course."),
    ("Physics", "Forces, velocities and displacements are vectors; the resultant force is their sum."),
    ("Video games", "Each frame, a character&rsquo;s position is moved by its velocity vector."),
    ("Robotics", "A robot&rsquo;s route is a chain of vectors added together.")])

summ = summary([
    "A vector has size and direction. Write it as a column vector, as " + AB + " or as a bold letter <strong>a</strong>.",
    "Top number: across (right +). Bottom number: up (+) or down (−).",
    AB + " = (B − A) for coordinates; " + AB_("BA") + " = −" + AB + ".",
    "Add or subtract vectors row by row; a + b means a then b.",
    "k<strong>a</strong> multiplies both rows by k and is parallel to <strong>a</strong>."])

prac = practice([
    (p("A is (1, 4) and B is (6, −2). Write " + AB + " as a column vector."),
     "<strong>" + cv("5", "−6") + "</strong>"),
    (p("<strong>p</strong> = " + cv("4", "−3") + " and <strong>q</strong> = " + cv("−2", "5") + ". Find <strong>p</strong> + <strong>q</strong>."),
     "<strong>" + cv("2", "2") + "</strong>"),
    (p("For the same <strong>p</strong> and <strong>q</strong>, find <strong>p</strong> − <strong>q</strong>."),
     "<strong>" + cv("6", "−8") + "</strong>"),
    (p("<strong>b</strong> = " + cv("−1", "4") + ". Find ½<strong>b</strong>."),
     "<strong>" + cv("−½", "2") + "</strong>"),
    (p("<strong>a</strong> = " + cv("2", "1") + " and <strong>b</strong> = " + cv("−1", "3") + ". Find 3<strong>a</strong> − 2<strong>b</strong>."),
     cv("6", "3") + " − " + cv("−2", "6") + " = <strong>" + cv("8", "−3") + "</strong>")])

book = bookrefs([{'section': 'Section 8.3 <em>Vectors</em>', 'pages': '289&ndash;294', 'examples': 'Worked examples on pages 290 and 292', 'exercise': 'Section 8.3, Exercises 5 and 6 (pages 291 and 293)'},
                 {'section': 'Section 8.4 <em>Column vectors</em>', 'pages': '295&ndash;298', 'examples': '', 'exercise': 'Section 8.4, Exercises 7 and 8 (pages 296 and 298)'}])
res = resources(book, "E7.2", "53 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 59: Magnitude of a Vector",
                     "Next you will use Pythagoras&rsquo; theorem to find the length of a vector.")]
HTML = lesson(N, "Vectors in Two Dimensions", "Topic 7: Transformations and Vectors &middot; Lesson 58", parts)
