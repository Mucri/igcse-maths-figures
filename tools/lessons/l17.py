import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 17
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 17.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.18", name="Surds", page="36 (Extended)",
    core=[],
    ext=[("Understand and use surds, including simplifying expressions.",
          "Examples include: √20 = 2√5; √200 − √32 = 6√2."),
         ("Rationalise the denominator.",
          "Examples include: 10/√5 = 2√5; 1/(√3 − 1) = (1 + √3)/2.")],
    extra_note="C1.18 is Extended content only. This is the last lesson of Topic 1: Number.")],
    p("You need Lesson 1 (rational and irrational numbers), Lesson 3 (square numbers and square roots) and Lesson 7 (indices, including 6<sup>1/2</sup> = √6). You should also know:") +
    ul(["the square numbers from 1<sup>2</sup> = 1 to 15<sup>2</sup> = 225",
        "how to multiply out a bracket, e.g. 3(4 − x) = 12 − 3x (two brackets are shown step by step here and practised again in Lesson 19)"]))

intro = card(h2("Introduction") +
    p("A square tile with sides of 1 m has a diagonal of exactly √2 m. On a calculator √2 = 1.414 213 56&hellip;, and the decimal never ends or repeats, so any decimal you write down is only an approximation. Writing the length as <strong>√2</strong> keeps it <strong>exact</strong>.") +
    p("A root that cannot be simplified to a whole number or a fraction, such as √2, √5 or 3√7, is called a <strong>surd</strong>. Surds appear whenever Pythagoras&rsquo; theorem, the area of a square or the quadratic formula gives a square root, and non-calculator questions expect the answer in exact surd form.") +
    p("In this lesson you will simplify surds, add, subtract, multiply and divide them, expand brackets that contain surds, and <strong>rationalise the denominator</strong> of a fraction so that no surd is left on the bottom."))

s1 = card(h2("1. What Is a Surd? Simplifying Surds") +
    p("A <strong>surd</strong> is the root of a positive integer that is not an exact square (or cube, and so on): √2, √3, √5 and ∛4 are surds, but √9 = 3 and ∛8 = 2 are not. Surds are irrational numbers. Figure 17.1 builds the lengths √2, √3, √4, &hellip;, √9 with right-angled triangles: only √4 and √9 come out as whole numbers.") +
    fig("fig17-1-root-spiral.png", 1, "A spiral of right-angled triangles with outer sides 1. The hypotenuses are √2, √3, √4 = 2, √5, &hellip;, √9 = 3.",
        "A spiral of eight right-angled triangles sharing the vertex O. The first side from O has length 1 and every outer side has length 1. The lines from O have lengths root 2, root 3, root 4 equals 2, root 5, root 6, root 7, root 8 equals 2 root 2, and root 9 equals 3. Root 4 and root 9 are drawn in green as whole numbers; the others are orange surds.", 700) +
    p("Three rules let you work with square roots, for any positive numbers a and b:") +
    formula("√a × √b = √(ab) &nbsp;&nbsp;&nbsp; √a ÷ √b = √(a/b) &nbsp;&nbsp;&nbsp; √a × √a = a",
            "e.g. √3 × √5 = √15, &nbsp;√18 ÷ √2 = √9 = 3, &nbsp;√7 × √7 = 7") +
    p("To <strong>simplify</strong> a surd, write the number under the root as (the <strong>largest square factor</strong>) × (another number), then take the square root of the square factor. For √72, try the square numbers that divide 72:") +
    table(["Square number", "Does it divide 72?"], [
        ["4", "Yes: 72 = 4 × 18"], ["9", "Yes: 72 = 9 × 8"], ["16", "No"], ["25", "No"],
        ["36", "Yes: 72 = 36 × 2 (the largest; 49 and 64 do not divide 72)"]]) +
    p("The largest is 36, so √72 = √36 × √2 = <strong>6√2</strong>. A surd is in its simplest form when the number under the root has no square factor other than 1.") +
    worked(1, p("Simplify (a) √48, (b) √72, (c) √200, (d) √20 + √5 written as k√5."),
           p("(a) 48 = 16 × 3, so √48 = √16 × √3 = <strong>4√3</strong>.") +
           p("(b) 72 = 36 × 2, so √72 = √36 × √2 = <strong>6√2</strong>.") +
           p("(c) 200 = 100 × 2, so √200 = √100 × √2 = <strong>10√2</strong>.") +
           p("(d) 20 = 4 × 5, so √20 = 2√5 and √20 + √5 = 2√5 + √5 = <strong>3√5</strong>, so k = 3.") +
           p("Check (b) on a calculator: √72 = 8.485&hellip; and 6 × √2 = 8.485&hellip; ✓", "color:#4A5568;")) +
    note("Take care", "Use the <strong>largest</strong> square factor. √72 = √4 × √18 = 2√18 is true but not finished, because 18 = 9 × 2 still has a square factor: 2√18 = 2 × 3√2 = 6√2. Also, √(a + b) is <strong>not</strong> √a + √b: √(9 + 16) = √25 = 5, but √9 + √16 = 7."))

s2 = card(h2("2. Calculating with Surds") +
    p("Treat a surd like a letter in algebra. <strong>Like surds</strong> have the same number under the root, and only like surds can be added or subtracted: 3√2 + 5√2 = 8√2, just as 3x + 5x = 8x. Unlike surds such as √2 + √3 cannot be combined, unless simplifying first makes them alike.") +
    worked(2, p("Simplify (a) 3√2 + 5√2, (b) 7√3 − 2√3, (c) 3√5 + 2√20, (d) √200 − √32."),
           p("(a) (3 + 5)√2 = <strong>8√2</strong>. &nbsp;(b) (7 − 2)√3 = <strong>5√3</strong>.") +
           p("(c) √20 = √4 × √5 = 2√5, so 2√20 = 4√5. Then 3√5 + 4√5 = <strong>7√5</strong>.") +
           p("(d) √200 = 10√2 and √32 = √16 × √2 = 4√2, so √200 − √32 = 10√2 − 4√2 = <strong>6√2</strong>.") +
           p("Check (d): √200 − √32 = 14.142&hellip; − 5.657&hellip; = 8.485&hellip; = 6√2 ✓", "color:#4A5568;")) +
    p("To <strong>multiply</strong>, multiply the whole numbers together and the surds together. To <strong>divide</strong>, divide the whole numbers and divide the surds. Always simplify the result.") +
    worked(3, p("Simplify (a) √3 × √5, (b) 2√3 × 4√2, (c) √12 × √6, (d) √18 ÷ √2, (e) (3√5)<sup>2</sup>."),
           p("(a) √(3 × 5) = <strong>√15</strong>.") +
           p("(b) (2 × 4) × √(3 × 2) = <strong>8√6</strong>.") +
           p("(c) √(12 × 6) = √72 = √36 × √2 = <strong>6√2</strong>.") +
           p("(d) √(18 ÷ 2) = √9 = <strong>3</strong>.") +
           p("(e) (3√5)<sup>2</sup> = 3√5 × 3√5 = 9 × 5 = <strong>45</strong>.") +
           p("Notice that (d) and (e) have no surd left: the answer is an integer.", "color:#4A5568;")) +
    p("Brackets containing surds are expanded in the same way as brackets in algebra: multiply every term in the first bracket by every term in the second.") +
    worked(4, p("Expand and simplify (a) √3(4 − √3), (b) (2 + √5)(3 − √5), (c) (√7 + 2)<sup>2</sup>."),
           p("(a) √3 × 4 − √3 × √3 = <strong>4√3 − 3</strong>.") +
           p("(b) 2 × 3 − 2√5 + 3√5 − √5 × √5 = 6 + √5 − 5 = <strong>1 + √5</strong>.") +
           p("(c) (√7 + 2)(√7 + 2) = 7 + 2√7 + 2√7 + 4 = <strong>11 + 4√7</strong>.") +
           p("Check (c): (√7 + 2)<sup>2</sup> = 4.6458&hellip;<sup>2</sup> = 21.583&hellip; and 11 + 4√7 = 21.583&hellip; ✓", "color:#4A5568;")) +
    note("Take care", "(√7 + 2)<sup>2</sup> is <strong>not</strong> 7 + 4. Squaring a bracket means multiplying it by itself, which gives four terms; the two middle terms are where students lose marks."))

s3 = card(h2("3. Rationalising the Denominator") +
    p("An exact answer such as 5/√2 is usually written without a surd in the denominator. <strong>Rationalising the denominator</strong> means rewriting the fraction so that the denominator is a whole number. Multiplying the top and the bottom by the same number does not change the value of a fraction.") +
    formula("a/√b = a/√b × √b/√b = a√b / b", "Multiply the numerator and the denominator by the surd in the denominator, because √b × √b = b.") +
    worked(5, p("Rationalise the denominator and simplify (a) 5/√2, (b) 10/√5, (c) 2/√3, (d) 6/(2√3)."),
           p("(a) 5/√2 × √2/√2 = <strong>5√2/2</strong>.") +
           p("(b) 10/√5 × √5/√5 = 10√5/5 = <strong>2√5</strong>.") +
           p("(c) 2/√3 × √3/√3 = <strong>2√3/3</strong>.") +
           p("(d) Multiply by √3/√3: 6√3/(2 × 3) = 6√3/6 = <strong>√3</strong>.") +
           p("Check (b): 10 ÷ √5 = 4.472&hellip; and 2√5 = 4.472&hellip; ✓", "color:#4A5568;")) +
    p("When the denominator is a whole number plus or minus a surd, such as 3 − √2, multiply the top and the bottom by the same two terms with the sign in the middle changed: 3 + √2. The surd terms cancel (Figure 17.2), because (a − √b)(a + √b) = a<sup>2</sup> − b.") +
    fig("fig17-2-conjugate-grid.png", 2, "Multiplying 3 − √2 by 3 + √2 in a grid. The two surd terms cancel and leave 9 − 2 = 7.",
        "A two by two multiplication grid. Column headings 3 and plus root 2; row headings 3 and minus root 2. The cells are 9, plus 3 root 2, minus 3 root 2 and minus 2. The two surd cells cancel. Below: (3 minus root 2)(3 plus root 2) = 9 + 3 root 2 minus 3 root 2 minus 2 = 7. In general (a minus root b)(a plus root b) = a squared minus b.", 620) +
    worked(6, p("Rationalise the denominator and simplify (a) 1/(3 − √2), (b) 1/(√3 − 1), (c) 1/(2 + √5), giving (c) in the form a + b√5."),
           p("(a) Multiply by (3 + √2)/(3 + √2): the denominator is (3 − √2)(3 + √2) = 9 − 2 = 7, so the answer is <strong>(3 + √2)/7</strong>.") +
           p("(b) Multiply by (√3 + 1)/(√3 + 1): the denominator is (√3)<sup>2</sup> − 1<sup>2</sup> = 3 − 1 = 2, so the answer is <strong>(1 + √3)/2</strong>.") +
           p("(c) Multiply by (2 − √5)/(2 − √5): the denominator is 2<sup>2</sup> − 5 = −1, so the answer is (2 − √5)/(−1) = <strong>−2 + √5</strong>.") +
           p("Check (c): 1 ÷ (2 + √5) = 0.236&hellip; and −2 + √5 = 0.236&hellip; ✓", "color:#4A5568;")) +
    note("Take care", "Multiply the <strong>numerator</strong> as well as the denominator, or the value of the fraction changes. When the new denominator is negative, as in (c), divide every term on the top by it."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;√(a + b) = √a + √b, so √(9 + 16) = 3 + 4 = 7.&rdquo;",
     "The rule works for multiplying, not adding: √(9 + 16) = √25 = <strong>5</strong>. Only √(ab) = √a × √b is true."),
    ("&ldquo;√2 + √3 = √5, and 2√3 + 3√2 = 5√5.&rdquo;",
     "Only <strong>like surds</strong> can be added. √2 + √3 = 3.146&hellip; but √5 = 2.236&hellip;. These sums cannot be simplified further, just as 2x + 3y cannot.")])

apps = applications([
    ("Paper sizes", "A-series paper (A3, A4, A5) has sides in the ratio 1 : √2. Folding a sheet in half keeps the same shape: A4 is 210 mm by 297 mm and 297 ÷ 210 ≈ 1.414 ≈ √2."),
    ("Building and design", "A square frame of side 3 m needs a diagonal brace of exactly 3√2 m. Engineers keep lengths in surd form until the last step to avoid rounding errors."),
    ("Physics", "The time for one swing of a pendulum is 2π√(l/g). Formulas with square roots give exact answers in surd form."),
    ("Screens and computer graphics", "The distance between two points on a screen uses √(x<sup>2</sup> + y<sup>2</sup>): a move of 1 pixel across and 1 pixel down is √2 pixels long.")])

summ = summary([
    "A surd is a root that is irrational, such as √2 or 3√5; √9 = 3 is not a surd.",
    "√a × √b = √(ab), &nbsp;√a ÷ √b = √(a/b) and √a × √a = a.",
    "Simplify using the largest square factor: √72 = √36 × √2 = 6√2.",
    "Only like surds can be added or subtracted: 10√2 − 4√2 = 6√2. Simplify first to find like surds.",
    "Expand brackets with surds term by term, then collect whole numbers and like surds.",
    "Rationalise a/√b by multiplying top and bottom by √b; rationalise 1/(a − √b) by multiplying top and bottom by a + √b."])

kt = key_terms(1, [
    ["Natural number", "A positive counting number: 1, 2, 3, &hellip;"],
    ["Integer", "A whole number that is positive, zero or negative"],
    ["Prime number", "A natural number with exactly two factors, 1 and itself (1 is not prime)"],
    ["Rational number", "A number that can be written as a/b with a and b integers and b ≠ 0; includes terminating and recurring decimals"],
    ["Irrational number", "A number that cannot be written as a fraction, e.g. π and √2; its decimal never ends or repeats"],
    ["Reciprocal", "1 divided by a number; the reciprocal of a/b is b/a"],
    ["HCF and LCM", "Highest common factor: the largest number that divides both numbers. Lowest common multiple: the smallest number both divide into"],
    ["Set, element, universal set", "A set is a collection of elements; ∈ means &lsquo;is an element of&rsquo;; the universal set U contains every element under discussion"],
    ["Index (power)", "The small raised number showing how many times a base is multiplied by itself: 2<sup>5</sup> = 2 × 2 × 2 × 2 × 2"],
    ["Standard form", "A number written as A × 10<sup>n</sup> with 1 ≤ A &lt; 10 and n an integer"],
    ["Significant figures", "The digits of a number counted from the first non-zero digit, used for rounding"],
    ["Upper and lower bounds", "The largest and smallest values a rounded measurement could have had"],
    ["Ratio", "A comparison of quantities in the form a : b"],
    ["Rate", "A comparison of two quantities with different units, e.g. km/h or dollars per hour"],
    ["Compound interest", "Interest added each year and then earning interest itself: amount = P(1 + r/100)<sup>n</sup>"],
    ["Reverse percentage", "Finding the original amount before a percentage change, by dividing by the multiplier"],
    ["Depreciation", "A fall in value over time, e.g. of a car"],
    ["Exponential growth and decay", "Change by the same percentage in equal time periods: amount = start × (multiplier)<sup>n</sup>"],
    ["Surd", "A root that is irrational, written exactly, e.g. √2 or 3√5"],
    ["Rationalise the denominator", "Rewrite a fraction so that no surd is left in the denominator, e.g. 10/√5 = 2√5"]])

prac = practice([
    (p("Simplify (a) √72, (b) 3√5 + 2√20."),
     "(a) √72 = √36 × √2 = <strong>6√2</strong> &nbsp;(b) 2√20 = 4√5, so 3√5 + 4√5 = <strong>7√5</strong>"),
    (p("Simplify (a) √8 × √6, (b) √300 − √75 + √27."),
     "(a) √48 = <strong>4√3</strong> &nbsp;(b) 10√3 − 5√3 + 3√3 = <strong>8√3</strong>"),
    (p("Rationalise the denominator and simplify (a) 2/√3, (b) 12/√6."),
     "(a) <strong>2√3/3</strong> &nbsp;(b) 12√6/6 = <strong>2√6</strong>"),
    (p("(a) Write 1/(2 + √5) in the form a + b√5, where a and b are integers.") +
     p("(b) Rationalise the denominator of (4 + √2)/(4 − √2). Give your answer in its simplest form."),
     "(a) × (2 − √5)/(2 − √5): (2 − √5)/(4 − 5) = <strong>−2 + √5</strong> (a = −2, b = 1) &nbsp;(b) × (4 + √2)/(4 + √2): (16 + 8√2 + 2)/(16 − 2) = (18 + 8√2)/14 = <strong>(9 + 4√2)/7</strong>"),
    (p("A rectangle has length (3 + √5) cm and width (3 − √5) cm.") +
     p("(a) Show that the area of the rectangle is 4 cm<sup>2</sup>.") +
     p("(b) Work out the perimeter of the rectangle.") +
     p("(c) Find the length of a diagonal of the rectangle. Give your answer in the form k√7."),
     "(a) (3 + √5)(3 − √5) = 9 − 5 = <strong>4 cm<sup>2</sup></strong> &nbsp;(b) 2(3 + √5 + 3 − √5) = <strong>12 cm</strong> &nbsp;(c) (3 + √5)<sup>2</sup> + (3 − √5)<sup>2</sup> = (14 + 6√5) + (14 − 6√5) = 28, so diagonal = √28 = <strong>2√7 cm</strong>")])

book = bookrefs([{'section': 'Section 1.2 <em>Number facts and sequences</em>: rational and irrational numbers, surds', 'pages': '9&ndash;10'}])
res = resources(book, "E1.18", "36 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, kt, prac, res, end_badge(N),
         coming_next("Lesson 18: Introduction to Algebra",
                     "This lesson ends Topic 1: Number, so complete the Topic 1 quiz before you start Lesson 18. Topic 2 begins with letters as general numbers: you will write expressions from words and substitute numbers into expressions and formulas.")]
HTML = lesson(N, "Surds", "Topic 1: Number &middot; Lesson 17", parts)
