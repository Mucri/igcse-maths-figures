import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 8
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 8.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.8", name="Standard form", page="14 (Core) and 33 (Extended)",
    core=[("Use the standard form A × 10<sup>n</sup> where n is a positive or negative integer and 1 ≤ A &lt; 10.", ""),
          ("Convert numbers into and out of standard form.", ""),
          ("Calculate with values in standard form.", "Core candidates are expected to calculate with standard form only on Paper 3.")],
    ext=[],
    extra_note="E1.8 has the same three statements as C1.8, with no restriction on which paper the calculations appear in.")],
    p("You need Lesson 7 (indices, including negative indices and the rules of indices). You should also be able to:") +
    ul(["multiply and divide by 10, 100, 1000, &hellip; by moving digits",
        "write 10<sup>−3</sup> as 0.001 and 10<sup>4</sup> as 10 000"]))

intro = card(h2("Introduction") +
    p("The mass of the Earth is about 5 970 000 000 000 000 000 000 000 kg; the width of a bacterium is about 0.000 002 m. Numbers like these are hard to read, easy to copy wrongly and tedious to calculate with.") +
    p("<strong>Standard form</strong> writes every number as a number between 1 and 10 multiplied by a power of 10. The Earth&rsquo;s mass becomes 5.97 × 10<sup>24</sup> kg and the bacterium 2 × 10<sup>−6</sup> m. The index tells you the size at a glance, which makes comparing numbers easy (Figure 8.2).") +
    p("In this lesson you will write numbers in and out of standard form, calculate with standard form with and without a calculator, and give answers in standard form."))

s1 = card(h2("1. Writing Numbers in Standard Form") +
    formula("A × 10<sup>n</sup>, &nbsp;where 1 ≤ A &lt; 10 and n is an integer", "A has exactly one non-zero digit before the decimal point. Large numbers have a positive n; numbers between 0 and 1 have a negative n.") +
    p("Move the decimal point until exactly one non-zero digit is in front of it. The number of places moved is n: positive if the point moved <strong>left</strong> (a large number), negative if it moved <strong>right</strong> (a small number), as in Figure 8.1.") +
    fig("fig8-1-moving-the-point.png", 1, "345 000 = 3.45 × 10<sup>5</sup> (the point moves 5 places left) and 0.00045 = 4.5 × 10<sup>−4</sup> (the point moves 4 places right).",
        "Two rows of digit boxes. Row one: 3 4 5 0 0 0 with the decimal point moving from after the last 0 five places left to between 3 and 4; 345 000 = 3.45 x 10 to the 5. Row two: 0 0 0 0 4 5 with the point moving four places right to between 4 and 5; 0.00045 = 4.5 x 10 to the -4.", 640) +
    worked(1, p("Write each number in standard form: (a) 345 000, &nbsp;(b) 0.00045, &nbsp;(c) six billion, &nbsp;(d) 0.0702, &nbsp;(e) 52.6 × 10<sup>3</sup>."),
           p("(a) <strong>3.45 × 10<sup>5</sup></strong>. &nbsp;(b) <strong>4.5 × 10<sup>−4</sup></strong>.") +
           p("(c) 6 000 000 000 has 9 zeros after the 6: <strong>6 × 10<sup>9</sup></strong>.") +
           p("(d) Move the point 2 places right: <strong>7.02 × 10<sup>−2</sup></strong>.") +
           p("(e) 52.6 is not between 1 and 10: 52.6 = 5.26 × 10<sup>1</sup>, so 52.6 × 10<sup>3</sup> = <strong>5.26 × 10<sup>4</sup></strong>.") +
           p("Check: a number bigger than 1 gets a positive index; a number less than 1 gets a negative index.", "color:#4A5568;")) +
    worked(2, p("Write each number as an ordinary number: (a) 2.7 × 10<sup>−3</sup>, &nbsp;(b) 8.2 × 10<sup>7</sup>, &nbsp;(c) 1.05 × 10<sup>−6</sup>."),
           p("(a) Move the point 3 places left: <strong>0.0027</strong>.") +
           p("(b) Move the point 7 places right: <strong>82 000 000</strong>.") +
           p("(c) Move the point 6 places left: <strong>0.000 001 05</strong>.") +
           p("Check (a): 2.7 × 10<sup>−3</sup> = 2.7 ÷ 1000 = 0.0027 ✓.", "color:#4A5568;")) +
    fig("fig8-2-powers-of-ten-scale.png", 2, "On a powers-of-ten scale, each step multiplies the size by 100. The index in standard form shows where a quantity sits.",
        "A horizontal scale marked 10 to the -10 up to 10 to the 12 metres. Points: atom 1 x 10 to the -10 m, blood cell 8 x 10 to the -6 m, person 1.7 m, Earth diameter 1.27 x 10 to the 7 m, Earth to Sun 1.5 x 10 to the 11 m.", 720) +
    note("Take care", "In standard form A must satisfy 1 ≤ A &lt; 10: 34.5 × 10<sup>4</sup> and 0.345 × 10<sup>6</sup> are equal to 345 000 but are <strong>not</strong> in standard form. And 5 × 10<sup>8</sup> is 100 times greater than 5 × 10<sup>6</sup>: read the index carefully."))

s2 = card(h2("2. Calculating with Standard Form") +
    p("To <strong>multiply</strong> or <strong>divide</strong>, deal with the numbers and the powers of 10 separately, using the rules of indices (Lesson 7). Then adjust the answer so that A is between 1 and 10.") +
    p("To <strong>add</strong> or <strong>subtract</strong>, the powers of 10 do not combine: write both numbers as ordinary numbers (or with the same power of 10) first.") +
    worked(3, p("Without using a calculator, work out the following, giving each answer in standard form.") +
              p("(a) (2 × 10<sup>4</sup>) × (3 × 10<sup>2</sup>) &nbsp;(b) (5 × 10<sup>3</sup>) ÷ (2.5 × 10<sup>−2</sup>) &nbsp;(c) (4 × 10<sup>5</sup>) × (6 × 10<sup>3</sup>) &nbsp;(d) (3 × 10<sup>4</sup>)<sup>2</sup> &nbsp;(e) 6 × 10<sup>5</sup> + 4 × 10<sup>4</sup>"),
           p("(a) 2 × 3 = 6 and 10<sup>4 + 2</sup> = 10<sup>6</sup>: <strong>6 × 10<sup>6</sup></strong>.") +
           p("(b) 5 ÷ 2.5 = 2 and 10<sup>3 − (−2)</sup> = 10<sup>5</sup>: <strong>2 × 10<sup>5</sup></strong>.") +
           p("(c) 4 × 6 = 24 and 10<sup>8</sup>: 24 × 10<sup>8</sup> = 2.4 × 10<sup>1</sup> × 10<sup>8</sup> = <strong>2.4 × 10<sup>9</sup></strong>.") +
           p("(d) 3<sup>2</sup> = 9 and (10<sup>4</sup>)<sup>2</sup> = 10<sup>8</sup>: <strong>9 × 10<sup>8</sup></strong>.") +
           p("(e) 600 000 + 40 000 = 640 000 = <strong>6.4 × 10<sup>5</sup></strong>.") +
           p("Check (c): 400 000 × 6000 = 2 400 000 000 ✓ (ten digits, so the index is 9).", "color:#4A5568;")) +
    h3("Using a calculator") +
    p("Enter standard form with the <strong>×10<sup>x</sup></strong> key (labelled EXP or EE on some calculators): for 5.97 × 10<sup>24</sup> press 5.97 ×10<sup>x</sup> 24. Do not type &ldquo;× 10&rdquo; as well. If the calculator shows a long decimal, round A sensibly (usually 3 significant figures) and write the answer with &ldquo;× 10<sup>n</sup>&rdquo;, never in calculator notation such as 8.1E4.") +
    worked(4, p("(a) The mass of the Earth is 5.97 × 10<sup>24</sup> kg and the mass of the Moon is 7.35 × 10<sup>22</sup> kg. How many times heavier is the Earth than the Moon? Give your answer correct to 3 significant figures.") +
              p("(b) Light travels at 3 × 10<sup>8</sup> m/s. The Sun is 1.5 × 10<sup>11</sup> m from the Earth. How long does light take to reach the Earth from the Sun?"),
           p("(a) (5.97 × 10<sup>24</sup>) ÷ (7.35 × 10<sup>22</sup>) = 81.22&hellip; = <strong>81.2 times</strong>.") +
           p("(b) time = distance ÷ speed = (1.5 × 10<sup>11</sup>) ÷ (3 × 10<sup>8</sup>) = 0.5 × 10<sup>3</sup> = <strong>500 seconds</strong> (8 minutes 20 seconds).") +
           p("Check (a): 5.97 ÷ 7.35 is about 0.8 and 10<sup>24 − 22</sup> = 100, so about 80 ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;0.0006 = 6 × 10<sup>4</sup>, because the point moves 4 places.&rdquo;",
     "The number is less than 1, so the index is negative: 0.0006 = <strong>6 × 10<sup>−4</sup></strong>. 6 × 10<sup>4</sup> is 60 000."),
    ("&ldquo;(4 × 10<sup>5</sup>) × (6 × 10<sup>3</sup>) = 24 × 10<sup>8</sup>, so that is the answer in standard form.&rdquo;",
     "24 is not between 1 and 10. Write 24 = 2.4 × 10, so the answer is <strong>2.4 × 10<sup>9</sup></strong>.")])

apps = applications([
    ("Astronomy", "Distances between stars are around 10<sup>16</sup> m; standard form lets astronomers compare them and calculate travel times of light."),
    ("Biology and medicine", "A red blood cell is about 8 × 10<sup>−6</sup> m across and a virus about 1 × 10<sup>−7</sup> m, so about 80 viruses would fit across one cell."),
    ("Economics", "National budgets and populations, such as 1.4 × 10<sup>9</sup> people, are written in standard form to make comparisons quick."),
    ("Electronics", "Transistors on a computer chip are a few nanometres wide (10<sup>−9</sup> m); engineers calculate with these sizes in standard form.")])

summ = summary([
    "Standard form is A × 10<sup>n</sup> with 1 ≤ A &lt; 10 and n an integer.",
    "Large numbers have positive n; numbers between 0 and 1 have negative n.",
    "To convert, count how many places the decimal point moves; to convert back, move it n places (right for positive n, left for negative n).",
    "Multiply or divide: work on the A parts and add or subtract the indices; then adjust so that 1 ≤ A &lt; 10.",
    "Add or subtract: change to ordinary numbers (or the same power of 10) first.",
    "On a calculator use the ×10<sup>x</sup> key and write the answer as A × 10<sup>n</sup>."])

prac = practice([
    (p("(a) Write 0.00045 in standard form. &nbsp;(b) Write 8.2 × 10<sup>7</sup> as an ordinary number. &nbsp;(c) Write 7 300 000 in standard form."),
     "(a) 4.5 × 10<sup>−4</sup> &nbsp;(b) 82 000 000 &nbsp;(c) 7.3 × 10<sup>6</sup>"),
    (p("Without using a calculator, work out the following. Give each answer in standard form.") +
     p("(a) (5 × 10<sup>3</sup>) ÷ (2.5 × 10<sup>−2</sup>) &nbsp;&nbsp;(b) (7 × 10<sup>4</sup>) × (3 × 10<sup>−1</sup>) &nbsp;&nbsp;(c) (2 × 10<sup>−3</sup>)<sup>3</sup>"),
     "(a) 2 × 10<sup>5</sup> &nbsp;(b) 21 × 10<sup>3</sup> = 2.1 × 10<sup>4</sup> &nbsp;(c) 8 × 10<sup>−9</sup>"),
    (p("Write these numbers in order of size, starting with the smallest.") +
     p("3.2 × 10<sup>−3</sup> &nbsp;&nbsp; 0.0029 &nbsp;&nbsp; 3.1 × 10<sup>−2</sup> &nbsp;&nbsp; 2.95 × 10<sup>−3</sup>", "text-align:center;font-weight:700;"),
     "0.0029, 2.95 × 10<sup>−3</sup>, 3.2 × 10<sup>−3</sup>, 3.1 × 10<sup>−2</sup> &nbsp;(as ordinary numbers: 0.0029, 0.00295, 0.0032, 0.031)"),
    (p("The population of a country is 6.8 × 10<sup>7</sup>. Its area is 2.4 × 10<sup>5</sup> km<sup>2</sup>.") +
     p("Work out the population density, in people per km<sup>2</sup>. Give your answer in standard form, correct to 3 significant figures."),
     "6.8 × 10<sup>7</sup> ÷ 2.4 × 10<sup>5</sup> = 283.33&hellip; = <strong>2.83 × 10<sup>2</sup></strong> people per km<sup>2</sup>"),
    (p("Light travels at 3.0 × 10<sup>5</sup> km per second. The distance from the Earth to the Sun is 1.496 × 10<sup>8</sup> km.") +
     p("(a) Work out the time, in minutes and seconds, that light takes to travel from the Sun to the Earth. Give your answer to the nearest second.") +
     p("(b) A light-year is the distance light travels in 365.25 days. Work out one light-year in kilometres. Give your answer in standard form, correct to 3 significant figures."),
     "(a) 1.496 × 10<sup>8</sup> ÷ 3.0 × 10<sup>5</sup> = 498.67 s = <strong>8 minutes 19 seconds</strong> &nbsp;(b) 3.0 × 10<sup>5</sup> × 365.25 × 24 × 60 × 60 = 9.467&hellip; × 10<sup>12</sup> = <strong>9.47 × 10<sup>12</sup> km</strong>")])

book = bookrefs([{'section': 'Section 1.4 <em>Standard form</em>', 'pages': '19&ndash;20', 'examples': 'Examples on pages 19 and 20', 'exercise': 'Exercise 15 and Exercise 16 (page 20)'}])
res = resources(book, "C1.8 / E1.8", "14 (Core) and 33 (Extended)")

parts = [obj, intro, s1, s2, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 9: Estimation",
                     "You will round to decimal places, significant figures and the nearest 10, 100 or 1000, and estimate answers by rounding each number to 1 significant figure.")]
HTML = lesson(N, "Standard Form", "Topic 1: Number &middot; Lesson 8", parts)
