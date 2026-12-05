import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 3
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 3.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.3", name="Powers and roots", page="13 (Core) and 32 (Extended)",
    core=[("Calculate with the following: squares; square roots; cubes; cube roots; other powers and roots of numbers.",
           "Includes recall of squares and their corresponding roots from 1 to 15, and recall of cubes and their corresponding roots of 1, 2, 3, 4, 5 and 10, e.g. write down the value of √169; work out 5<sup>2</sup> × ∛8.")],
    ext=[],
    extra_note="E1.3 has exactly the same wording as C1.3. Index laws, including fractional indices, follow in Lesson 7.")],
    p("You need Lesson 1 (square numbers, cube numbers and prime factors). You should also be able to:") +
    ul(["multiply whole numbers and decimals, and multiply fractions",
        "multiply negative numbers: (−) × (−) = (+) and (−) × (+) = (−)"]))

intro = card(h2("Introduction") +
    p("A <strong>power</strong> is a short way of writing repeated multiplication: 2 × 2 × 2 × 2 × 2 is written 2<sup>5</sup>. A <strong>root</strong> undoes a power: because 2<sup>5</sup> = 32, the fifth root of 32 is 2.") +
    p("Squares and cubes appear everywhere in this course: in areas and volumes, Pythagoras&rsquo; theorem, standard form and quadratic graphs. Non-calculator papers expect you to <strong>recall</strong> the squares from 1<sup>2</sup> to 15<sup>2</sup> and the cubes of 1, 2, 3, 4, 5 and 10, and their roots, without working.") +
    p("In this lesson you will calculate with squares, cubes, their roots and other powers and roots, including those of negative numbers, fractions and decimals, and estimate roots that are not whole numbers."))

s1 = card(h2("1. Squares and Square Roots") +
    p("The <strong>square</strong> of a number is the number multiplied by itself: n<sup>2</sup> = n × n. It is the area of a square of side n (Figure 3.1). The <strong>square root</strong> √x is the positive number that squares to give x: √25 = 5 because 5<sup>2</sup> = 25.") +
    fig("fig3-1-square-and-cube.png", 1, "A square of side 3 is made of 3<sup>2</sup> = 9 unit squares; a cube of edge 2 is made of 2<sup>3</sup> = 8 unit cubes.",
        "Left: a 3 by 3 grid of unit squares, labelled side 3, 3 squared = 3 x 3 = 9. Right: a 2 by 2 by 2 block of unit cubes, labelled edge 2, 2 cubed = 2 x 2 x 2 = 8.", 600) +
    p("Learn this table by heart. Read it both ways: 13<sup>2</sup> = 169, so √169 = 13.") +
    table(["n", "1", "2", "3", "4", "5"], [["n<sup>2</sup>", "1", "4", "9", "16", "25"]]) +
    table(["n", "6", "7", "8", "9", "10"], [["n<sup>2</sup>", "36", "49", "64", "81", "100"]]) +
    table(["n", "11", "12", "13", "14", "15"], [["n<sup>2</sup>", "121", "144", "169", "196", "225"]]) +
    p("Squaring a <strong>negative</strong> number gives a positive answer: (−6)<sup>2</sup> = (−6) × (−6) = 36. So both 6 and −6 square to 36, but the symbol √36 means only the positive root, 6. A negative number has no real square root.") +
    worked(1, p("Without using a calculator, work out (a) √169, &nbsp;(b) 15<sup>2</sup> − 11<sup>2</sup>, &nbsp;(c) √(25 + 144), &nbsp;(d) (−7)<sup>2</sup>."),
           p("(a) 13<sup>2</sup> = 169, so <strong>√169 = 13</strong>.") +
           p("(b) 225 − 121 = <strong>104</strong>.") +
           p("(c) Work out the bracket first: √169 = <strong>13</strong>.") +
           p("(d) (−7) × (−7) = <strong>49</strong>.") +
           p("Check (c): √25 + √144 = 5 + 12 = 17, which is a different (wrong) answer. You cannot split a square root across a + sign.", "color:#4A5568;")) +
    note("Take care", "−7<sup>2</sup> and (−7)<sup>2</sup> are different. In −7<sup>2</sup> only the 7 is squared, so −7<sup>2</sup> = −49; in (−7)<sup>2</sup> the whole bracket is squared, giving 49. Calculators follow the same rule, so type the bracket."))

s2 = card(h2("2. Cubes and Cube Roots") +
    p("The <strong>cube</strong> of a number is n<sup>3</sup> = n × n × n, the volume of a cube of edge n. The <strong>cube root</strong> ∛x is the number that cubes to give x: ∛125 = 5 because 5<sup>3</sup> = 125.") +
    table(["n", "1", "2", "3", "4", "5", "10"], [
        ["n<sup>3</sup>", "1", "8", "27", "64", "125", "1000"]]) +
    p("Unlike square roots, every number has exactly one cube root, including negative numbers: (−3)<sup>3</sup> = −27, so ∛(−27) = −3.") +
    worked(2, p("Without using a calculator, work out (a) 5<sup>2</sup> × ∛8, &nbsp;(b) ∛1000 − ∛1, &nbsp;(c) 4<sup>3</sup> − √81, &nbsp;(d) ∛(−64)."),
           p("(a) 25 × 2 = <strong>50</strong>.") +
           p("(b) 10 − 1 = <strong>9</strong>.") +
           p("(c) 64 − 9 = <strong>55</strong>.") +
           p("(d) (−4)<sup>3</sup> = −64, so ∛(−64) = <strong>−4</strong>.") +
           p("Check (d): (−4) × (−4) = 16, and 16 × (−4) = −64 ✓.", "color:#4A5568;")))

s3 = card(h2("3. Other Powers and Roots") +
    p("In x<sup>n</sup>, the small raised number n is the <strong>index</strong> (or power) and x is the <strong>base</strong>. The <strong>nth root</strong> <sup>n</sup>√x is the number whose nth power is x.") +
    table(["Power", "Value", "So the root is"], [
        ["2<sup>4</sup> = 2 × 2 × 2 × 2", "16", "<sup>4</sup>√16 = 2"],
        ["3<sup>4</sup> = 3 × 3 × 3 × 3", "81", "<sup>4</sup>√81 = 3"],
        ["2<sup>5</sup>", "32", "<sup>5</sup>√32 = 2"],
        ["4<sup>4</sup>", "256", "<sup>4</sup>√256 = 4"],
        ["(−2)<sup>5</sup>", "−32", "<sup>5</sup>√(−32) = −2"]]) +
    p("An <strong>even</strong> power of a negative number is positive, (−3)<sup>4</sup> = 81; an <strong>odd</strong> power of a negative number is negative, (−2)<sup>5</sup> = −32.") +
    h3("Fractions and decimals") +
    p("Square or cube the top and the bottom of a fraction separately. For a decimal, count decimal places: 0.4<sup>2</sup> = 0.16 (4 × 4 = 16, with 1 + 1 = 2 decimal places).") +
    worked(3, p("Without using a calculator, work out (a) 0.2<sup>3</sup>, &nbsp;(b) (3/4)<sup>2</sup>, &nbsp;(c) √0.09, &nbsp;(d) ∛(8/27), &nbsp;(e) 2<sup>5</sup> − 2<sup>3</sup>."),
           p("(a) 2 × 2 × 2 = 8, with 3 decimal places: <strong>0.008</strong>.") +
           p("(b) 3<sup>2</sup>/4<sup>2</sup> = <strong>9/16</strong>.") +
           p("(c) 0.09 = 9/100, so √0.09 = 3/10 = <strong>0.3</strong>.") +
           p("(d) ∛8/∛27 = <strong>2/3</strong>.") +
           p("(e) 32 − 8 = <strong>24</strong>.") +
           p("Check (c): 0.3 × 0.3 = 0.09 ✓. Squaring a number between 0 and 1 makes it smaller, and square rooting makes it larger.", "color:#4A5568;")) +
    h3("Estimating roots and using a calculator") +
    p("To estimate a root that is not a whole number, find the squares (or cubes) on either side. 49 &lt; 50 &lt; 64, so 7 &lt; √50 &lt; 8, and √50 is very close to 7 (Figure 3.2).") +
    fig("fig3-2-estimating-roots.png", 2, "Locating √50 and ∛100 between consecutive whole numbers.",
        "Two number lines. The first runs from 6 to 9 and marks root 49 = 7, root 50 approximately 7.07 just to the right of 7, and root 64 = 8. The second runs from 4 to 5 and marks cube root 64 = 4, cube root 100 approximately 4.64, and cube root 125 = 5.", 700) +
    p("On a calculator use the x<sup>2</sup>, x<sup>3</sup> and x<sup>■</sup> keys for powers, and √, ∛ and <sup>■</sup>√ for roots. Lesson 14 covers calculator use in more detail.") +
    worked(4, p("(a) Between which two consecutive integers does ∛100 lie? &nbsp;(b) Use your calculator to find √50 and ∛100, giving each answer correct to 3 significant figures."),
           p("(a) 4<sup>3</sup> = 64 and 5<sup>3</sup> = 125, and 64 &lt; 100 &lt; 125, so ∛100 lies between <strong>4 and 5</strong>.") +
           p("(b) √50 = 7.0710&hellip; = <strong>7.07</strong> and ∛100 = 4.6415&hellip; = <strong>4.64</strong>.") +
           p("Check: both answers agree with the estimates in Figure 3.2.", "color:#4A5568;")) +
    h3("Roots from prime factors") +
    p("If a number is written as a product of primes, halve every index for a square root and divide every index by 3 for a cube root.") +
    worked(5, p("(a) Write 1764 as a product of its prime factors and hence find √1764. &nbsp;(b) Given that 3375 = 3<sup>3</sup> × 5<sup>3</sup>, find ∛3375."),
           p("(a) 1764 = 2 × 882 = 2 × 2 × 441 = 2 × 2 × 3 × 147 = 2 × 2 × 3 × 3 × 49, so <strong>1764 = 2<sup>2</sup> × 3<sup>2</sup> × 7<sup>2</sup></strong>.") +
           p("√1764 = 2 × 3 × 7 = <strong>42</strong>.") +
           p("(b) ∛3375 = 3 × 5 = <strong>15</strong>.") +
           p("Check: 42<sup>2</sup> = 1764 and 15<sup>3</sup> = 3375 ✓.", "color:#4A5568;")) +
    note("Take care", "2<sup>5</sup> means 2 × 2 × 2 × 2 × 2 = 32, <strong>not</strong> 2 × 5 = 10. The index tells you how many times the base is used in the multiplication."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;3<sup>4</sup> = 12, because 3 × 4 = 12.&rdquo;",
     "The index counts how many 3s are multiplied: 3<sup>4</sup> = 3 × 3 × 3 × 3 = <strong>81</strong>."),
    ("&ldquo;√(9 + 16) = √9 + √16 = 3 + 4 = 7.&rdquo;",
     "Work out the inside first: √(9 + 16) = √25 = <strong>5</strong>. A root cannot be split across a + or − sign.")])

apps = applications([
    ("Area and flooring", "A square room with an area of 20.25 m<sup>2</sup> has sides of √20.25 = 4.5 m, so you know how much skirting board to buy."),
    ("Volume and packaging", "A cube-shaped box must hold 1000 cm<sup>3</sup>. Its edge is ∛1000 = 10 cm."),
    ("Computing", "Computer memory doubles in powers of 2: 2<sup>10</sup> = 1024 bytes is one kibibyte, and colours are stored using 2<sup>8</sup> = 256 levels."),
    ("Science", "The strength of light or sound falls with the square of distance: twice as far away gives 1/2<sup>2</sup> = 1/4 of the intensity.")])

summ = summary([
    "n<sup>2</sup> = n × n and n<sup>3</sup> = n × n × n; x<sup>n</sup> multiplies n copies of x.",
    "√x is the positive number whose square is x; ∛x is the number whose cube is x; <sup>n</sup>√x is the number whose nth power is x.",
    "Know squares from 1<sup>2</sup> to 15<sup>2</sup> and cubes of 1, 2, 3, 4, 5 and 10, and their roots.",
    "Even powers of negative numbers are positive; odd powers are negative. ∛ of a negative number is negative.",
    "(a/b)<sup>2</sup> = a<sup>2</sup>/b<sup>2</sup>; count decimal places when squaring or cubing decimals.",
    "Estimate a root by finding the whole-number powers on either side: 7 &lt; √50 &lt; 8.",
    "From prime factors: halve the indices for a square root, divide them by 3 for a cube root."])

prac = practice([
    (p("Write down the value of") +
     p("(a) 13<sup>2</sup> &nbsp;&nbsp;(b) √196 &nbsp;&nbsp;(c) ∛125 &nbsp;&nbsp;(d) 10<sup>3</sup>"),
     "(a) 169 &nbsp;(b) 14 &nbsp;(c) 5 &nbsp;(d) 1000"),
    (p("Without using a calculator, work out") +
     p("(a) ∛1000 × 2<sup>4</sup> &nbsp;&nbsp;(b) (−3)<sup>3</sup> + (−2)<sup>4</sup> &nbsp;&nbsp;(c) <sup>5</sup>√32 + <sup>4</sup>√81"),
     "(a) 10 × 16 = 160 &nbsp;(b) −27 + 16 = −11 &nbsp;(c) 2 + 3 = 5"),
    (p("Without using a calculator, work out") +
     p("(a) 0.3<sup>3</sup> &nbsp;&nbsp;(b) √(64/121) &nbsp;&nbsp;(c) (1 1/2)<sup>2</sup>, giving your answer as a mixed number."),
     "(a) 0.027 &nbsp;(b) 8/11 &nbsp;(c) (3/2)<sup>2</sup> = 9/4 = 2 1/4"),
    (p("(a) Between which two consecutive integers does √130 lie?") +
     p("(b) Use your calculator to work out √(12.5<sup>2</sup> − 3.5<sup>2</sup>).") +
     p("(c) Find the value of <sup>5</sup>√7776."),
     "(a) 11 and 12 (121 &lt; 130 &lt; 144; √130 = 11.40&hellip;) &nbsp;(b) √(156.25 − 12.25) = √144 = 12 &nbsp;(c) 6"),
    (p("(a) Write 2744 as a product of its prime factors.") +
     p("(b) Hence find ∛2744.") +
     p("(c) Find the smallest positive integer n such that 2744n is a square number. Write down the square root of 2744n."),
     "(a) 2744 = 2<sup>3</sup> × 7<sup>3</sup> &nbsp;(b) 2 × 7 = 14 &nbsp;(c) every index must be even, so n = 2 × 7 = 14; 2744 × 14 = 38 416 = 2<sup>4</sup> × 7<sup>4</sup>, and √38 416 = 2<sup>2</sup> × 7<sup>2</sup> = 196")])

book = bookrefs([{'section': 'Section 1.2 <em>Number facts and sequences</em>: square and cube numbers and their roots', 'pages': '7&ndash;8', 'examples': 'Example on page 7', 'exercise': 'Exercise 5 (page 8)'}, {'section': 'Section 5.4 <em>Indices</em>: other powers and roots', 'pages': '189&ndash;192', 'examples': 'Examples on pages 190&ndash;192', 'exercise': 'Exercise 13 (page 191)'}])
res = resources(book, "C1.3 / E1.3", "13 (Core) and 32 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 4: Fractions, Decimals and Percentages",
                     "You will use proper and improper fractions, mixed numbers, decimals and percentages, convert between them, and (Extended) convert recurring decimals to fractions.")]
HTML = lesson(N, "Powers and Roots", "Topic 1: Number &middot; Lesson 3", parts)
