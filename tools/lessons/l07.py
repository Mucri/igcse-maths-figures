import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 7
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 7.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.7", name="Indices I", page="14 (Core) and 33 (Extended)",
    core=[("Understand and use indices (positive, zero and negative integers).", "e.g. find the value of 7<sup>−2</sup>."),
          ("Understand and use the rules of indices.", "e.g. find the value of 2<sup>−3</sup> × 2<sup>4</sup>, (2<sup>3</sup>)<sup>2</sup>, 2<sup>3</sup> ÷ 2<sup>4</sup>.")],
    ext=[("Understand and use indices (positive, zero, negative <strong>and fractional</strong>).",
          "Examples include: 6<sup>1/2</sup> = √6, 16<sup>1/4</sup> = ⁴√16; find the value of 7<sup>−2</sup>, 81<sup>1/2</sup>, 8<sup>−2/3</sup>.")],
    extra_note="Statement 2 (rules of indices) is the same for Core and Extended. Indices with letters (algebra) are in Lesson 21.")],
    p("You need Lesson 3 (powers and roots) and Lesson 4 (fractions and reciprocals). You should be able to:") +
    ul(["work out squares, cubes, square roots and cube roots of whole numbers",
        "find the reciprocal of a number or fraction"]))

intro = card(h2("Introduction") +
    p("An <strong>index</strong> (plural indices, also called a power or exponent) is the small raised number in 2<sup>3</sup>. It tells you how many times the <strong>base</strong> (here 2) is used in a multiplication: 2<sup>3</sup> = 2 × 2 × 2 = 8.") +
    p("Indices make very large and very small numbers manageable, and they obey simple <strong>rules</strong> that turn multiplication into addition. Those rules also explain what zero, negative and fractional indices must mean, and they are the basis of standard form (Lesson 8) and exponential growth (Lesson 16).") +
    p("In this lesson you will use positive, zero and negative indices, apply the three rules of indices to numbers, and (Extended) work with fractional indices."))

s1 = card(h2("1. Positive, Zero and Negative Indices") +
    p("Look at the powers of 2 in Figure 7.1. Each step to the right lowers the index by 1 and divides by 2. Continuing the pattern past 2<sup>1</sup> = 2 gives 2<sup>0</sup> = 1, then 2<sup>−1</sup> = 1/2, 2<sup>−2</sup> = 1/4 and so on.") +
    fig("fig7-1-powers-of-two.png", 1, "Powers of 2. Dividing by 2 each time explains why 2<sup>0</sup> = 1 and why a negative index gives a fraction.",
        "Eight boxes in a row: 2 to the 4 = 16, 2 cubed = 8, 2 squared = 4, 2 to the 1 = 2, 2 to the 0 = 1, 2 to the -1 = 1/2, 2 to the -2 = 1/4, 2 to the -3 = 1/8. Arrows labelled divide by 2 join each box to the next. Caption: so 2 to the 0 = 1 and 2 to the -n = 1 over 2 to the n.", 760) +
    formula("a<sup>0</sup> = 1 &nbsp;&nbsp;&nbsp;&nbsp; a<sup>−n</sup> = 1/a<sup>n</sup>", "for any non-zero number a. A negative index means &ldquo;one over&rdquo;, the reciprocal; it does not make the answer negative.") +
    worked(1, p("Find the value of (a) 7<sup>−2</sup>, &nbsp;(b) 4<sup>0</sup>, &nbsp;(c) 10<sup>−3</sup>, &nbsp;(d) 2<sup>−3</sup>, &nbsp;(e) (2/3)<sup>−2</sup>."),
           p("(a) 1/7<sup>2</sup> = <strong>1/49</strong>. &nbsp;(b) <strong>1</strong>. &nbsp;(c) 1/10<sup>3</sup> = 1/1000 = <strong>0.001</strong>. &nbsp;(d) 1/2<sup>3</sup> = <strong>1/8</strong>.") +
           p("(e) Take the reciprocal, then square: (3/2)<sup>2</sup> = <strong>9/4</strong>.") +
           p("Check (a): 7<sup>2</sup> × 7<sup>−2</sup> should be 7<sup>0</sup> = 1, and 49 × 1/49 = 1 ✓.", "color:#4A5568;")) +
    note("Take care", "2<sup>−3</sup> is a small positive number (1/8), not −8 and not −6. And 4<sup>0</sup> = 1, not 0 or 4."))

s2 = card(h2("2. The Rules of Indices") +
    p("When numbers with the <strong>same base</strong> are multiplied, divided or raised to a power, the indices follow three rules.") +
    table(["Rule", "In words", "Example"], [
        ["a<sup>m</sup> × a<sup>n</sup> = a<sup>m+n</sup>", "multiply: add the indices", "2<sup>3</sup> × 2<sup>4</sup> = 2<sup>7</sup> (= 128)"],
        ["a<sup>m</sup> ÷ a<sup>n</sup> = a<sup>m−n</sup>", "divide: subtract the indices", "5<sup>6</sup> ÷ 5<sup>2</sup> = 5<sup>4</sup> (= 625)"],
        ["(a<sup>m</sup>)<sup>n</sup> = a<sup>mn</sup>", "power of a power: multiply the indices", "(3<sup>2</sup>)<sup>3</sup> = 3<sup>6</sup> (= 729)"]]) +
    p("These rules follow from counting factors: 2<sup>3</sup> × 2<sup>4</sup> = (2 × 2 × 2) × (2 × 2 × 2 × 2), which is seven 2s multiplied together. The rules also explain the zero index: a<sup>3</sup> ÷ a<sup>3</sup> = a<sup>0</sup>, and any non-zero number divided by itself is 1.") +
    worked(2, p("Find the value of (a) 2<sup>−3</sup> × 2<sup>4</sup>, &nbsp;(b) (2<sup>3</sup>)<sup>2</sup>, &nbsp;(c) 2<sup>3</sup> ÷ 2<sup>4</sup>, &nbsp;(d) 3<sup>2</sup> × 3<sup>3</sup> ÷ 3<sup>4</sup>.") +
              p("(e) Simplify 7<sup>5</sup> × 7<sup>−2</sup>, leaving your answer in index form."),
           p("(a) 2<sup>−3 + 4</sup> = 2<sup>1</sup> = <strong>2</strong>.") +
           p("(b) 2<sup>3 × 2</sup> = 2<sup>6</sup> = <strong>64</strong>.") +
           p("(c) 2<sup>3 − 4</sup> = 2<sup>−1</sup> = <strong>1/2</strong>.") +
           p("(d) 3<sup>2 + 3 − 4</sup> = 3<sup>1</sup> = <strong>3</strong>.") +
           p("(e) 7<sup>5 + (−2)</sup> = <strong>7<sup>3</sup></strong>.") +
           p("Check (c): 8 ÷ 16 = 1/2 ✓.", "color:#4A5568;")) +
    note("Take care", "The rules work only for the <strong>same base</strong>. 2<sup>3</sup> × 3<sup>2</sup> cannot be combined into one power (it is 8 × 9 = 72). Do not multiply the bases: 2<sup>3</sup> × 2<sup>4</sup> is 2<sup>7</sup>, not 4<sup>7</sup>."))

s3 = card(h2("3. Fractional Indices (Extended)") +
    p("Using the rules, 9<sup>1/2</sup> × 9<sup>1/2</sup> = 9<sup>1</sup> = 9. The number that multiplies by itself to make 9 is √9, so 9<sup>1/2</sup> = √9 = 3. In general a <strong>unit fraction</strong> index is a root.") +
    formula("a<sup>1/n</sup> = <sup>n</sup>√a &nbsp;&nbsp;&nbsp;&nbsp; a<sup>m/n</sup> = (<sup>n</sup>√a)<sup>m</sup>", "The denominator n gives the root; the numerator m gives the power. Taking the root first keeps the numbers small.") +
    fig("fig7-2-fractional-index.png", 2, "8<sup>−2/3</sup> in three steps: the minus sign gives a reciprocal, the 3 a cube root and the 2 a square.",
        "8 to the power -2/3, then 1 divided by 8 to the power 2/3 (negative: reciprocal), then 1 divided by the cube root of 8 squared (denominator 3: cube root), then 1 divided by 2 squared = 1/4 (numerator 2: square).", 720) +
    worked(3, p("Find the value of (a) 81<sup>1/2</sup>, &nbsp;(b) 16<sup>1/4</sup>, &nbsp;(c) 8<sup>2/3</sup>, &nbsp;(d) 8<sup>−2/3</sup>, &nbsp;(e) 32<sup>3/5</sup>, &nbsp;(f) (9/25)<sup>−1/2</sup>."),
           p("(a) √81 = <strong>9</strong>. &nbsp;(b) ⁴√16 = <strong>2</strong> (2<sup>4</sup> = 16).") +
           p("(c) (∛8)<sup>2</sup> = 2<sup>2</sup> = <strong>4</strong>. &nbsp;(d) the reciprocal of (c): <strong>1/4</strong>.") +
           p("(e) <sup>5</sup>√32 = 2, and 2<sup>3</sup> = <strong>8</strong>.") +
           p("(f) Reciprocal: (25/9)<sup>1/2</sup> = √25/√9 = <strong>5/3</strong>.") +
           p("Check (e): 8<sup>5</sup> = 32 768 = 32<sup>3</sup> ✓, so 32<sup>3/5</sup> = 8. Also 6<sup>1/2</sup> = √6, which is left as a surd because 6 is not a square number.", "color:#4A5568;")) +
    h3("Finding an unknown index") +
    p("Write both sides as powers of the same base; then the indices must be equal.") +
    worked(4, p("Find the value of n in each equation: (a) 2<sup>n</sup> = 1/32, &nbsp;(b) 9<sup>n</sup> = 27, &nbsp;(c) 4<sup>n</sup> × 8 = 2<sup>7</sup>."),
           p("(a) 1/32 = 1/2<sup>5</sup> = 2<sup>−5</sup>, so <strong>n = −5</strong>.") +
           p("(b) 9<sup>n</sup> = (3<sup>2</sup>)<sup>n</sup> = 3<sup>2n</sup> and 27 = 3<sup>3</sup>, so 2n = 3 and <strong>n = 3/2</strong>.") +
           p("(c) 4<sup>n</sup> × 8 = 2<sup>2n</sup> × 2<sup>3</sup> = 2<sup>2n + 3</sup>, so 2n + 3 = 7 and <strong>n = 2</strong>.") +
           p("Check (b): 9<sup>3/2</sup> = (√9)<sup>3</sup> = 3<sup>3</sup> = 27 ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;5<sup>−2</sup> = −25, because the index is negative.&rdquo;",
     "A negative index means the reciprocal: 5<sup>−2</sup> = 1/5<sup>2</sup> = <strong>1/25</strong>, a positive number."),
    ("&ldquo;16<sup>1/2</sup> = 8, because half of 16 is 8.&rdquo;",
     "An index of 1/2 means the square root, not halving: 16<sup>1/2</sup> = √16 = <strong>4</strong>.")])

apps = applications([
    ("Computing", "Memory sizes are powers of 2: 2<sup>10</sup> bytes is a kibibyte and 2<sup>30</sup> bytes a gibibyte; 2<sup>30</sup> ÷ 2<sup>10</sup> = 2<sup>20</sup> tells you how many kibibytes are in a gibibyte."),
    ("Science", "Prefixes are powers of 10: a millimetre is 10<sup>−3</sup> m and a micrometre 10<sup>−6</sup> m, so a millimetre is 10<sup>3</sup> micrometres."),
    ("Music", "Each semitone multiplies a note&rsquo;s frequency by 2<sup>1/12</sup>; twelve semitones multiply it by 2<sup>12/12</sup> = 2, one octave."),
    ("Biology", "Bacteria that double every hour multiply by 2<sup>24</sup> (more than 16 million) in a day; 2<sup>−1</sup> describes halving, as in half-life.")])

summ = summary([
    "In a<sup>n</sup>, a is the base and n the index; a<sup>n</sup> means n factors of a.",
    "a<sup>0</sup> = 1 and a<sup>−n</sup> = 1/a<sup>n</sup> (a ≠ 0).",
    "a<sup>m</sup> × a<sup>n</sup> = a<sup>m+n</sup>; a<sup>m</sup> ÷ a<sup>n</sup> = a<sup>m−n</sup>; (a<sup>m</sup>)<sup>n</sup> = a<sup>mn</sup>. Same base only.",
    "Extended: a<sup>1/n</sup> = <sup>n</sup>√a and a<sup>m/n</sup> = (<sup>n</sup>√a)<sup>m</sup>; a negative fractional index is the reciprocal of that.",
    "To find an unknown index, write both sides as powers of the same base and equate the indices."])

prac = practice([
    (p("Find the value of (a) 3<sup>−2</sup>, &nbsp;(b) 10<sup>0</sup>, &nbsp;(c) 2<sup>5</sup> × 2<sup>−2</sup>."),
     "(a) 1/9 &nbsp;(b) 1 &nbsp;(c) 2<sup>3</sup> = 8"),
    (p("Simplify, leaving each answer in index form.") +
     p("(a) 2<sup>3</sup> × 2<sup>4</sup> &nbsp;&nbsp;(b) 5<sup>6</sup> ÷ 5<sup>2</sup> &nbsp;&nbsp;(c) (3<sup>2</sup>)<sup>3</sup> &nbsp;&nbsp;(d) 6<sup>−2</sup> × 6<sup>5</sup> ÷ 6"),
     "(a) 2<sup>7</sup> &nbsp;(b) 5<sup>4</sup> &nbsp;(c) 3<sup>6</sup> &nbsp;(d) 6<sup>2</sup>"),
    (p("Find the value of (a) 64<sup>1/2</sup>, &nbsp;(b) 125<sup>−1/3</sup>, &nbsp;(c) 16<sup>3/4</sup>, &nbsp;(d) (4/9)<sup>3/2</sup>."),
     "(a) 8 &nbsp;(b) 1/5 &nbsp;(c) 2<sup>3</sup> = 8 &nbsp;(d) (2/3)<sup>3</sup> = 8/27"),
    (p("Find the value of n in each equation.") +
     p("(a) 5<sup>n</sup> = 1/125 &nbsp;&nbsp;(b) 2<sup>n</sup> = 0.25 &nbsp;&nbsp;(c) 27<sup>n</sup> = 9 &nbsp;&nbsp;(d) 7<sup>n</sup> = 1"),
     "(a) −3 &nbsp;(b) −2 &nbsp;(c) 3<sup>3n</sup> = 3<sup>2</sup>, so n = 2/3 &nbsp;(d) 0"),
    (p("(a) Find the value of 8<sup>1/3</sup> × 4<sup>−1/2</sup>.") +
     p("(b) Solve 4<sup>x + 1</sup> = 32.") +
     p("(c) Given that 3<sup>−2</sup> × 9<sup>k</sup> = 27, find the value of k."),
     "(a) 2 × 1/2 = 1 &nbsp;(b) 2<sup>2x + 2</sup> = 2<sup>5</sup>, so 2x + 2 = 5 and x = 3/2 &nbsp;(c) 3<sup>−2 + 2k</sup> = 3<sup>3</sup>, so 2k − 2 = 3 and k = 5/2")])

book = bookrefs([{'section': 'Section 5.4 <em>Indices</em>: rules of indices, zero, negative and fractional indices', 'pages': '189&ndash;192', 'examples': 'Examples on pages 190, 191 and 192', 'exercise': 'Chapter 5 Exercise 12 (page 190), Exercise 13 (page 191) and Exercise 14 (page 192)'}])
res = resources(book, "C1.7 / E1.7", "14 (Core) and 33 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 8: Standard Form",
                     "You will write very large and very small numbers in the form A × 10<sup>n</sup>, convert into and out of standard form, and calculate with it.")]
HTML = lesson(N, "Indices I", "Topic 1: Number &middot; Lesson 7", parts)
