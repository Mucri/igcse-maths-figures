import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 18
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 18.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.1", name="Introduction to algebra", page="17 (Core) and 37 (Extended)",
    core=[("Know that letters can be used to represent generalised numbers.",
           "No further notes in the syllabus. Includes writing expressions such as n + 5 or 3n from words."),
          ("Substitute numbers into expressions and formulas.",
           "No further notes in the syllabus. Numbers may be negative, fractions or decimals; formulas may come from any topic.")],
    ext=[],
    extra_note="E2.1 has exactly the same wording as C2.1, so this lesson is the same for Core and Extended candidates. It is the first lesson of Topic 2: Algebra and Graphs.")],
    p("You need Lesson 6 (the four operations with negative numbers, and the order of operations) and Lesson 7 (indices). You should also know:") +
    ul(["that 3<sup>2</sup> = 9 and (−3)<sup>2</sup> = 9, but −3<sup>2</sup> means −(3<sup>2</sup>) = −9",
        "the rules for signs: (−) × (−) = (+) and (−) × (+) = (−)",
        "how to round an answer to 3 significant figures (Lesson 9)"]))

intro = card(h2("Introduction") +
    p("&ldquo;Think of a number, double it, then subtract 3.&rdquo; If you start with 6 you get 9; if you start with 10 you get 17. Instead of listing every case, we can write one rule that works for <strong>every</strong> starting number: if the number is n, the result is <strong>2n − 3</strong>.") +
    p("This is the key idea of algebra: a letter stands for a number. It may be an unknown number we want to find, or a <strong>general number</strong> that can take many values. Letters let us write rules, patterns and formulas short and exactly, from the area of a rectangle, A = lw, to the formulas used in science, finance and computer spreadsheets.") +
    p("In this lesson you will learn the words and conventions of algebra, write expressions from descriptions in words, and <strong>substitute</strong> numbers, including negative numbers and decimals, into expressions and formulas."))

s1 = card(h2("1. Letters as Generalised Numbers") +
    p("Learn these words; exam questions use them without explanation.") +
    table(["Word", "Meaning", "Example"], [
        ["Variable", "A letter that stands for a number that can change", "x, n, t"],
        ["Term", "A number, a letter, or numbers and letters multiplied together", "5, 3x, −4ab, x<sup>2</sup>"],
        ["Coefficient", "The number in front of the letters in a term", "the coefficient of x in 7x − 2 is 7"],
        ["Expression", "One or more terms added or subtracted, with no equals sign", "2n − 3, &nbsp;a + b + c"],
        ["Formula", "A rule that connects two or more variables, with an equals sign", "A = lw, &nbsp;v = u + at"],
        ["Equation", "A statement that two expressions are equal for some value(s) of the letter", "2x + 1 = 9 (true only when x = 4)"]]) +
    p("Algebra has its own shorthand. Leave out the × sign, write the number before the letters, and use index notation for repeated letters:") +
    table(["Write", "Not", "Meaning"], [
        ["3n", "n3 or 3 × n", "3 multiplied by n"],
        ["ab", "a × b", "a multiplied by b (ab = ba)"],
        ["x<sup>2</sup>", "x × x or 2x", "x squared (2x means x + x)"],
        ["n/4", "n ÷ 4", "n divided by 4"],
        ["x", "1x", "one lot of x"],
        ["3(x + 2)", "3 × (x + 2)", "add 2 to x, then multiply by 3"]]) +
    p("Figure 18.1 shows the number machine from the introduction. The letter n goes through the same steps as any number would, so the output 2n − 3 describes every possible result.") +
    fig("fig18-1-number-machine.png", 1, "The same machine applied to n, to 6 and to −1. The expression 2n − 3 gives every output.",
        "Three rows of a number machine with two boxes, times 2 then minus 3. Input n gives 2n then 2n minus 3. Input 6 gives 12 then 9. Input minus 1 gives minus 2 then minus 5.", 680) +
    worked(1, p("Write an algebraic expression for each of these. Use n for the number.") +
              p("(a) A number decreased by 7. &nbsp;(b) The product of 3 and a number. &nbsp;(c) The square of a number. &nbsp;(d) The sum of two consecutive whole numbers, the smaller being n. &nbsp;(e) Describe in words what the expression 2x − 3 represents."),
           p("(a) <strong>n − 7</strong>. &nbsp;(b) <strong>3n</strong>. &nbsp;(c) <strong>n<sup>2</sup></strong>.") +
           p("(d) Consecutive numbers follow each other, so the next one is n + 1. The sum is n + (n + 1) = <strong>2n + 1</strong>.") +
           p("(e) <strong>Double a number x, then subtract 3</strong> (3 less than twice x).") +
           p("Check (d) with numbers: 4 + 5 = 9 and 2 × 4 + 1 = 9 ✓", "color:#4A5568;")) +
    worked(2, p("(a) Pens cost p cents each and rulers cost r cents each. Write an expression for the total cost, in cents, of 4 pens and 3 rulers.") +
              p("(b) Amir is x years old. His sister is 3 years older than Amir, and his father is 4 times as old as Amir. Write an expression for the sum of their three ages."),
           p("(a) 4 pens cost 4 × p = 4p cents and 3 rulers cost 3r cents. Total: <strong>4p + 3r</strong> cents.") +
           p("(b) Sister: x + 3. Father: 4x. Sum: x + (x + 3) + 4x = <strong>6x + 3</strong> years (collect the x terms: 1 + 1 + 4 = 6).") +
           p("Check (b): if Amir is 10, the ages are 10, 13 and 40, total 63; and 6 × 10 + 3 = 63 ✓", "color:#4A5568;")) +
    note("Take care", "Order matters in subtraction and division. &ldquo;7 less than n&rdquo; is <strong>n − 7</strong>, not 7 − n; &ldquo;n divided by 4&rdquo; is n/4, not 4/n. And 2x (x + x) is different from x<sup>2</sup> (x × x): when x = 5, 2x = 10 but x<sup>2</sup> = 25."))

s2 = card(h2("2. Substituting into Expressions") +
    p("To <strong>substitute</strong> means to replace each letter with its given value, then work out the answer. Write the numbers in place of the letters with a × sign where the letters were joined, and follow the order of operations: <strong>B</strong>rackets, <strong>I</strong>ndices, <strong>D</strong>ivision and <strong>M</strong>ultiplication, <strong>A</strong>ddition and <strong>S</strong>ubtraction (BIDMAS).") +
    worked(3, p("Given that x = 3 and y = 4, find the value of (a) x + y, (b) 2x − y, (c) xy, (d) 3x<sup>2</sup>, (e) (3x)<sup>2</sup>, (f) √(x<sup>2</sup> + y<sup>2</sup>)."),
           p("(a) 3 + 4 = <strong>7</strong>. &nbsp;(b) 2 × 3 − 4 = 6 − 4 = <strong>2</strong>. &nbsp;(c) 3 × 4 = <strong>12</strong>.") +
           p("(d) Indices first: 3 × 3<sup>2</sup> = 3 × 9 = <strong>27</strong>.") +
           p("(e) Brackets first: (3 × 3)<sup>2</sup> = 9<sup>2</sup> = <strong>81</strong>.") +
           p("(f) √(9 + 16) = √25 = <strong>5</strong>.") +
           p("Compare (d) and (e): in 3x<sup>2</sup> only the x is squared.", "color:#4A5568;")) +
    p("With negative numbers, put each value in <strong>brackets</strong> when you substitute. This keeps the signs right, especially when squaring.") +
    worked(4, p("Given that a = −2, b = 5 and c = −3, find the value of (a) ab, (b) a<sup>2</sup>, (c) 3a − c, (d) b<sup>2</sup> − 4ac, (e) a<sup>3</sup>, (f) (a + b)/c."),
           p("(a) (−2) × 5 = <strong>−10</strong>. &nbsp;(b) (−2)<sup>2</sup> = (−2) × (−2) = <strong>4</strong>.") +
           p("(c) 3 × (−2) − (−3) = −6 + 3 = <strong>−3</strong>.") +
           p("(d) 5<sup>2</sup> − 4 × (−2) × (−3) = 25 − 24 = <strong>1</strong>.") +
           p("(e) (−2)<sup>3</sup> = (−2) × (−2) × (−2) = <strong>−8</strong>.") +
           p("(f) (−2 + 5) ÷ (−3) = 3 ÷ (−3) = <strong>−1</strong>.") +
           p("Check: a square of a negative number is positive; a cube of a negative number is negative.", "color:#4A5568;")) +
    note("Take care", "On a calculator, −2<sup>2</sup> gives −4 because the calculator squares 2 first. Type <strong>(−2)<sup>2</sup></strong> with brackets to get 4. Subtracting a negative is adding: 3a − c with c = −3 is 3a + 3."))

s3 = card(h2("3. Substituting into Formulas") +
    p("A <strong>formula</strong> gives one quantity (the <strong>subject</strong>, written on its own on the left) in terms of others. Substitute the values you know into the right-hand side and work out the subject. Write the units in your answer, and round only at the end.") +
    fig("fig18-2-rectangle-formula.png", 2, "A rectangle 7 cm by 4 cm on a 1 cm grid. Substituting into A = lw and P = 2l + 2w gives the area and the perimeter.",
        "A rectangle of length l = 7 cm and width w = 4 cm drawn on a centimetre grid with 28 squares. Below: A = lw = 7 x 4 = 28 square centimetres, and P = 2l + 2w = 2 x 7 + 2 x 4 = 22 cm.", 560) +
    worked(5, p("The area of a rectangle is given by the formula A = lw, where l is the length and w is the width. The perimeter is P = 2l + 2w.") +
              p("Find the area and the perimeter of a rectangle with length 7 cm and width 4 cm."),
           p("A = 7 × 4 = <strong>28 cm<sup>2</sup></strong>.") +
           p("P = 2 × 7 + 2 × 4 = 14 + 8 = <strong>22 cm</strong>.") +
           p("Check: counting the squares in Figure 18.2 gives 28 ✓", "color:#4A5568;")) +
    worked(6, p("(a) v = u + at. Find v when u = 12, a = −3 and t = 2.5.") +
              p("(b) The formula F = 9C/5 + 32 changes a temperature of C degrees Celsius to F degrees Fahrenheit. Find F when C = −10.") +
              p("(c) The time T seconds for one swing of a pendulum of length l metres is T = 2π√(l/g). Find T when l = 0.8 and g = 9.8. Give your answer correct to 3 significant figures."),
           p("(a) v = 12 + (−3) × 2.5 = 12 − 7.5 = <strong>4.5</strong>.") +
           p("(b) F = 9 × (−10) ÷ 5 + 32 = −18 + 32 = <strong>14</strong> (14 °F).") +
           p("(c) T = 2 × π × √(0.8 ÷ 9.8) = 2 × π × 0.2857&hellip; = 1.7951&hellip; = <strong>1.80 s</strong> (3 s.f.).") +
           p("Check (c): keep the full calculator value until the last step; the zero in 1.80 is a significant figure and must be written.", "color:#4A5568;")) +
    p("Sometimes you must <strong>write</strong> the formula yourself from a description, then use it.") +
    worked(7, p("A taxi charges a fixed fee of 4 dollars plus 1.50 dollars for each kilometre travelled.") +
              p("(a) Write a formula for the cost, C dollars, of a journey of d kilometres.") +
              p("(b) Work out the cost of a 12 km journey."),
           p("(a) <strong>C = 4 + 1.5d</strong>.") +
           p("(b) C = 4 + 1.5 × 12 = 4 + 18 = <strong>22 dollars</strong>.") +
           p("Check: 12 km at 1.50 dollars is 18 dollars, plus the 4 dollar fee ✓", "color:#4A5568;")) +
    note("Take care", "Use the letters given in the question, exactly as written (C and d, not c and D), and make sure the formula has the subject and an equals sign: &ldquo;4 + 1.5d&rdquo; on its own is an expression, not a formula."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;When x = 3, 2x = 23.&rdquo;",
     "2x means 2 × x, so when x = 3, 2x = 2 × 3 = <strong>6</strong>. Letters joined to numbers are multiplied, not written next to each other as digits."),
    ("&ldquo;When x = −3, x<sup>2</sup> = −9.&rdquo;",
     "x<sup>2</sup> = (−3) × (−3) = <strong>9</strong>. Put negative values in brackets: the square of any non-zero number is positive.")])

apps = applications([
    ("Spreadsheets", "A spreadsheet formula such as =B2*C2 is algebra: the cell names are letters, and the computer substitutes the values in each row."),
    ("Bills and charges", "Taxi fares, phone plans and electricity bills are fixed charge + rate × usage, e.g. C = 4 + 1.5d."),
    ("Science and engineering", "Physicists substitute into formulas such as v = u + at and E = ½mv<sup>2</sup> to predict speeds and energies."),
    ("Medicine", "Doctors work out a child&rsquo;s dose of medicine from a formula in terms of body mass, e.g. dose = 15m milligrams for m kg.")])

summ = summary([
    "A letter can stand for a general number; an expression such as 2n − 3 describes a rule for every value of n.",
    "Conventions: 3n means 3 × n, ab means a × b, x<sup>2</sup> means x × x, n/4 means n ÷ 4.",
    "Term, coefficient, expression, formula and equation have exact meanings.",
    "To substitute, replace each letter with its value and follow BIDMAS: 3x<sup>2</sup> is not (3x)<sup>2</sup>.",
    "Put negative values in brackets: (−2)<sup>2</sup> = 4 and (−2)<sup>3</sup> = −8.",
    "In a formula, substitute into the right-hand side to find the subject; give units and round only at the end."])

prac = practice([
    (p("Write an algebraic expression for each of these. Use n for the number.") +
     p("(a) A number decreased by 7. &nbsp;(b) The product of 3 and a number. &nbsp;(c) The square of a number. &nbsp;(d) The sum of two consecutive whole numbers, the smaller being n.") +
     p("(e) What does the expression 5n + 2 represent?"),
     "(a) n − 7 &nbsp;(b) 3n &nbsp;(c) n<sup>2</sup> &nbsp;(d) n + (n + 1) = 2n + 1 &nbsp;(e) five times the number, plus 2"),
    (p("(a) a = 5 and b = 2. Find the value of (i) a + b, (ii) a − b, (iii) ab, (iv) a/b, (v) a<sup>2</sup> − 3b.") +
     p("(b) Use A = lw to find the area of a rectangle with length 7 cm and width 4 cm."),
     "(a)(i) 7 &nbsp;(ii) 3 &nbsp;(iii) 10 &nbsp;(iv) 2.5 &nbsp;(v) 25 − 6 = 19 &nbsp;(b) 28 cm<sup>2</sup>"),
    (p("p = −4 and q = 3. Find the value of") +
     p("(a) 2p + q, &nbsp;(b) p<sup>2</sup>, &nbsp;(c) pq<sup>2</sup>, &nbsp;(d) (p − q)/(p + q)."),
     "(a) −8 + 3 = <strong>−5</strong> &nbsp;(b) (−4)<sup>2</sup> = <strong>16</strong> &nbsp;(c) −4 × 9 = <strong>−36</strong> &nbsp;(d) (−7) ÷ (−1) = <strong>7</strong>"),
    (p("A phone plan costs 12 dollars each month plus 0.05 dollars for each text message sent.") +
     p("(a) Write a formula for the total monthly cost, C dollars, when t text messages are sent.") +
     p("(b) Work out C when t = 140."),
     "(a) <strong>C = 12 + 0.05t</strong> &nbsp;(b) C = 12 + 0.05 × 140 = 12 + 7 = <strong>19</strong> (19 dollars)"),
    (p("A car is travelling at u m/s. It slows down with acceleration a m/s<sup>2</sup> for t seconds. The distance travelled, s metres, is given by s = ut + ½at<sup>2</sup>.") +
     p("(a) Work out s when u = 12, a = −2.4 and t = 5.") +
     p("(b) The final speed, v m/s, satisfies v<sup>2</sup> = u<sup>2</sup> + 2as. Use your answer to (a) to find v.") +
     p("(c) Show that the formula v = u + at gives the same value of v."),
     "(a) s = 12 × 5 + ½ × (−2.4) × 25 = 60 − 30 = <strong>30</strong> &nbsp;(b) v<sup>2</sup> = 144 + 2 × (−2.4) × 30 = 144 − 144 = 0, so <strong>v = 0</strong> (the car has stopped) &nbsp;(c) v = 12 + (−2.4) × 5 = 12 − 12 = 0 ✓")])

book = bookrefs([
    {'section': 'Section 2.3 <em>Formulae</em>: writing expressions and formulae, and substituting numbers into them', 'pages': '59&ndash;63', 'examples': 'Examples on pages 61 and 62', 'exercise': 'Chapter 2 Exercises 4&ndash;8 (pages 59&ndash;63)'},
    {'section': 'Section 2.2 <em>Directed numbers</em>: calculating with negative numbers', 'pages': '57&ndash;58', 'examples': 'Example on page 57', 'exercise': 'Chapter 2 Exercise 2 (page 57) and Exercise 3 (page 58)'}])
res = resources(book, "C2.1 / E2.1", "17 (Core) and 37 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 19: Algebraic Manipulation",
                     "You will simplify expressions by collecting like terms, expand brackets, factorise, and (Extended) complete the square.")]
HTML = lesson(N, "Introduction to Algebra", "Topic 2: Algebra and Graphs &middot; Lesson 18", parts)
