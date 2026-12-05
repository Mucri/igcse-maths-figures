import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 5
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 5.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.5", name="Ordering", page="13 (Core) and 33 (Extended)",
    core=[("Order quantities by magnitude and demonstrate familiarity with the symbols =, ≠, &gt;, &lt;, ≥ and ≤.",
           "No further notes in the syllabus. Quantities may be integers (including negative numbers), decimals, fractions, percentages, powers and roots, or measurements in different units.")],
    ext=[],
    extra_note="E1.5 has exactly the same wording as C1.5. Solving inequalities is in Lesson 23.")],
    p("You need Lesson 3 (powers and roots) and Lesson 4 (converting between fractions, decimals and percentages). You should also be able to:") +
    ul(["read and mark negative numbers on a number line",
        "find a common denominator for two or more fractions"]))

intro = card(h2("Introduction") +
    p("To <strong>order</strong> numbers is to arrange them by size: <strong>ascending</strong> order goes from smallest to largest, <strong>descending</strong> order from largest to smallest.") +
    p("It sounds simple, but ordering is where small misunderstandings show: Is −8 bigger than −3? Is 0.35 bigger than 0.7? Is 5/8 bigger than 0.62? The safe method is always the same: write every quantity in the <strong>same form</strong> (and the same units), then compare.") +
    p("In this lesson you will order integers, decimals, fractions and mixed quantities, and use the six symbols =, ≠, &gt;, &lt;, ≥ and ≤ correctly, including on a number line."))

s1 = card(h2("1. Ordering Integers and Decimals") +
    p("On a number line, numbers increase from left to right (Figure 5.1). A negative number is smaller the further it is from zero: −5 &lt; −2, because −5 is further left. Every negative number is smaller than 0 and every positive number.") +
    fig("fig5-1-integers.png", 1, "−5, −2, 0, 3 and 7 on a number line: further right means larger.",
        "A number line from -8 to 8 with dots at -5, -2, 0, 3 and 7. An arrow labelled smaller points left and an arrow labelled larger points right.", 700) +
    worked(1, p("(a) Write these integers in ascending order: −5, 3, 0, −2, 7.") +
              p("(b) The temperatures in five cities one night were −3 °C, −8 °C, 2 °C, −1 °C and 0 °C. Write them in order, coldest first."),
           p("(a) Read the dots in Figure 5.1 from left to right: <strong>−5, −2, 0, 3, 7</strong>.") +
           p("(b) The coldest temperature is the most negative: <strong>−8 °C, −3 °C, −1 °C, 0 °C, 2 °C</strong>.") +
           p("Check: −5 &lt; −2 because a debt of 5 is worse than a debt of 2.", "color:#4A5568;")) +
    p("To compare decimals, line up the decimal points and compare digit by digit from the left. Fill empty places with zeros so every number has the same number of decimal places.") +
    worked(2, p("Write these decimals in descending order: 0.35, 0.7, 0.09, 0.52."),
           p("With two decimal places: 0.35, 0.70, 0.09, 0.52. Compare the tenths digits first: 7 &gt; 5 &gt; 3 &gt; 0.") +
           p("Descending order: <strong>0.7, 0.52, 0.35, 0.09</strong>.") +
           p("Check: 0.7 = 70 hundredths is the largest, even though it has fewest digits.", "color:#4A5568;")) +
    note("Take care", "A decimal with more digits is not necessarily larger: 0.7 &gt; 0.52 &gt; 0.091. Compare place value, not length."))

s2 = card(h2("2. Ordering Fractions and Mixed Quantities") +
    p("To order fractions, either write them all with a <strong>common denominator</strong> (use the LCM of the denominators) or change them all to <strong>decimals</strong>. When a list mixes fractions, decimals, percentages, powers and roots, change everything to decimals.") +
    worked(3, p("Write these fractions in order of size, starting with the smallest: 3/4, 5/8, 2/3, 7/12."),
           p("LCM(4, 8, 3, 12) = 24. 3/4 = 18/24, 5/8 = 15/24, 2/3 = 16/24, 7/12 = 14/24.") +
           p("Order the numerators 14, 15, 16, 18: <strong>7/12, 5/8, 2/3, 3/4</strong>.") +
           p("Check with decimals: 0.583&hellip;, 0.625, 0.666&hellip;, 0.75 ✓.", "color:#4A5568;")) +
    worked(4, p("Write these numbers in order of size, starting with the smallest.") +
              p("0.62 &nbsp;&nbsp; 5/8 &nbsp;&nbsp; 61% &nbsp;&nbsp; √0.39 &nbsp;&nbsp; 0.8<sup>2</sup>", "text-align:center;font-weight:700;"),
           p("As decimals: 0.62; 5/8 = 0.625; 61% = 0.61; √0.39 = 0.6244&hellip;; 0.8<sup>2</sup> = 0.64.") +
           p("Smallest first: <strong>61%, 0.62, √0.39, 5/8, 0.8<sup>2</sup></strong>.") +
           p("Check: write enough decimal places to separate close values: √0.39 = 0.6245 (4 d.p.) is just below 5/8 = 0.625.", "color:#4A5568;")) +
    worked(5, p("Write these masses in ascending order: 1.2 kg, 1250 g, 0.9 kg, 1 kg 100 g."),
           p("Change everything to grams (1 kg = 1000 g): 1200 g, 1250 g, 900 g, 1100 g.") +
           p("Ascending order: <strong>0.9 kg, 1 kg 100 g, 1.2 kg, 1250 g</strong>.") +
           p("Check: give the answer in the original forms, as the question asked.", "color:#4A5568;")))

s3 = card(h2("3. Equality and Inequality Symbols") +
    table(["Symbol", "Meaning", "Example"], [
        ["=", "is equal to", "0.25 = 1/4"],
        ["≠", "is not equal to", "0.3 ≠ 1/3"],
        ["&gt;", "is greater than", "−3 &gt; −7"],
        ["&lt;", "is less than", "2<sup>3</sup> &lt; 3<sup>2</sup> (8 &lt; 9)"],
        ["≥", "is greater than or equal to", "age ≥ 18 means 18 or older"],
        ["≤", "is less than or equal to", "x ≤ 5 includes 5"]]) +
    p("The wide, open end of &gt; or &lt; faces the larger number. An inequality can be read in both directions: 3 &lt; 8 says the same as 8 &gt; 3.") +
    p("On a number line, an <strong>open circle</strong> marks an end value that is not included (&lt; or &gt;) and a <strong>filled circle</strong> marks one that is included (≤ or ≥), as in Figure 5.2.") +
    fig("fig5-2-inequalities.png", 2, "x &gt; 2, x ≤ −1 and −2 &lt; x ≤ 3 shown on number lines.",
        "Three number lines from -5 to 5. First: an open circle at 2 with an arrow to the right, labelled x greater than 2. Second: a filled circle at -1 with an arrow to the left, labelled x less than or equal to -1. Third: an open circle at -2 joined to a filled circle at 3, labelled -2 less than x less than or equal to 3.", 700) +
    worked(6, p("(a) Insert one of the symbols =, &gt; or &lt; between each pair: (i) −4 &nbsp;&hellip;&nbsp; −8 &nbsp;(ii) 3/4 &nbsp;&hellip;&nbsp; 5/8 &nbsp;(iii) 0.25 &nbsp;&hellip;&nbsp; 1/4.") +
              p("(b) n is an integer and −3 &lt; n ≤ 2. List the possible values of n."),
           p("(a) (i) <strong>−4 &gt; −8</strong> (−4 is further right) &nbsp;(ii) 6/8 &gt; 5/8, so <strong>3/4 &gt; 5/8</strong> &nbsp;(iii) <strong>0.25 = 1/4</strong>.") +
           p("(b) −3 is not included (&lt;) and 2 is included (≤): <strong>−2, −1, 0, 1, 2</strong>.") +
           p("Check (b): the list has 5 values; mark them on the third number line of Figure 5.2 if unsure.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;−8 is bigger than −3 because 8 is bigger than 3.&rdquo;",
     "−8 is further left on the number line, so <strong>−8 &lt; −3</strong>. For negative numbers, the larger the digits, the smaller the number."),
    ("&ldquo;0.125 is bigger than 0.5 because it has more digits.&rdquo;",
     "Compare tenths first: 0.125 has 1 tenth and 0.5 has 5 tenths, so <strong>0.5 &gt; 0.125</strong>.")])

apps = applications([
    ("Weather", "Forecasters rank overnight temperatures such as −12 °C, −4 °C and 1 °C to decide where frost warnings are needed."),
    ("Sport", "Race times are ordered in ascending order (fastest first), but high-jump heights in descending order (highest first)."),
    ("Shopping", "Comparing 1.5 kg for 4.20, 750 g for 2.25 and 2 kg for 5.40 means putting prices per kilogram into order to find the best buy."),
    ("Rules and limits", "Signs use inequalities: a ride with &ldquo;height ≥ 1.2 m&rdquo; admits a rider of exactly 1.2 m; &ldquo;speed &lt; 50 km/h&rdquo; does not allow 50 km/h.")])

summ = summary([
    "Ascending means smallest first; descending means largest first.",
    "On a number line, numbers increase to the right; every negative number is less than zero.",
    "Compare decimals digit by digit from the left, after lining up the decimal points.",
    "Order fractions with a common denominator, or change everything to decimals.",
    "Put quantities into the same units before comparing them.",
    "=, ≠, &gt;, &lt;, ≥, ≤: the open end of &gt; or &lt; faces the larger number; ≥ and ≤ include the end value (filled circle on a number line)."])

prac = practice([
    (p("(a) Write these numbers in ascending order: 23, −15, 0, 12, −7.") +
     p("(b) Write these decimals in descending order: 0.8, 0.08, 0.88, 0.808."),
     "(a) −15, −7, 0, 12, 23 &nbsp;(b) 0.88, 0.808, 0.8, 0.08"),
    (p("Insert one of the symbols =, &gt; or &lt; in each statement.") +
     p("(a) 15 &hellip; 21 &nbsp;&nbsp;(b) −4 &hellip; −8 &nbsp;&nbsp;(c) 0.75 &hellip; 0.7 &nbsp;&nbsp;(d) 3/4 &hellip; 5/8 &nbsp;&nbsp;(e) 0.2 &hellip; 1/5"),
     "(a) &lt; &nbsp;(b) &gt; &nbsp;(c) &gt; &nbsp;(d) &gt; &nbsp;(e) ="),
    (p("Write these numbers in order of size, starting with the smallest.") +
     p("2/3 &nbsp;&nbsp; 0.67 &nbsp;&nbsp; 65% &nbsp;&nbsp; 0.66", "text-align:center;font-weight:700;"),
     "65% (0.65), 0.66, 2/3 (0.666&hellip;), 0.67"),
    (p("Write these numbers in order of size, starting with the smallest.") +
     p("√50 &nbsp;&nbsp; 7.1 &nbsp;&nbsp; 50/7 &nbsp;&nbsp; 7.07", "text-align:center;font-weight:700;"),
     "√50 = 7.0710&hellip; and 50/7 = 7.1428&hellip;, so: 7.07, √50, 7.1, 50/7"),
    (p("(a) n is an integer and −3 &lt; n ≤ 2. Write down all the possible values of n.") +
     p("(b) Insert &lt; or &gt;: (i) (−2)<sup>3</sup> &hellip; (−3)<sup>2</sup> &nbsp;(ii) −0.5 &hellip; −0.45") +
     p("(c) Write these numbers in descending order: −1/4, −0.3, −2/7, −0.27."),
     "(a) −2, −1, 0, 1, 2 &nbsp;(b) (i) −8 &lt; 9 &nbsp;(ii) −0.5 &lt; −0.45 &nbsp;(c) −1/4 (−0.25), −0.27, −2/7 (−0.2857&hellip;), −0.3")])

book = bookrefs([{'section': 'Section 1.2 <em>Number facts and sequences</em>', 'pages': '7'}, {'section': 'Section 5.5 <em>Inequalities</em>: inequality symbols', 'pages': '193&ndash;194', 'examples': 'Example on page 194'}])
res = resources(book, "C1.5 / E1.5", "13 (Core) and 33 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 6: The Four Operations",
                     "You will add, subtract, multiply and divide integers, fractions, mixed numbers and decimals, using the correct order of operations and brackets.")]
HTML = lesson(N, "Ordering", "Topic 1: Number &middot; Lesson 5", parts)
