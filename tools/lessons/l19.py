import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 19
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 19.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.2", name="Algebraic manipulation", page="17 (Core) and 37 (Extended)",
    core=[("Simplify expressions by collecting like terms.",
           "Simplify means give the answer in its simplest form, e.g. 2a + 3b + 5a − 9b = 7a − 6b."),
          ("Expand products of algebraic expressions.",
           "e.g. expand 3x(2x − 4y). Includes products of two brackets involving one variable, e.g. expand (2x + 1)(x − 4)."),
          ("Factorise by extracting common factors.",
           "Factorise means factorise fully, e.g. 9x<sup>2</sup> + 15xy = 3x(3x + 5y).")],
    ext=[("Simplify expressions by collecting like terms; expand products of algebraic expressions (Extended notes).",
          "e.g. 2a<sup>2</sup> + 3ab − 1 + 5a<sup>2</sup> − 9ab + 4 = 7a<sup>2</sup> − 6ab + 3. e.g. expand 3x(2x − 4y), (3x + y)(x − 4y). Includes products of more than two brackets, e.g. expand (x − 2)(x + 3)(2x + 1)."),
         ("Factorise expressions of the form: ax + bx + kay + kby; a<sup>2</sup>x<sup>2</sup> − b<sup>2</sup>y<sup>2</sup>; a<sup>2</sup> + 2ab + b<sup>2</sup>; ax<sup>2</sup> + bx + c; ax<sup>3</sup> + bx<sup>2</sup> + cx.",
          "Factorise means factorise fully, e.g. 9x<sup>2</sup> + 15xy = 3x(3x + 5y)."),
         ("Complete the square for expressions in the form ax<sup>2</sup> + bx + c.", "")],
    extra_note="Sections 1 to 3 (except grouping and three brackets) are for all candidates; the factorising forms and completing the square in Section 4 are Extended only.")],
    p("You need Lesson 18 (terms, coefficients and expressions), Lesson 6 (calculating with negative numbers) and Lesson 1 (highest common factor). You should also know:") +
    ul(["the rules for signs: (−) × (−) = (+) and (−) × (+) = (−)",
        "the index rule x<sup>a</sup> × x<sup>b</sup> = x<sup>a+b</sup>, e.g. x × x<sup>2</sup> = x<sup>3</sup> (Lesson 7)"]))

intro = card(h2("Introduction") +
    p("Algebra is a language, and like any language it can say the same thing in many ways. The expressions x<sup>2</sup> + 5x + 6, (x + 3)(x + 2) and (x + 2.5)<sup>2</sup> − 0.25 are equal for every value of x, but each form is useful for a different job: the first is easy to differentiate, the second shows where the expression is zero, and the third shows its smallest value.") +
    p("Moving between forms is called <strong>algebraic manipulation</strong>. It is the toolkit for every later algebra lesson: solving equations, algebraic fractions, graphs and functions all depend on it.") +
    p("In this lesson you will <strong>simplify</strong> by collecting like terms, <strong>expand</strong> brackets, <strong>factorise</strong> by taking out common factors and (Extended) by grouping, difference of two squares and quadratic factorising, and <strong>complete the square</strong>."))

s1 = card(h2("1. Simplifying by Collecting Like Terms") +
    p("<strong>Like terms</strong> have exactly the same letters raised to the same powers. 3x<sup>2</sup> and 5x<sup>2</sup> are like terms; 3x<sup>2</sup> and 5x are not; xy and yx are like terms, because xy = yx. To collect like terms, add or subtract their coefficients and keep the letter part unchanged: 3x<sup>2</sup> + 5x<sup>2</sup> = (3 + 5)x<sup>2</sup> = 8x<sup>2</sup>.") +
    p("Each term carries the sign in front of it. Underline or group the like terms, then combine them.") +
    worked(1, p("Simplify (a) 3x + 2y − 5x + 4y, (b) 2a + 3b + 5a − 9b, (c) 3p<sup>3</sup> + 5px<sup>2</sup> − 2p<sup>3</sup> + 4px<sup>2</sup>, (d) 2a<sup>2</sup> + 3ab − 1 + 5a<sup>2</sup> − 9ab + 4."),
           p("(a) (3x − 5x) + (2y + 4y) = <strong>−2x + 6y</strong>.") +
           p("(b) (2a + 5a) + (3b − 9b) = <strong>7a − 6b</strong>.") +
           p("(c) (3p<sup>3</sup> − 2p<sup>3</sup>) + (5px<sup>2</sup> + 4px<sup>2</sup>) = <strong>p<sup>3</sup> + 9px<sup>2</sup></strong>.") +
           p("(d) (2a<sup>2</sup> + 5a<sup>2</sup>) + (3ab − 9ab) + (−1 + 4) = <strong>7a<sup>2</sup> − 6ab + 3</strong>.") +
           p("Check (a) with x = 1, y = 1: 3 + 2 − 5 + 4 = 4 and −2 + 6 = 4 ✓", "color:#4A5568;")) +
    p("When terms are <strong>multiplied</strong>, multiply the numbers and then the letters, using index rules for powers of the same letter: 3a × 4b = 12ab, &nbsp;2x × 5x = 10x<sup>2</sup>, &nbsp;4x × x<sup>2</sup> = 4x<sup>3</sup>.") +
    note("Take care", "Unlike terms cannot be combined: 5x + 3 is <strong>not</strong> 8x, and x<sup>2</sup> + x is <strong>not</strong> x<sup>3</sup>. Adding needs like terms; multiplying does not (x<sup>2</sup> × x = x<sup>3</sup>)."))

s2 = card(h2("2. Expanding Brackets") +
    p("To <strong>expand</strong> (multiply out) a bracket, multiply <strong>every</strong> term inside by the term outside. Then collect like terms.") +
    worked(2, p("Expand and simplify (a) 3x(2x − 5), (b) 3x(2x − 4y), (c) 3(2x + 1) − 2(x − 4)."),
           p("(a) 3x × 2x − 3x × 5 = <strong>6x<sup>2</sup> − 15x</strong>.") +
           p("(b) 3x × 2x − 3x × 4y = <strong>6x<sup>2</sup> − 12xy</strong>.") +
           p("(c) 6x + 3 − 2x + 8 = <strong>4x + 11</strong>. The −2 multiplies both terms: −2 × (−4) = +8.") +
           p("Check (c) with x = 1: 3 × 3 − 2 × (−3) = 15 and 4 + 11 = 15 ✓", "color:#4A5568;")) +
    p("To expand a product of <strong>two brackets</strong>, multiply each term in the first bracket by each term in the second: (a + b)(c + d) = ac + ad + bc + bd. Figure 19.1 shows this as the area of a rectangle split into four parts.") +
    fig("fig19-1-area-model.png", 1, "The area of a rectangle with sides x + 3 and x + 2 is made of four parts: x<sup>2</sup>, 3x, 2x and 6.",
        "A rectangle with width x + 3 and height x + 2 divided into four parts: x squared, 3x, 2x and 6. Below: (x + 3)(x + 2) = x squared + 3x + 2x + 6 = x squared + 5x + 6.", 560) +
    worked(3, p("Expand and simplify (a) (x + 3)(x + 2), (b) (2x + 1)(x − 4), (c) (x − 5)<sup>2</sup>, (d) (3x + y)(x − 4y), (e) (x − 2)(x + 3)(2x + 1)."),
           p("(a) x<sup>2</sup> + 2x + 3x + 6 = <strong>x<sup>2</sup> + 5x + 6</strong>.") +
           p("(b) 2x<sup>2</sup> − 8x + x − 4 = <strong>2x<sup>2</sup> − 7x − 4</strong>.") +
           p("(c) (x − 5)(x − 5) = x<sup>2</sup> − 5x − 5x + 25 = <strong>x<sup>2</sup> − 10x + 25</strong>.") +
           p("(d) [Extended] 3x<sup>2</sup> − 12xy + xy − 4y<sup>2</sup> = <strong>3x<sup>2</sup> − 11xy − 4y<sup>2</sup></strong>.") +
           p("(e) [Extended] Expand two brackets first: (x − 2)(x + 3) = x<sup>2</sup> + x − 6. Then (x<sup>2</sup> + x − 6)(2x + 1) = 2x<sup>3</sup> + x<sup>2</sup> + 2x<sup>2</sup> + x − 12x − 6 = <strong>2x<sup>3</sup> + 3x<sup>2</sup> − 11x − 6</strong>.") +
           p("Check (e) with x = 1: (−1)(4)(3) = −12 and 2 + 3 − 11 − 6 = −12 ✓", "color:#4A5568;")) +
    note("Take care", "(x − 5)<sup>2</sup> is <strong>not</strong> x<sup>2</sup> + 25 or x<sup>2</sup> − 25. Write the bracket twice and expand to get the middle term −10x. A minus sign in front of a bracket changes the sign of <strong>every</strong> term inside it."))

s3 = card(h2("3. Factorising: Common Factors and Grouping") +
    p("<strong>Factorising</strong> is the reverse of expanding: it writes an expression as a product (Figure 19.2). To factorise by extracting a common factor, find the HCF of all the terms (the numbers and the letters), write it outside a bracket, and divide each term by it to fill the bracket.") +
    fig("fig19-2-expand-factorise.png", 2, "Expanding turns a product into a sum of terms; factorising turns it back into a product.",
        "Two boxes. Left: 3x(2x + 3), labelled a product. Right: 6x squared + 9x, labelled a sum of terms. An arrow labelled expand goes from left to right; an arrow labelled factorise goes from right to left. Below: the HCF of 6x squared and 9x is 3x.", 600) +
    worked(4, p("Factorise fully (a) 6x<sup>2</sup> + 9x, (b) 9x<sup>2</sup> + 15xy, (c) 18m<sup>2</sup> − 24mn, (d) 5a<sup>2</sup> − 20a + 15."),
           p("(a) HCF of 6x<sup>2</sup> and 9x is 3x: <strong>3x(2x + 3)</strong>.") +
           p("(b) HCF is 3x: <strong>3x(3x + 5y)</strong>.") +
           p("(c) HCF is 6m: <strong>6m(3m − 4n)</strong>.") +
           p("(d) HCF is 5: <strong>5(a<sup>2</sup> − 4a + 3)</strong>. (Extended candidates can go further: 5(a − 1)(a − 3); see Section 4.)") +
           p("Check: expand each answer to get back the question, e.g. 3x(2x + 3) = 6x<sup>2</sup> + 9x ✓", "color:#4A5568;")) +
    note("Take care", "&ldquo;Factorise fully&rdquo; means take out the <strong>highest</strong> common factor. 6x<sup>2</sup> + 9x = 3(2x<sup>2</sup> + 3x) is true but not finished, because x is still common to both terms in the bracket.") +
    h3("Factorising by grouping [Extended]") +
    p("An expression with four terms of the form ax + bx + kay + kby can often be factorised in pairs. Factorise each pair so that the <strong>same bracket</strong> appears twice, then take that bracket out as a common factor.") +
    worked(5, p("Factorise (a) ax + bx + 2ay + 2by, (b) 6xy + 4x − 9y − 6."),
           p("(a) x(a + b) + 2y(a + b) = <strong>(a + b)(x + 2y)</strong>.") +
           p("(b) 2x(3y + 2) − 3(3y + 2) = <strong>(3y + 2)(2x − 3)</strong>. Taking out −3 from the second pair makes the brackets match: −9y − 6 = −3(3y + 2).") +
           p("Check (b): (3y + 2)(2x − 3) = 6xy − 9y + 4x − 6 ✓", "color:#4A5568;")))

s4 = card(h2("4. Factorising Quadratics and Completing the Square [Extended]") +
    p("Three special forms are worth recognising at sight:") +
    table(["Form", "Example"], [
        ["Difference of two squares<br><span style=\"font-weight:normal;\">a<sup>2</sup>x<sup>2</sup> − b<sup>2</sup>y<sup>2</sup> = (ax − by)(ax + by)</span>", "9x<sup>2</sup> − 16y<sup>2</sup> = (3x − 4y)(3x + 4y)"],
        ["Perfect square<br><span style=\"font-weight:normal;\">a<sup>2</sup> + 2ab + b<sup>2</sup> = (a + b)<sup>2</sup></span>", "x<sup>2</sup> + 10x + 25 = (x + 5)<sup>2</sup>"],
        ["Perfect square (minus)<br><span style=\"font-weight:normal;\">a<sup>2</sup> − 2ab + b<sup>2</sup> = (a − b)<sup>2</sup></span>", "4x<sup>2</sup> − 12x + 9 = (2x − 3)<sup>2</sup>"]]) +
    p("For a quadratic x<sup>2</sup> + bx + c, find two numbers that <strong>multiply to c</strong> and <strong>add to b</strong>. For ax<sup>2</sup> + bx + c with a ≠ 1, find two numbers that multiply to <strong>ac</strong> and add to b, split the middle term with them, then factorise by grouping.") +
    worked(6, p("Factorise (a) x<sup>2</sup> + 7x + 12, (b) x<sup>2</sup> − 2x − 15, (c) 2x<sup>2</sup> + 5x − 3, (d) 6x<sup>2</sup> − 7x − 3."),
           p("(a) 3 × 4 = 12 and 3 + 4 = 7: <strong>(x + 3)(x + 4)</strong>.") +
           p("(b) −5 × 3 = −15 and −5 + 3 = −2: <strong>(x − 5)(x + 3)</strong>.") +
           p("(c) ac = −6; 6 × (−1) = −6 and 6 + (−1) = 5. So 2x<sup>2</sup> + 6x − x − 3 = 2x(x + 3) − 1(x + 3) = <strong>(2x − 1)(x + 3)</strong>.") +
           p("(d) ac = −18; −9 × 2 = −18 and −9 + 2 = −7. So 6x<sup>2</sup> − 9x + 2x − 3 = 3x(2x − 3) + 1(2x − 3) = <strong>(3x + 1)(2x − 3)</strong>.") +
           p("Check (d): (3x + 1)(2x − 3) = 6x<sup>2</sup> − 9x + 2x − 3 = 6x<sup>2</sup> − 7x − 3 ✓", "color:#4A5568;")) +
    p("To <strong>factorise fully</strong>, always take out a common factor first, then look at what is left in the bracket.") +
    worked(7, p("Factorise fully (a) 2x<sup>2</sup> − 50, (b) 2x<sup>3</sup> − 8x<sup>2</sup> + 6x, (c) 9p<sup>2</sup> + 6pq − 3q<sup>2</sup>, (d) 8k<sup>2</sup> − 2k − 10."),
           p("(a) 2(x<sup>2</sup> − 25) = <strong>2(x − 5)(x + 5)</strong>.") +
           p("(b) 2x(x<sup>2</sup> − 4x + 3) = <strong>2x(x − 1)(x − 3)</strong>.") +
           p("(c) 3(3p<sup>2</sup> + 2pq − q<sup>2</sup>) = <strong>3(3p − q)(p + q)</strong>.") +
           p("(d) 2(4k<sup>2</sup> − k − 5) = <strong>2(4k − 5)(k + 1)</strong>.") +
           p("Not every bracket factorises again: 14x<sup>2</sup> + 21x − 7 = 7(2x<sup>2</sup> + 3x − 1), and no two integers multiply to −2 and add to 3, so this is fully factorised.", "color:#4A5568;")) +
    h3("Completing the square") +
    p("<strong>Completing the square</strong> writes a quadratic in the form (x + p)<sup>2</sup> + q. Figure 19.3 shows why it works: x<sup>2</sup> + 6x is a square with two strips of 3x, and it needs a corner of 3 × 3 = 9 to make the full square (x + 3)<sup>2</sup>.") +
    fig("fig19-3-completing-square.png", 3, "x<sup>2</sup> + 6x is a square x<sup>2</sup> and two strips 3x. Adding the missing corner 9 would make (x + 3)<sup>2</sup>, so x<sup>2</sup> + 6x = (x + 3)<sup>2</sup> − 9.",
        "An area diagram. A square of side x labelled x squared, two rectangles of 3 by x labelled 3x, and a dashed missing corner square of 3 by 3 labelled 9. Together they would make a square of side x + 3. Text: x squared + 6x = (x + 3) squared minus 9. Half of 6 is 3; the missing corner is 3 x 3 = 9.", 520) +
    formula("x<sup>2</sup> + bx + c = (x + b/2)<sup>2</sup> − (b/2)<sup>2</sup> + c",
            "Halve the coefficient of x, square the bracket, then subtract the square of that half. For ax<sup>2</sup> + bx + c, take a out of the x terms first.") +
    worked(8, p("(a) Write x<sup>2</sup> + 6x + 2 in the form (x + p)<sup>2</sup> + q. Hence write down the minimum value of x<sup>2</sup> + 6x + 2.") +
              p("(b) Write x<sup>2</sup> − 5x + 1 in the form (x + p)<sup>2</sup> + q.") +
              p("(c) Write 2x<sup>2</sup> + 12x + 5 in the form a(x + p)<sup>2</sup> + q."),
           p("(a) Half of 6 is 3: (x + 3)<sup>2</sup> − 9 + 2 = <strong>(x + 3)<sup>2</sup> − 7</strong>. A square is never negative, so the minimum value is <strong>−7</strong>, when x = −3.") +
           p("(b) Half of −5 is −5/2: (x − 5/2)<sup>2</sup> − 25/4 + 1 = <strong>(x − 5/2)<sup>2</sup> − 21/4</strong>.") +
           p("(c) 2(x<sup>2</sup> + 6x) + 5 = 2[(x + 3)<sup>2</sup> − 9] + 5 = 2(x + 3)<sup>2</sup> − 18 + 5 = <strong>2(x + 3)<sup>2</sup> − 13</strong>.") +
           p("Check (c): 2(x<sup>2</sup> + 6x + 9) − 13 = 2x<sup>2</sup> + 12x + 18 − 13 = 2x<sup>2</sup> + 12x + 5 ✓", "color:#4A5568;")) +
    note("Take care", "In (c), the −9 inside the square bracket is also multiplied by 2, giving −18. Forgetting this is the most common error when a ≠ 1. Always check by expanding your answer."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;(x + 3)<sup>2</sup> = x<sup>2</sup> + 9.&rdquo;",
     "(x + 3)<sup>2</sup> = (x + 3)(x + 3) = <strong>x<sup>2</sup> + 6x + 9</strong>. Squaring a bracket gives a middle term: test with x = 1, where (1 + 3)<sup>2</sup> = 16, not 10."),
    ("&ldquo;−2(x − 4) = −2x − 8.&rdquo;",
     "The −2 multiplies both terms: −2 × x = −2x and −2 × (−4) = +8, so −2(x − 4) = <strong>−2x + 8</strong>.")])

apps = applications([
    ("Design and building", "A garden x m by x m extended by 3 m one way and 2 m the other has area (x + 3)(x + 2) = x<sup>2</sup> + 5x + 6 square metres: the extra area is 5x + 6."),
    ("Mental arithmetic", "Factorising speeds up calculations: 99 × 101 = (100 − 1)(100 + 1) = 100<sup>2</sup> − 1 = 9999, and 47<sup>2</sup> = (50 − 3)<sup>2</sup> = 2500 − 300 + 9 = 2209."),
    ("Maximum and minimum", "Completing the square finds the highest point of a ball&rsquo;s path or the lowest cost in business models, without drawing a graph."),
    ("Computing", "Computer algebra systems and programmers factorise formulas to need fewer multiplications, so programs run faster: ax + bx needs two multiplications, (a + b)x needs one.")])

summ = summary([
    "Like terms have the same letters and powers; collect them by adding their coefficients: 2a + 3b + 5a − 9b = 7a − 6b.",
    "Expand by multiplying every term in one bracket by every term in the other: (2x + 1)(x − 4) = 2x<sup>2</sup> − 7x − 4.",
    "Factorise fully by taking out the HCF of all the terms: 9x<sup>2</sup> + 15xy = 3x(3x + 5y).",
    "[E] Four terms: group in pairs so the same bracket appears twice: ax + bx + kay + kby = (a + b)(x + ky).",
    "[E] a<sup>2</sup>x<sup>2</sup> − b<sup>2</sup>y<sup>2</sup> = (ax − by)(ax + by); a<sup>2</sup> + 2ab + b<sup>2</sup> = (a + b)<sup>2</sup>; for ax<sup>2</sup> + bx + c use two numbers that multiply to ac and add to b.",
    "[E] Complete the square: x<sup>2</sup> + bx + c = (x + b/2)<sup>2</sup> − (b/2)<sup>2</sup> + c; the minimum value is the constant at the end."])

prac = practice([
    (p("Simplify (a) 7m + 4n − 2m + 6n, (b) 10a − 4b + 2a + 3b − 5b, (c) 5kx<sup>2</sup> − k + 3kx<sup>2</sup> + 2k − 4kx<sup>2</sup>."),
     "(a) <strong>5m + 10n</strong> &nbsp;(b) <strong>12a − 6b</strong> &nbsp;(c) <strong>4kx<sup>2</sup> + k</strong>"),
    (p("Expand and simplify (a) 5m(2m + 3n), (b) (2a + 3)(a − 2), (c) 4(3x − 2) − 3(x − 5)."),
     "(a) <strong>10m<sup>2</sup> + 15mn</strong> &nbsp;(b) 2a<sup>2</sup> − 4a + 3a − 6 = <strong>2a<sup>2</sup> − a − 6</strong> &nbsp;(c) 12x − 8 − 3x + 15 = <strong>9x + 7</strong>"),
    (p("Factorise fully (a) 12x<sup>2</sup> + 8x, (b) 18m<sup>2</sup> − 24mn, (c) 16xy − 24x<sup>2</sup>."),
     "(a) <strong>4x(3x + 2)</strong> &nbsp;(b) <strong>6m(3m − 4n)</strong> &nbsp;(c) <strong>8x(2y − 3x)</strong>"),
    (p("Factorise (a) x<sup>2</sup> − 3x − 28, (b) 4x<sup>2</sup> − 25y<sup>2</sup>, (c) 3x<sup>2</sup> + 10x − 8, (d) xy + 3x − 2y − 6."),
     "(a) <strong>(x − 7)(x + 4)</strong> &nbsp;(b) <strong>(2x − 5y)(2x + 5y)</strong> &nbsp;(c) ac = −24: 12 and −2, so 3x<sup>2</sup> + 12x − 2x − 8 = <strong>(3x − 2)(x + 4)</strong> &nbsp;(d) x(y + 3) − 2(y + 3) = <strong>(x − 2)(y + 3)</strong>"),
    (p("(a) Expand and simplify (x + 1)(x − 3)(2x + 5).") +
     p("(b) Write x<sup>2</sup> − 8x + 21 in the form (x − a)<sup>2</sup> + b. Hence write down the minimum value of x<sup>2</sup> − 8x + 21.") +
     p("(c) Write 2x<sup>2</sup> + 8x − 3 in the form p(x + q)<sup>2</sup> + r."),
     "(a) (x<sup>2</sup> − 2x − 3)(2x + 5) = <strong>2x<sup>3</sup> + x<sup>2</sup> − 16x − 15</strong> &nbsp;(b) (x − 4)<sup>2</sup> − 16 + 21 = <strong>(x − 4)<sup>2</sup> + 5</strong>; minimum value <strong>5</strong> (when x = 4) &nbsp;(c) 2[(x + 2)<sup>2</sup> − 4] − 3 = <strong>2(x + 2)<sup>2</sup> − 11</strong>")])

book = bookrefs([
    {'section': 'Section 2.4 <em>Brackets and simplifying</em>: collecting like terms and expanding brackets', 'pages': '64&ndash;66', 'examples': 'Examples on pages 64, 65 and 66', 'exercise': 'Chapter 2 Exercises 9&ndash;11 (pages 64&ndash;66)'},
    {'section': 'Section 2.9 <em>Factorising</em>: common factors, grouping, difference of two squares and quadratic expressions', 'pages': '84&ndash;86', 'examples': 'Examples on pages 84, 85 and 86', 'exercise': 'Chapter 2 Exercises 23&ndash;26 (pages 84&ndash;86)'},
    {'section': 'Section 2.10 <em>Quadratic equations</em>: completing the square', 'pages': '87&ndash;92'}])
res = resources(book, "C2.2 / E2.2", "17 (Core) and 37 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 20: Algebraic Fractions",
                     "You will add, subtract, multiply and divide algebraic fractions, and use factorising to simplify rational expressions.")]
HTML = lesson(N, "Algebraic Manipulation", "Topic 2: Algebra and Graphs &middot; Lesson 19", parts)
