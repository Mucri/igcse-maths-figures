import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 59
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 59.%d" % k, cap, alt, width)
cv = colvec
def ov(s): return "<span style=\"text-decoration:overline;\">%s</span>" % s

obj = objectives([dict(
    code="7.3", name="Magnitude of a vector", page="53 (Extended)",
    core=[],
    ext=[("Calculate the magnitude of a vector " + cv("x", "y") + " as √(x² + y²).", "The magnitudes of vectors will be denoted by modulus signs, e.g. |<strong>a</strong>| is the magnitude of <strong>a</strong> and |" + ov("AB") + "| is the magnitude of " + ov("AB") + ".")],
    extra_note="C7.3 is Extended content only.")],
    p("You need Lesson 58 (column vectors) and Lesson 51 (Pythagoras&rsquo; theorem). You should also know:") +
    ul(["that the square of a negative number is positive, e.g. (−4)² = 16", "how to leave an answer as a surd or round it to 3 significant figures"]))

intro = card(h2("Introduction") +
    p("A vector has a direction and a size. The size is called its <strong>magnitude</strong>: the length of the arrow. A ship that sails 20 km east and then 15 km north has travelled 35 km, but it is only 25 km from where it started. That 25 km is the magnitude of its displacement vector.") +
    p("Because the two parts of a column vector are at right angles, the magnitude comes straight from Pythagoras&rsquo; theorem."))

s1 = card(h2("1. The Magnitude Formula") +
    fig("fig59-1-magnitude.png", 1, "The components of a vector are the two shorter sides of a right-angled triangle. The magnitude is the hypotenuse.",
        "Two grids. Left: a blue arrow a with green dashed legs 4 across and 3 up and a right angle; the label says the magnitude of a is 5. Right: a red arrow b going 3 left and 4 down, with a right angle where the dashed legs meet; the magnitude of b is 5.", 760) +
    formula("|" + cv("x", "y") + "| = √(x² + y²)", "Read |<strong>a</strong>| as &ldquo;the magnitude of a&rdquo; or &ldquo;the modulus of a&rdquo;.") +
    worked(1, p("Find the magnitude of <strong>a</strong> = " + cv("3", "4") + "."),
           p("|<strong>a</strong>| = √(3² + 4²) = √(9 + 16) = √25 = <strong>5</strong>.") +
           p("Check: 5 is longer than each component, as a hypotenuse must be ✓.", "color:#4A5568;")) +
    worked(2, p("Find |<strong>b</strong>| when <strong>b</strong> = " + cv("−2", "5") + "."),
           p("|<strong>b</strong>| = √((−2)² + 5²) = √(4 + 25) = <strong>√29 = 5.39</strong> (3 s.f.).") +
           p("Check: 5.39² = 29.05 ✓.", "color:#4A5568;")) +
    note("Take care", "Square the negative number in brackets: (−2)² = +4. A magnitude is never negative."))

s2 = card(h2("2. The Length of a Line Segment") +
    p("To find the distance between two points A and B, first find " + ov("AB") + " (B minus A), then its magnitude. This is the same method as finding the length of a line segment in Lesson 34.") +
    worked(3, p("A is (1, −2) and B is (7, 6). Find |" + ov("AB") + "|."),
           p(ov("AB") + " = " + cv("7 − 1", "6 − (−2)") + " = " + cv("6", "8") + ".") +
           p("|" + ov("AB") + "| = √(36 + 64) = √100 = <strong>10</strong>.") +
           p("Check: |" + ov("BA") + "| = |" + cv("−6", "−8") + "| = 10 too: reversing a vector does not change its length ✓.", "color:#4A5568;")))

s3 = card(h2("3. Magnitude of a Combination") +
    p("Work out the single column vector first, then find its magnitude.") +
    worked(4, p("<strong>p</strong> = " + cv("1", "3") + " and <strong>q</strong> = " + cv("2", "−1") + ". Find |<strong>p</strong> + <strong>q</strong>|."),
           p("<strong>p</strong> + <strong>q</strong> = " + cv("3", "2") + ".") +
           p("|<strong>p</strong> + <strong>q</strong>| = √(9 + 4) = <strong>√13 = 3.61</strong> (3 s.f.).") +
           p("Check: |<strong>p</strong>| + |<strong>q</strong>| = √10 + √5 = 5.40, which is longer: a detour is longer than the direct route ✓.", "color:#4A5568;")) +
    note("Take care", "|<strong>p</strong> + <strong>q</strong>| is <strong>not</strong> |<strong>p</strong>| + |<strong>q</strong>| unless the vectors point the same way."))

s4 = card(h2("4. Problems with Magnitudes") +
    fig("fig59-2-ship.png", 2, "A ship sails 20 km east, then 15 km north. Its displacement is the hypotenuse.",
        "A green arrow 20 km east from Start, an orange arrow 15 km north from its end with a right angle between them, and a blue displacement arrow from Start straight to the finish.", 640) +
    worked(5, p("A ship sails 20 km east and then 15 km north (Figure 59.2). Find the magnitude of its displacement from the start."),
           p("Displacement = " + cv("20", "15") + " km.") +
           p("Magnitude = √(400 + 225) = √625 = <strong>25 km</strong>.") +
           p("Check: 15 : 20 : 25 is 3 : 4 : 5 ✓.", "color:#4A5568;")) +
    worked(6, p("Vector <strong>f</strong> has magnitude 10 and x-component 6. Find the possible values of its y-component."),
           p("6² + y² = 10², so y² = 100 − 36 = 64.") +
           p("y = <strong>8 or −8</strong>.") +
           p("Check: both " + cv("6", "8") + " and " + cv("6", "−8") + " have magnitude √100 = 10 ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;|" + cv("−3", "−4") + "| = −5, because the numbers are negative.&rdquo;",
     "Squaring removes the signs: √(9 + 16) = 5. A magnitude is a length, so it is <strong>never negative</strong>."),
    ("&ldquo;The magnitude of " + cv("x", "y") + " is x + y.&rdquo;",
     "Use Pythagoras: √(x² + y²). For " + cv("3", "4") + " that is 5, not 7.")])

apps = applications([
    ("Navigation", "The straight-line distance of a journey is the magnitude of the displacement vector."),
    ("Physics", "Speed is the magnitude of velocity; the size of a resultant force is the magnitude of the sum of the forces."),
    ("Computer games", "The distance between two characters is the magnitude of the vector between them."),
    ("Surveying and GPS", "Distances between grid references are found from the differences in coordinates.")])

summ = summary([
    "The magnitude of a vector is its length; write it |<strong>a</strong>| or |" + ov("AB") + "|.",
    "|" + cv("x", "y") + "| = √(x² + y²), from Pythagoras.",
    "For two points, find " + ov("AB") + " = B − A first, then its magnitude.",
    "For a combination such as <strong>p</strong> + <strong>q</strong>, find the single vector first.",
    "A magnitude is never negative; |" + ov("AB") + "| = |" + ov("BA") + "|."])

prac = practice([
    (p("Find the magnitude of <strong>c</strong> = " + cv("1", "−2") + "."),
     "√5 = <strong>2.24</strong> (3 s.f.)"),
    (p("Find the magnitude of <strong>d</strong> = " + cv("−3", "−4") + "."),
     "√25 = <strong>5</strong>"),
    (p("Find the magnitude of <strong>e</strong> = " + cv("5", "0") + "."),
     "<strong>5</strong> (the vector is horizontal)"),
    (p("A is (−2, 3) and B is (4, −5). Find |" + ov("AB") + "|."),
     ov("AB") + " = " + cv("6", "−8") + ", |" + ov("AB") + "| = √100 = <strong>10</strong>"),
    (p("The vector " + cv("k", "12") + " has magnitude 13. Find the possible values of k."),
     "k² = 169 − 144 = 25, <strong>k = 5 or −5</strong>")])

book = bookrefs([{'section': 'Section 8.4 <em>Column vectors</em>', 'pages': '295&ndash;300', 'examples': '', 'exercise': 'Section 8.4, Exercise 9 (page 300)'}])
res = resources(book, "E7.3", "53 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 60: Vector Geometry",
                     "Next you will use vectors to prove that lines are parallel and that points are collinear.")]
HTML = lesson(N, "Magnitude of a Vector", "Topic 7: Transformations and Vectors &middot; Lesson 59", parts)
