import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 21
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 21.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.4", name="Indices II", page="17 (Core) and 38 (Extended)",
    core=[("Understand and use indices (positive, zero and negative).",
           "e.g. 2<sup>x</sup> = 32. Find the value of x."),
          ("Understand and use the rules of indices.",
           "e.g. simplify: (5x<sup>3</sup>)<sup>2</sup>; &nbsp;12a<sup>5</sup> ÷ 3a<sup>−2</sup>; &nbsp;6x<sup>7</sup>y<sup>4</sup> × 5x<sup>−5</sup>y. Knowledge of logarithms is not required.")],
    ext=[("Understand and use indices (positive, zero, negative <strong>and fractional</strong>).",
          "e.g. solve: 32<sup>x</sup> = 2; &nbsp;5<sup>x + 1</sup> = 25<sup>x</sup>. e.g. simplify: 3x<sup>−4</sup> × (2/3)x<sup>1/2</sup>; &nbsp;(2/5)x<sup>1/2</sup> ÷ 2x<sup>−2</sup>; &nbsp;(2x<sup>5</sup>/3)<sup>3</sup>. Knowledge of logarithms is not required.")],
    extra_note="Statement 2 (rules of indices) has the same wording for Core and Extended; the Extended examples are harder. Indices with numbers only were covered in Lesson 7.")],
    p("You need Lesson 7 (Indices I) and Lesson 19 (simplifying algebraic expressions). You should be able to:") +
    ul(["find values such as 2<sup>5</sup>, 3<sup>−2</sup>, 7<sup>0</sup> and (Extended) 8<sup>2/3</sup>",
        "use a<sup>m</sup> × a<sup>n</sup> = a<sup>m+n</sup>, a<sup>m</sup> ÷ a<sup>n</sup> = a<sup>m−n</sup> and (a<sup>m</sup>)<sup>n</sup> = a<sup>mn</sup> with numbers",
        "multiply and divide fractions"]))

intro = card(h2("Introduction") +
    p("<strong>Indices</strong> (also called powers or exponents) are a short way to write repeated multiplication. In 2<sup>3</sup> = 2 × 2 × 2 = 8 the number 2 is the <strong>base</strong> and 3 is the <strong>index</strong>: it tells you how many times the base is used as a factor.") +
    p("In Lesson 7 you used indices with numbers. The same rules work when the base is a letter: x<sup>3</sup> means x × x × x, whatever number x stands for. This lets you simplify expressions such as 6x<sup>7</sup>y<sup>4</sup> × 5x<sup>−5</sup>y in one or two lines.") +
    p("In this lesson you will simplify algebraic expressions using positive, zero and negative indices, use fractional indices (Extended), and solve equations where the unknown is in the index, such as 2<sup>x</sup> = 32."))

s1 = card(h2("1. The Rules of Indices with Letters") +
    p("The rules come from counting factors (Figure 21.1). They work only when the <strong>base is the same</strong>.") +
    fig("fig21-1-why-rules-work.png", 1, "Counting the factors of x shows why indices are added, subtracted or multiplied.",
        "Three rows. Multiply, add the indices: x cubed times x squared is three boxes of x times two boxes of x, which is x to the 3 plus 2, x to the 5. Divide, subtract the indices: x to the 5 divided by x squared, two x boxes cancel from top and bottom, leaving x to the 5 minus 2, x cubed. Power of a power, multiply the indices: x squared all cubed is three brackets of two x boxes, x to the 2 times 3, x to the 6.", 660) +
    table(["Rule", "Number example", "Algebra example"], [
        ["a<sup>m</sup> × a<sup>n</sup> = a<sup>m+n</sup><br>multiply: add the indices", "2<sup>3</sup> × 2<sup>5</sup> = 2<sup>8</sup>", "x<sup>4</sup> × x<sup>3</sup> = x<sup>7</sup>"],
        ["a<sup>m</sup> ÷ a<sup>n</sup> = a<sup>m−n</sup><br>divide: subtract the indices", "3<sup>7</sup> ÷ 3<sup>4</sup> = 3<sup>3</sup>", "y<sup>9</sup> ÷ y<sup>3</sup> = y<sup>6</sup>"],
        ["(a<sup>m</sup>)<sup>n</sup> = a<sup>mn</sup><br>power of a power: multiply", "(5<sup>2</sup>)<sup>3</sup> = 5<sup>6</sup>", "(p<sup>2</sup>)<sup>5</sup> = p<sup>10</sup>"],
        ["a<sup>0</sup> = 1<br>zero index (a ≠ 0)", "7<sup>0</sup> = 1", "(3ab)<sup>0</sup> = 1"],
        ["a<sup>−n</sup> = 1/a<sup>n</sup><br>negative index: reciprocal", "2<sup>−3</sup> = 1/8", "x<sup>−2</sup> = 1/x<sup>2</sup>"],
        ["(ab)<sup>n</sup> = a<sup>n</sup>b<sup>n</sup><br>power of a product", "(2 × 5)<sup>2</sup> = 4 × 25", "(5x<sup>3</sup>)<sup>2</sup> = 25x<sup>6</sup>"]]) +
    p("With numbers and letters together, deal with the <strong>numbers</strong> (multiply or divide them as usual) and then each <strong>letter</strong> separately (add or subtract its indices). A letter with no index written has index 1: y = y<sup>1</sup>.") +
    worked(1, p("Simplify (a) (5x<sup>3</sup>)<sup>2</sup> &nbsp;&nbsp; (b) 12a<sup>5</sup> ÷ 3a<sup>−2</sup> &nbsp;&nbsp; (c) 6x<sup>7</sup>y<sup>4</sup> × 5x<sup>−5</sup>y"),
           p("(a) Square the 5 and the x<sup>3</sup>: 5<sup>2</sup> × x<sup>3 × 2</sup> = <strong>25x<sup>6</sup></strong>.") +
           p("(b) Numbers: 12 ÷ 3 = 4. Letters: a<sup>5 − (−2)</sup> = a<sup>7</sup>. Answer <strong>4a<sup>7</sup></strong>.") +
           p("(c) Numbers: 6 × 5 = 30. x: x<sup>7 + (−5)</sup> = x<sup>2</sup>. y: y<sup>4 + 1</sup> = y<sup>5</sup>. Answer <strong>30x<sup>2</sup>y<sup>5</sup></strong>.") +
           p("Check (a) with x = 2: (5 × 8)<sup>2</sup> = 1600 and 25 × 2<sup>6</sup> = 25 × 64 = 1600 ✓.", "color:#4A5568;")) +
    worked(2, p("(a) Write 2x<sup>−2</sup> and (2x)<sup>−2</sup> without negative indices. &nbsp;(b) Simplify (3a<sup>2</sup>b)<sup>0</sup>. &nbsp;(c) Simplify (4p<sup>3</sup>q)<sup>2</sup> ÷ 8pq<sup>−3</sup>."),
           p("(a) In 2x<sup>−2</sup> the index belongs to x only: <strong>2/x<sup>2</sup></strong>. In (2x)<sup>−2</sup> it belongs to the whole bracket: 1/(2x)<sup>2</sup> = <strong>1/(4x<sup>2</sup>)</strong>.") +
           p("(b) Anything (except 0) to the power 0 is 1: <strong>1</strong>.") +
           p("(c) (4p<sup>3</sup>q)<sup>2</sup> = 16p<sup>6</sup>q<sup>2</sup>. Then 16 ÷ 8 = 2, p<sup>6 − 1</sup> = p<sup>5</sup>, q<sup>2 − (−3)</sup> = q<sup>5</sup>. Answer <strong>2p<sup>5</sup>q<sup>5</sup></strong>.") +
           p("Check (a) with x = 3: 2 × 3<sup>−2</sup> = 2/9 and 6<sup>−2</sup> = 1/36 = 1/(4 × 9) ✓.", "color:#4A5568;")) +
    note("Take care", "Do not multiply the indices when you multiply: x<sup>4</sup> × x<sup>3</sup> = x<sup>7</sup>, not x<sup>12</sup>. Do not apply indices to the numbers: 3a<sup>2</sup> × 4a<sup>5</sup> = 12a<sup>7</sup> (multiply 3 × 4), and in (5x<sup>3</sup>)<sup>2</sup> the 5 must be squared too."))

s2 = card(h2("2. Fractional Indices with Letters (Extended)") +
    p("From Lesson 7, a fractional index means a root: the <strong>denominator</strong> gives the root and the <strong>numerator</strong> gives the power. The same rules of indices apply to fractional indices, so you add and subtract fractions in the index.") +
    formula("x<sup>1/2</sup> = √x &nbsp;&nbsp;&nbsp; x<sup>1/3</sup> = ∛x &nbsp;&nbsp;&nbsp; x<sup>m/n</sup> = (<sup>n</sup>√x)<sup>m</sup> &nbsp;&nbsp;&nbsp; x<sup>−1/2</sup> = 1/√x",
            "Roots can be written as indices: 5/√x = 5x<sup>−1/2</sup> and 1/∛x = x<sup>−1/3</sup>.") +
    worked(3, p("Simplify (a) 3x<sup>−4</sup> × (2/3)x<sup>1/2</sup> &nbsp;&nbsp; (b) (2/5)x<sup>1/2</sup> ÷ 2x<sup>−2</sup> &nbsp;&nbsp; (c) (2x<sup>5</sup>/3)<sup>3</sup>"),
           p("(a) Numbers: 3 × 2/3 = 2. x: −4 + 1/2 = −7/2. Answer <strong>2x<sup>−7/2</sup></strong> (or 2/x<sup>7/2</sup>).") +
           p("(b) Numbers: 2/5 ÷ 2 = 1/5. x: 1/2 − (−2) = 5/2. Answer <strong>(1/5)x<sup>5/2</sup></strong>, which can be written x<sup>5/2</sup>/5.") +
           p("(c) Cube every part: 2<sup>3</sup> = 8, (x<sup>5</sup>)<sup>3</sup> = x<sup>15</sup>, 3<sup>3</sup> = 27. Answer <strong>8x<sup>15</sup>/27</strong>.") +
           p("Check (b) with x = 4: (2/5) × 2 ÷ (2 × 1/16) = 0.8 ÷ 0.125 = 6.4, and 4<sup>5/2</sup>/5 = 32/5 = 6.4 ✓.", "color:#4A5568;")) +
    worked(4, p("Simplify (a) (16x<sup>8</sup>)<sup>1/2</sup> &nbsp;&nbsp; (b) (27x<sup>6</sup>)<sup>−1/3</sup>"),
           p("(a) Square root of each part: √16 = 4 and (x<sup>8</sup>)<sup>1/2</sup> = x<sup>4</sup>. Answer <strong>4x<sup>4</sup></strong>.") +
           p("(b) Negative: reciprocal. Index 1/3: cube root. ∛27 = 3 and (x<sup>6</sup>)<sup>1/3</sup> = x<sup>2</sup>, so (27x<sup>6</sup>)<sup>1/3</sup> = 3x<sup>2</sup>. Answer <strong>1/(3x<sup>2</sup>)</strong>, or (1/3)x<sup>−2</sup>.") +
           p("Check (a): (4x<sup>4</sup>)<sup>2</sup> = 16x<sup>8</sup> ✓.", "color:#4A5568;")) +
    note("Take care", "The index applies to the number in the bracket as well: (16x<sup>8</sup>)<sup>1/2</sup> = 4x<sup>4</sup>, not 16x<sup>4</sup> or 8x<sup>4</sup>. Halving the index is right for x<sup>8</sup>, but 16 needs a square root, not halving."))

s3 = card(h2("3. Solving Equations with the Unknown in the Index") +
    p("To solve an equation such as 2<sup>x</sup> = 32, write <strong>both sides as powers of the same base</strong>. 32 = 2<sup>5</sup>, so 2<sup>x</sup> = 2<sup>5</sup>, and the indices must be equal: x = 5. Each value of 2<sup>x</sup> comes from exactly one value of x (Figure 21.2).") +
    fig("fig21-2-graph-2-to-x.png", 2, "The graph of y = 2<sup>x</sup>. Reading across from 32 gives x = 5; reading across from 8 gives x = 3.",
        "Graph of y = 2 to the power x for x from -3 to 5, an increasing curve passing through (0, 1), (1, 2), (2, 4), (3, 8), (4, 16) and (5, 32). Dashed lines go across from y = 32 to the point (5, 32) and down to x = 5, and across from y = 8 to (3, 8) and down to x = 3.", 720) +
    p("It helps to know the first few powers of small numbers:") +
    table(["Base", "Powers"], [
        ["2", "2, 4, 8, 16, 32, 64, 128, 256, 512, 1024"],
        ["3", "3, 9, 27, 81, 243, 729"],
        ["4", "4, 16, 64, 256"],
        ["5", "5, 25, 125, 625"],
        ["10", "10, 100, 1000, 10\u00a0000"]]) +
    worked(5, p("Find the value of x. (a) 2<sup>x</sup> = 32 &nbsp;&nbsp; (b) 3<sup>2x</sup> = 81 &nbsp;&nbsp; (c) 5<sup>x</sup> = 1/25 &nbsp;&nbsp; (d) 2<sup>3x</sup> = 32"),
           p("(a) 32 = 2<sup>5</sup>, so <strong>x = 5</strong>.") +
           p("(b) 81 = 3<sup>4</sup>, so 2x = 4 and <strong>x = 2</strong>.") +
           p("(c) 1/25 = 1/5<sup>2</sup> = 5<sup>−2</sup>, so <strong>x = −2</strong>.") +
           p("(d) 2<sup>3x</sup> = 2<sup>5</sup>, so 3x = 5 and <strong>x = 5/3</strong>. The answer does not have to be a whole number.") +
           p("Check (b): 3<sup>2 × 2</sup> = 3<sup>4</sup> = 81 ✓.", "color:#4A5568;")) +
    worked(6, p("(Extended) Solve (a) 32<sup>x</sup> = 2 &nbsp;&nbsp; (b) 5<sup>x + 1</sup> = 25<sup>x</sup> &nbsp;&nbsp; (c) 9<sup>x</sup> = 27 &nbsp;&nbsp; (d) 4<sup>x</sup> = 1/8"),
           p("(a) 32 = 2<sup>5</sup>, so (2<sup>5</sup>)<sup>x</sup> = 2<sup>1</sup>, 5x = 1 and <strong>x = 1/5</strong>. (32<sup>1/5</sup> is the fifth root of 32, which is 2.)") +
           p("(b) 25 = 5<sup>2</sup>, so 25<sup>x</sup> = 5<sup>2x</sup>. Then x + 1 = 2x and <strong>x = 1</strong>.") +
           p("(c) Neither side is a power of the other, but both are powers of 3: 3<sup>2x</sup> = 3<sup>3</sup>, so 2x = 3 and <strong>x = 3/2</strong>.") +
           p("(d) Use base 2: 2<sup>2x</sup> = 2<sup>−3</sup>, so 2x = −3 and <strong>x = −3/2</strong>.") +
           p("Check (b): 5<sup>2</sup> = 25 and 25<sup>1</sup> = 25 ✓.", "color:#4A5568;")) +
    note("Take care", "Write a power of a power with brackets before multiplying the indices: 25<sup>x</sup> = (5<sup>2</sup>)<sup>x</sup> = 5<sup>2x</sup>, not 5<sup>x + 2</sup>. Equations such as 2<sup>x</sup> = 5, where the numbers are not powers of the same base, need logarithms, which are not in this syllabus; at most you may be asked to estimate x from a graph or by trial."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;3a<sup>2</sup> × 4a<sup>5</sup> = 12a<sup>10</sup>, because you multiply everything.&rdquo;",
     "Multiply the numbers but <strong>add</strong> the indices of the same letter: 3a<sup>2</sup> × 4a<sup>5</sup> = <strong>12a<sup>7</sup></strong>."),
    ("&ldquo;x<sup>−3</sup> is a negative number, so x<sup>−3</sup> = −x<sup>3</sup>.&rdquo;",
     "A negative index means a <strong>reciprocal</strong>: x<sup>−3</sup> = 1/x<sup>3</sup>. With x = 2 this is 1/8, a positive number.")])

apps = applications([
    ("Science formulas", "Physics formulas use indices with letters, such as the area of a sphere 4πr<sup>2</sup> and gravity that varies as 1/d<sup>2</sup> = d<sup>−2</sup>; the rules of indices simplify them."),
    ("Computing", "Memory sizes are powers of 2: 2<sup>10</sup> bytes is a kilobyte and 2<sup>20</sup> a megabyte. Questions such as &ldquo;how many bits give 1024 codes?&rdquo; mean solving 2<sup>x</sup> = 1024."),
    ("Growth problems", "A colony that doubles each hour has 2<sup>t</sup> times its starting size after t hours. Finding when it is 32 times larger means solving 2<sup>t</sup> = 32."),
    ("Scaling", "If every length of a model is multiplied by k, its area is multiplied by k<sup>2</sup> and its volume by k<sup>3</sup>; to go back from volume to length you use the index 1/3.")])

summ = summary([
    "a<sup>m</sup> × a<sup>n</sup> = a<sup>m+n</sup>, a<sup>m</sup> ÷ a<sup>n</sup> = a<sup>m−n</sup>, (a<sup>m</sup>)<sup>n</sup> = a<sup>mn</sup>, for the same base only.",
    "a<sup>0</sup> = 1 and a<sup>−n</sup> = 1/a<sup>n</sup>; (ab)<sup>n</sup> = a<sup>n</sup>b<sup>n</sup>, so a power of a bracket applies to every factor inside.",
    "Simplify numbers and each letter separately: multiply or divide the numbers, add or subtract the indices.",
    "(Extended) x<sup>1/n</sup> = <sup>n</sup>√x and x<sup>m/n</sup> = (<sup>n</sup>√x)<sup>m</sup>; the same rules work with fractional indices.",
    "To solve an equation with the unknown in the index, write both sides as powers of the same base and make the indices equal."])

prac = practice([
    (p("Simplify (a) x<sup>4</sup> × x<sup>3</sup> &nbsp;&nbsp; (b) y<sup>9</sup> ÷ y<sup>3</sup> &nbsp;&nbsp; (c) (p<sup>2</sup>)<sup>5</sup> &nbsp;&nbsp; (d) 4a<sup>3</sup>b × 3ab<sup>4</sup>"),
     "(a) <strong>x<sup>7</sup></strong> &nbsp;(b) <strong>y<sup>6</sup></strong> &nbsp;(c) <strong>p<sup>10</sup></strong> &nbsp;(d) <strong>12a<sup>4</sup>b<sup>5</sup></strong>"),
    (p("Simplify (a) (3x<sup>4</sup>)<sup>3</sup> &nbsp;&nbsp; (b) 20a<sup>3</sup> ÷ 4a<sup>−2</sup>") +
     p("(c) Work out the value of (2x)<sup>0</sup> + 2x<sup>0</sup>."),
     "(a) <strong>27x<sup>12</sup></strong> &nbsp;(b) <strong>5a<sup>5</sup></strong> &nbsp;(c) 1 + 2 × 1 = <strong>3</strong>"),
    (p("Find the value of x. (a) 2<sup>x</sup> = 64 &nbsp;&nbsp; (b) 3<sup>x</sup> = 1/9 &nbsp;&nbsp; (c) 5<sup>x</sup> = 1"),
     "(a) 64 = 2<sup>6</sup>, <strong>x = 6</strong> &nbsp;(b) 1/9 = 3<sup>−2</sup>, <strong>x = −2</strong> &nbsp;(c) 1 = 5<sup>0</sup>, <strong>x = 0</strong>"),
    (p("(Extended) Simplify (a) (16x<sup>8</sup>)<sup>3/4</sup> &nbsp;&nbsp; (b) 6x<sup>1/2</sup> × 2x<sup>−3/2</sup> &nbsp;&nbsp; (c) (9x<sup>4</sup>/y<sup>2</sup>)<sup>−1/2</sup>"),
     "(a) (⁴√16)<sup>3</sup> = 8 and x<sup>8 × 3/4</sup> = x<sup>6</sup>: <strong>8x<sup>6</sup></strong> &nbsp;(b) 12x<sup>1/2 − 3/2</sup> = 12x<sup>−1</sup> = <strong>12/x</strong> &nbsp;(c) (9x<sup>4</sup>/y<sup>2</sup>)<sup>1/2</sup> = 3x<sup>2</sup>/y, so the answer is <strong>y/(3x<sup>2</sup>)</strong>"),
    (p("(Extended) Solve (a) 8<sup>x</sup> = 4 &nbsp;&nbsp; (b) 3<sup>x + 2</sup> = 9<sup>x − 1</sup> &nbsp;&nbsp; (c) 4<sup>2x − 1</sup> = 8<sup>x</sup>"),
     "(a) 2<sup>3x</sup> = 2<sup>2</sup>, <strong>x = 2/3</strong> &nbsp;(b) 3<sup>x + 2</sup> = 3<sup>2x − 2</sup>, so x + 2 = 2x − 2, <strong>x = 4</strong> &nbsp;(c) 2<sup>4x − 2</sup> = 2<sup>3x</sup>, so 4x − 2 = 3x, <strong>x = 2</strong>")])

book = bookrefs([dict(section="Section 5.4 <em>Indices</em>: rules of indices, zero, negative and fractional indices, and equations with indices", pages="189&ndash;192",
                      examples="Examples on pages 190, 191 and 192", exercise="Chapter 5 Exercise 12 (page 190), Exercise 13 (page 191) and Exercise 14 (page 192)")])
res = resources(book, "C2.4 / E2.4", "17 (Core) and 38 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 22: Equations",
                     "You will construct and solve linear, fractional, simultaneous and quadratic equations, and change the subject of a formula.")]

def keep_brackets(h):
    """Non-breaking spaces inside short bracketed algebra such as (x &minus; 2), so it never wraps at 375 px."""
    def fix(m):
        g = m.group(0)
        short = len(re.sub(r"<[^>]+>|&[a-z]+;", "x", g)) <= 18
        return g.replace(" ", "&nbsp;") if short and re.search(r"&minus;|\+|&times;", g) else g
    return re.sub(r"\((?:[A-Za-z0-9 +]|&minus;|&times;|<sup>[^<]{1,6}</sup>)+\)", fix, h)

HTML = keep_brackets(lesson(N, "Indices II", "Topic 2: Algebra and Graphs &middot; Lesson 21", parts))
