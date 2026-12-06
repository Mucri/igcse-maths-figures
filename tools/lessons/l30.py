import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 30
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 30.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.13", name="Functions", page="42 (Extended)",
    core=[],
    ext=[("Understand functions, domain and range and use function notation.",
          "Examples include: f(x) = 3x − 5; g(x) = 3(x + 4)/5; h(x) = 2x² + 3."),
         ("Understand and find inverse functions f⁻¹(x).", ""),
         ("Form composite functions as defined by gf(x) = g(f(x)).",
          "e.g. f(x) = 3/(x + 2) and g(x) = (3x + 5)². Find fg(x). Give your answer as a fraction in its simplest form. Candidates are <strong>not</strong> expected to find the domains and ranges of composite functions. This topic may include mapping diagrams.")],
    extra_note="C2.13 is Extended content only.")],
    p("You need Lesson 18 (substitution), Lesson 19 (expanding brackets), Lesson 20 (algebraic fractions), Lesson 22 (solving equations and changing the subject of a formula) and Lesson 27 (graphs of functions). You should also know:") +
    ul(["how to substitute negative numbers and fractions into an expression",
        "how to rearrange a formula such as y = 3x − 2 to make x the subject"]))

intro = card(h2("Introduction") +
    p("A vending machine is a good picture of a function: you put in a code and exactly one item comes out. Put in the same code again and you get the same item. A <strong>function</strong> is a rule that takes an input number and gives exactly one output number.") +
    p("You have used functions all through Topic 2 without the name: every graph y = 2x + 1 or y = x² − 4 is the graph of a function. <strong>Function notation</strong> such as f(x) = 2x + 1 gives each rule a name, so you can write f(3) = 7 instead of &ldquo;when x = 3, y = 7&rdquo;.") +
    p("In this lesson you will use function notation and mapping diagrams, find the <strong>domain</strong> and <strong>range</strong> of a function, find an <strong>inverse function</strong> that undoes a function, and combine two functions into a <strong>composite function</strong>. This is the last lesson of Topic 2."))

s1 = card(h2("1. Functions and Function Notation") +
    p("A function maps each input to <strong>exactly one</strong> output. A <strong>mapping diagram</strong> shows this with arrows: from a function, every input has exactly one arrow leaving it (Figure 30.1). A rule that sends one input to two outputs, such as &ldquo;take the positive and negative square root&rdquo;, is not a function.") +
    fig("fig30-1-mapping-diagrams.png", 1, "Left: f(x) = 2x + 1 sends each input to exactly one output. Right: x → ±√x sends 4 to both 2 and −2, so it is not a function.",
        "Two mapping diagrams. Left, titled f(x) = 2x + 1, a function: inputs -1, 0, 1, 2 each have one arrow to outputs -1, 1, 3, 5. Right, titled x maps to plus or minus root x, not a function: inputs 1, 4 and 9 each have two arrows, to 1 and -1, 2 and -2, 3 and -3.", 720) +
    table(["Notation", "Meaning"], [
        ["f(x) = 2x + 1", "the function f doubles x and adds 1"],
        ["f: x ↦ 2x + 1", "another way to write the same function (&ldquo;f maps x to 2x + 1&rdquo;)"],
        ["f(3) = 7", "the output of f when the input is 3 is 7"],
        ["f(a), f(2x)", "replace every x in the rule by a, or by 2x: f(2x) = 2(2x) + 1 = 4x + 1"]]) +
    worked(1, p("f(x) = 3x − 5 &nbsp;&nbsp; g(x) = 3(x + 4)/5 &nbsp;&nbsp; h(x) = 2x² + 3") +
              p("(a) Work out f(4), g(−9) and h(−2). &nbsp;(b) Find f(2x) in its simplest form.") +
              p("(c) Solve f(x) = 13. &nbsp;(d) Solve h(x) = 21."),
           p("(a) f(4) = 3(4) − 5 = <strong>7</strong>. g(−9) = 3(−9 + 4)/5 = 3(−5)/5 = <strong>−3</strong>. h(−2) = 2(−2)² + 3 = 2(4) + 3 = <strong>11</strong>.") +
           p("(b) f(2x) = 3(2x) − 5 = <strong>6x − 5</strong>.") +
           p("(c) 3x − 5 = 13, so 3x = 18 and <strong>x = 6</strong>.") +
           p("(d) 2x² + 3 = 21, so 2x² = 18, x² = 9 and <strong>x = 3 or x = −3</strong>.") +
           p("Check: h(3) = 2(9) + 3 = 21 and h(−3) = 2(9) + 3 = 21 ✓. Two different inputs can give the same output; one input can never give two outputs.", "color:#4A5568;")) +
    note("Take care", "f(x) is <strong>not</strong> f × x. The brackets hold the input. In h(−2) = 2(−2)² + 3, square the −2 first: (−2)² = 4, not −4."))

s2 = card(h2("2. Domain and Range") +
    p("The <strong>domain</strong> is the set of all input values a function is allowed to take. The <strong>range</strong> is the set of all output values it gives. If no domain is stated, take the domain to be all real numbers (ℝ) that the rule can use.") +
    table(["Function", "Domain", "Range"], [
        ["f(x) = 2x + 1", "all real numbers", "all real numbers"],
        ["f(x) = x³", "all real numbers", "all real numbers"],
        ["g(x) = x² − 4", "all real numbers", "g(x) ≥ −4"],
        ["f(x) = 2x + 1, 0 ≤ x ≤ 5", "0 ≤ x ≤ 5 (given)", "1 ≤ f(x) ≤ 11"],
        ["h(x) = 1/(x − 3)", "all real numbers except x = 3", "all real numbers except 0"]]) +
    fig("fig30-2-range.png", 2, "x² is never negative, so g(x) = x² − 4 is never less than −4: the range is g(x) ≥ −4.",
        "Graph of g(x) = x squared minus 4, a U-shaped curve with lowest point (0, -4), crossing the x-axis at -2 and 2. A dashed red line at y = -4 is labelled range: g(x) greater than or equal to -4.", 680) +
    p("Two values are never allowed in the domain: a value that makes a <strong>denominator zero</strong>, and a value that makes the expression inside a <strong>square root negative</strong>. For example, √(x − 2) needs x ≥ 2.") +
    worked(2, p("(a) f(x) = 5 − 2x, with domain −1 ≤ x ≤ 4. Find the range of f.") +
              p("(b) g(x) = x² + 1, for all real x. Write down the range of g.") +
              p("(c) h(x) = 4/(2x − 6). Which value of x must be excluded from the domain of h?"),
           p("(a) f is a straight line, so its outputs lie between the outputs at the ends. f(−1) = 5 + 2 = 7 and f(4) = 5 − 8 = −3. Range: <strong>−3 ≤ f(x) ≤ 7</strong>.") +
           p("(b) x² ≥ 0, so x² + 1 ≥ 1. Range: <strong>g(x) ≥ 1</strong>.") +
           p("(c) The denominator is zero when 2x − 6 = 0, so <strong>x = 3</strong> must be excluded.") +
           p("Check (a): the gradient is negative, so the largest output comes from the smallest input; write the range with the smaller number first.", "color:#4A5568;")) +
    note("Take care", "Write the range using the <strong>output</strong> letter, f(x) or y, not x. &ldquo;x ≥ −4&rdquo; is the wrong answer for the range of g(x) = x² − 4; it should be g(x) ≥ −4."))

s3 = card(h2("3. Inverse Functions") +
    p("The <strong>inverse function</strong> f⁻¹ undoes f: if f(2) = 4, then f⁻¹(4) = 2. To find f⁻¹(x):") +
    ul(["write y = f(x)",
        "interchange x and y",
        "make y the subject",
        "write y as f⁻¹(x)"]) +
    worked(3, p("(a) f(x) = 3x − 2. Find f⁻¹(x) and work out f⁻¹(10).") +
              p("(b) g(x) = 2x + 5. Find g⁻¹(x)."),
           p("(a) y = 3x − 2. Interchange: x = 3y − 2. Then x + 2 = 3y, so y = (x + 2)/3. <strong>f⁻¹(x) = (x + 2)/3</strong>, and f⁻¹(10) = 12/3 = <strong>4</strong>.") +
           p("(b) y = 2x + 5. Interchange: x = 2y + 5, so x − 5 = 2y. <strong>g⁻¹(x) = (x − 5)/2</strong>.") +
           p("Check (a): f(4) = 3(4) − 2 = 10, and f⁻¹(10) = 4 takes us back ✓.", "color:#4A5568;")) +
    worked(4, p("Find the inverse of each function.") +
              p("(a) g(x) = 3(x + 4)/5 &nbsp;&nbsp; (b) f(x) = 3/(x + 2)"),
           p("(a) x = 3(y + 4)/5. Multiply by 5: 5x = 3(y + 4) = 3y + 12. So 3y = 5x − 12 and <strong>g⁻¹(x) = (5x − 12)/3</strong>.") +
           p("(b) x = 3/(y + 2). Multiply by (y + 2): x(y + 2) = 3, so xy + 2x = 3, xy = 3 − 2x and <strong>f⁻¹(x) = (3 − 2x)/x</strong>.") +
           p("Check (b): f(1) = 3/3 = 1 and f⁻¹(1) = (3 − 2)/1 = 1 ✓; f(4) = 3/6 = 0.5 and f⁻¹(0.5) = 2/0.5 = 4 ✓.", "color:#4A5568;")) +
    fig("fig30-3-inverse.png", 3, "The graph of f⁻¹ is the reflection of the graph of f in the line y = x: the point (2, 4) on f becomes (4, 2) on f⁻¹.",
        "Graphs of f(x) = 3x - 2 (steep blue line) and its inverse (x + 2)/3 (shallow orange line), with the dashed line y = x between them. The point (2, 4) on f and the point (4, 2) on the inverse are joined by a dotted line that crosses y = x at right angles. The two lines meet on y = x at (1, 1).", 620) +
    note("Take care", "f⁻¹(x) is the inverse function, <strong>not</strong> 1/f(x). For f(x) = 3x − 2, f⁻¹(x) = (x + 2)/3, but 1/f(x) = 1/(3x − 2)."))

s4 = card(h2("4. Composite Functions") +
    p("A <strong>composite function</strong> applies one function to the output of another. gf(x) means g(f(x)): apply <strong>f first</strong>, then g. Read it from the right, the function next to x acts first.") +
    formula("gf(x) = g(f(x))", "fg(x) = f(g(x)) is usually different. ff(x) = f(f(x)) applies f twice.") +
    worked(5, p("f(x) = 2x + 1 and g(x) = x².") +
              p("(a) Work out gf(3). &nbsp;(b) Find gf(x) and fg(x). &nbsp;(c) Find ff(x)."),
           p("(a) f(3) = 7, then g(7) = 49. So <strong>gf(3) = 49</strong>.") +
           p("(b) gf(x) = g(2x + 1) = (2x + 1)² = <strong>4x² + 4x + 1</strong>. fg(x) = f(x²) = <strong>2x² + 1</strong>.") +
           p("(c) ff(x) = f(2x + 1) = 2(2x + 1) + 1 = <strong>4x + 3</strong>.") +
           p("Check: put x = 3 into 4x² + 4x + 1: 36 + 12 + 1 = 49 ✓. Since gf(x) ≠ fg(x), the order matters.", "color:#4A5568;")) +
    worked(6, p("(a) f(x) = 3x − 2 and g(x) = 1/x. Find gf(x).") +
              p("(b) f(x) = 3/(x + 2) and g(x) = (3x + 5)². Find fg(x). Give your answer as a fraction in its simplest form."),
           p("(a) gf(x) = g(3x − 2) = <strong>1/(3x − 2)</strong>.") +
           p("(b) fg(x) = f((3x + 5)²) = 3/((3x + 5)² + 2). Expand: (3x + 5)² + 2 = 9x² + 30x + 25 + 2 = 9x² + 30x + 27 = 3(3x² + 10x + 9).") +
           p("So fg(x) = 3/(3(3x² + 10x + 9)) = <strong>1/(3x² + 10x + 9)</strong>.") +
           p("Check (b) with x = 0: g(0) = 25 and f(25) = 3/27 = 1/9; the answer gives 1/9 ✓.", "color:#4A5568;")) +
    note("Take care", "fg(x) does <strong>not</strong> mean f(x) × g(x). Replace every x in the rule for f by the whole expression g(x), in brackets."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;f⁻¹(x) means 1/f(x), so if f(x) = 3x − 2 then f⁻¹(x) = 1/(3x − 2).&rdquo;",
     "f⁻¹ is the function that <strong>undoes</strong> f. Interchange x and y and rearrange: f⁻¹(x) = <strong>(x + 2)/3</strong>."),
    ("&ldquo;fg(x) means do f first, then g.&rdquo;",
     "fg(x) = f(g(x)): the function nearest to x acts first, so <strong>g first, then f</strong>. With f(x) = 2x + 1 and g(x) = x², fg(3) = f(9) = 19, but gf(3) = g(7) = 49.")])

apps = applications([
    ("Currency exchange", "A function converts dollars to euros; its inverse converts euros back to dollars. Banks publish both rates."),
    ("Temperature", "F = 9C/5 + 32 converts Celsius to Fahrenheit; the inverse, C = 5(F − 32)/9, converts back."),
    ("Shopping", "A 20% discount followed by 10% sales tax is a composite function of the price: the order the shop applies them in is written into its till software."),
    ("Computing and codes", "Spreadsheet formulas and computer programs are built from functions; an encryption function scrambles a message and its inverse decodes it.")])

summ = summary([
    "A function maps each input to exactly one output; f(3) is the output when the input is 3.",
    "The domain is the set of inputs; the range is the set of outputs. Exclude values that make a denominator zero or a square root negative.",
    "Write a range using f(x) or y, e.g. g(x) ≥ −4.",
    "To find f⁻¹(x): write y = f(x), interchange x and y, make y the subject. The graph of f⁻¹ is the reflection of f in y = x.",
    "<strong>gf(x) = g(f(x))</strong>: apply f first, then g. In general gf(x) ≠ fg(x)."])

terms = key_terms(2, [
    ["Expression", "A collection of terms with no equals sign, e.g. 3x + 2y − 5"],
    ["Equation", "A statement that two expressions are equal, true only for certain values, e.g. 2x + 1 = 7"],
    ["Formula", "A rule connecting quantities, e.g. A = πr²; you can change its subject"],
    ["Identity", "A statement true for all values, e.g. 2(x + 3) ≡ 2x + 6"],
    ["Term / coefficient", "A term is one part of an expression, e.g. 5x²; its coefficient is the number in front, 5"],
    ["Expand / factorise", "Expand: multiply out brackets. Factorise: write as a product, e.g. x² − 9 = (x − 3)(x + 3)"],
    ["Completing the square", "Writing x² + bx + c as (x + p)² + q, e.g. x² − 4x + 3 = (x − 2)² − 1"],
    ["Algebraic fraction", "A fraction with algebra in the numerator or denominator, e.g. (x + 1)/(x − 2)"],
    ["Index", "The power in xⁿ; the laws of indices apply to letters as well as numbers"],
    ["Inequality / region", "A statement using &lt;, &gt;, ≤ or ≥; a region on a graph is the set of points satisfying inequalities"],
    ["Sequence / nth term", "An ordered list of numbers; the nth term is a formula for any term, e.g. 3n + 2"],
    ["Direct / inverse proportion", "y ∝ x means y = kx; y ∝ 1/x means y = k/x"],
    ["Gradient", "The steepness of a line or curve: vertical change ÷ horizontal change"],
    ["Asymptote", "A line that a curve approaches but never reaches, e.g. x = 0 and y = 0 for y = 1/x"],
    ["Turning point", "A point where a curve changes from going up to going down (maximum) or down to up (minimum)"],
    ["Derivative", "The gradient function dy/dx; if y = axⁿ, dy/dx = naxⁿ⁻¹"],
    ["Stationary point", "A point where dy/dx = 0"],
    ["Function", "A rule mapping each input to exactly one output, e.g. f(x) = 3x − 5"],
    ["Domain / range", "The set of inputs of a function / the set of its outputs"],
    ["Inverse function", "f⁻¹(x), the function that undoes f"],
    ["Composite function", "gf(x) = g(f(x)): apply f, then g"]])

prac = practice([
    (p("f(x) = 4x − 7") +
     p("(a) Work out f(3). &nbsp;(b) Work out f(−0.5). &nbsp;(c) Solve f(x) = 21."),
     "(a) <strong>5</strong> &nbsp;(b) −2 − 7 = <strong>−9</strong> &nbsp;(c) 4x = 28, <strong>x = 7</strong>"),
    (p("g(x) = x² − 4 for all real values of x, and h(x) = 1/(x + 5).") +
     p("(a) Work out g(−3). &nbsp;(b) Write down the range of g. &nbsp;(c) Write down the value of x that cannot be in the domain of h."),
     "(a) 9 − 4 = <strong>5</strong> &nbsp;(b) <strong>g(x) ≥ −4</strong> &nbsp;(c) <strong>x = −5</strong>"),
    (p("f(x) = 7 − 2x and g(x) = (2x + 1)/3") +
     p("(a) Find f⁻¹(x). &nbsp;(b) Find g⁻¹(x). &nbsp;(c) Solve f⁻¹(x) = 4."),
     "(a) x = 7 − 2y, so <strong>f⁻¹(x) = (7 − x)/2</strong> &nbsp;(b) 3x = 2y + 1, so <strong>g⁻¹(x) = (3x − 1)/2</strong> &nbsp;(c) (7 − x)/2 = 4 gives <strong>x = −1</strong> (check: f(4) = −1)"),
    (p("f(x) = 2x − 3 and g(x) = x² + 1") +
     p("(a) Work out fg(2). &nbsp;(b) Find gf(x), giving your answer in its simplest form.") +
     p("(c) Solve fg(x) = gf(x). Give your answers correct to 2 decimal places."),
     "(a) g(2) = 5, f(5) = <strong>7</strong> &nbsp;(b) (2x − 3)² + 1 = <strong>4x² − 12x + 10</strong> &nbsp;(c) fg(x) = 2x² − 1, so 2x² − 1 = 4x² − 12x + 10, 2x² − 12x + 11 = 0, x = (12 ± √56)/4: <strong>x = 4.87 or x = 1.13</strong>"),
    (p("f(x) = 3/(x + 2) and g(x) = (3x + 5)²") +
     p("(a) Find fg(x). Give your answer as a fraction in its simplest form.") +
     p("(b) Find f⁻¹(x).") +
     p("(c) Show that ff(x) = 3(x + 2)/(2x + 7) and hence solve ff(x) = 1."),
     "(a) 3/(9x² + 30x + 27) = <strong>1/(3x² + 10x + 9)</strong> &nbsp;(b) <strong>f⁻¹(x) = (3 − 2x)/x</strong> (or 3/x − 2) &nbsp;(c) ff(x) = 3/(3/(x + 2) + 2) = 3/((3 + 2x + 4)/(x + 2)) = 3(x + 2)/(2x + 7); 3x + 6 = 2x + 7 gives <strong>x = 1</strong> (check: f(1) = 1, so ff(1) = 1)")])

book = bookrefs([{'section': 'Section 8.6 <em>Functions</em>: function notation, inverse functions and composite functions', 'pages': '305&ndash;309', 'examples': 'Examples on pages 305 and 308', 'exercise': 'Chapter 8 Exercise 11 (page 305) and Exercise 12 (page 308)'}])
res = resources(book, "E2.13", "42 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Lesson 31: Coordinates",
                     "This lesson ends Topic 2: Algebra and Graphs, and the Topic 2 quiz comes before Lesson 31. Topic 3 begins with the Cartesian plane: plotting and reading coordinates in all four quadrants and using them to describe shapes.")]
HTML = lesson(N, "Functions", "Topic 2: Algebra and Graphs &middot; Lesson 30", parts)
