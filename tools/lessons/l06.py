import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 6
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 6.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.6", name="The four operations", page="14 (Core) and 33 (Extended)",
    core=[("Use the four operations for calculations with integers, fractions and decimals, including correct ordering of operations and use of brackets.",
           "Includes: negative numbers; improper fractions; mixed numbers; practical situations, e.g. temperature changes.")],
    ext=[],
    extra_note="E1.6 has exactly the same wording as C1.6. Most of this lesson is non-calculator work, as on Paper 1 and Paper 2.")],
    p("You need Lesson 1 (factors, multiples, HCF and LCM), Lesson 3 (powers and roots) and Lesson 4 (fractions and decimals). You should also know:") +
    ul(["your multiplication tables up to 12 × 12",
        "how to change a mixed number to an improper fraction, and simplify a fraction"]))

intro = card(h2("Introduction") +
    p("Addition, subtraction, multiplication and division are the <strong>four operations</strong>. You have used them for years, but IGCSE questions test them with negative numbers, fractions, mixed numbers and decimals, often without a calculator, and in calculations where the <strong>order</strong> of the operations matters.") +
    p("Fluent, accurate arithmetic saves time on every paper: a sign error in −3 − (−5) or a slip in 2 1/4 × 1 1/3 can cost marks in a question that is really about something else.") +
    p("In this lesson you will use mental strategies, calculate with directed (positive and negative) numbers, follow the order of operations, and add, subtract, multiply and divide fractions, mixed numbers and decimals."))

s1 = card(h2("1. Adding and Subtracting, Including Negative Numbers") +
    p("Mental tricks make many calculations easier. Either change to an easier calculation and adjust, or change both numbers so that the answer stays the same.") +
    table(["Trick", "Examples"], [
        ["Do an easier calculation, then adjust", "622 + 99 = 622 + 100 − 1 = 721; &nbsp;39 + 38 = 40 + 40 − 3 = 77; &nbsp;135 − 97 = 135 − 100 + 3 = 38"],
        ["Move an amount from one number to the other (addition)", "57 + 23 = 60 + 20 = 80; &nbsp;136 + 48 = 140 + 44 = 184"],
        ["Add the same amount to both numbers (subtraction keeps the same difference)", "286 − 47 = 289 − 50 = 239; &nbsp;104 − 36 = 108 − 40 = 68"]]) +
    h3("Directed numbers") +
    p("A <strong>directed number</strong> has a sign. To <strong>add</strong> a number, move along the number line in the direction of its sign; to <strong>subtract</strong> a number, move in the opposite direction (Figure 6.1). Think of a bath: adding hot water (+) makes it hotter; taking away cold water (−) also makes it hotter.") +
    table(["Operation", "Move", "Memory aid", "Example"], [
        ["+ (+)", "right", "adding hot water: hotter", "10 + (+6) = 16"],
        ["+ (−)", "left", "adding cold water: colder", "10 + (−6) = 4"],
        ["− (+)", "left", "taking away hot water: colder", "10 − (+6) = 4"],
        ["− (−)", "right", "taking away cold water: hotter", "10 − (−6) = 16"]]) +
    fig("fig6-1-directed-numbers.png", 1, "Adding −6 moves 6 to the left; subtracting −6 moves 6 to the right.",
        "Two number lines from 0 to 18. On the first, an arrow goes from 10 left to 4, labelled 10 + (-6) = 4. On the second, an arrow goes from 10 right to 16, labelled 10 - (-6) = 16.", 700) +
    worked(1, p("Work out (a) the sum of 54 and −107, &nbsp;(b) −287 + (−75), &nbsp;(c) 362 − (−99).") +
              p("(d) At 06 00 the temperature in a town was −7 °C. By 14 00 it was 5 °C. By how many degrees did the temperature rise?"),
           p("(a) 54 + (−107) = 54 − 107. Start at 54 and move 107 left: <strong>−53</strong>.") +
           p("(b) −287 − 75: start at −287 and move 75 further left: <strong>−362</strong>.") +
           p("(c) Subtracting a negative is adding: 362 + 99 = 362 + 100 − 1 = <strong>461</strong>.") +
           p("(d) Rise = 5 − (−7) = 5 + 7 = <strong>12 °C</strong>.") +
           p("Check (d): counting up from −7 to 0 is 7 degrees, then 0 to 5 is 5 more: 12 ✓.", "color:#4A5568;")) +
    p("Number pyramids are good practice. In Figure 6.2 the bottom row is given; each box above is worked out from the two boxes below it.") +
    fig("fig6-2-pyramids.png", 2, "Completed number pyramids. Addition: −1 + (−2) = −3. Subtraction: −1 − (−2) = 1. Multiplication: −1 × (−2) = 2.",
        "Three number pyramids with the same style. Addition pyramid: bottom row -1, -2, -1, 2; next row -3, -3, 1; next -6, -2; top -8. Subtraction pyramid (left minus right): bottom -1, -2, -1, 3; next 1, -1, -4; next 2, 3; top -1. Multiplication pyramid: bottom -1, -2, -1, 2; next 2, 2, -2; next 4, -4; top -16.", 760) +
    note("Take care", "There is no sign rule for addition and subtraction: the sign of the answer depends on the sizes of the numbers. 3 + (−5) = −2 but 5 + (−3) = 2. Use the number line."))

s2 = card(h2("2. Multiplying and Dividing, Including Negative Numbers") +
    table(["Trick", "Examples"], [
        ["Do an easier multiplication, then adjust", "48 × 5 = 480 ÷ 2 = 240; &nbsp;59 × 7 = 420 − 7 = 413; &nbsp;171 × 101 = 17 100 + 171 = 17 271"],
        ["Split a number into factors", "35 × 18 = 35 × 2 × 9 = 70 × 9 = 630; &nbsp;240 ÷ 8 = 240 ÷ 2 ÷ 2 ÷ 2 = 30"],
        ["Change the order", "76 × 5 × 2 = 76 × 10 = 760; &nbsp;4 × 23 × 5 = 20 × 23 = 460"],
        ["Multiples of 10", "800 × 90 = 8 × 9 × 1000 = 72 000; &nbsp;7200 ÷ 8 = 900"]]) +
    p("Multiplying or dividing by a positive number keeps the sign; multiplying or dividing by a negative number changes it. So <strong>same signs give a positive answer</strong> and <strong>different signs give a negative answer</strong>.") +
    table(["Signs", "Result", "Memory aid", "Examples"], [
        ["(+) × (+), (+) ÷ (+)", "+", "a friend of a friend is a friend", "6 × 3 = 18; 6 ÷ 3 = 2"],
        ["(−) × (−), (−) ÷ (−)", "+", "an enemy of an enemy is a friend", "−6 × (−3) = 18; −6 ÷ (−3) = 2"],
        ["(+) × (−), (−) × (+)", "−", "a friend of an enemy is an enemy", "6 × (−3) = −18; −6 ÷ 3 = −2"]]) +
    p("With several numbers, count the negative signs: an <strong>even</strong> number of them gives a positive answer, an <strong>odd</strong> number a negative answer.") +
    worked(2, p("Work out (a) −320 ÷ 4, &nbsp;(b) 3 × (−2) × (−5) × 4 × (−10), &nbsp;(c) 3000 × 600, &nbsp;(d) 20 × 40 × 60.") +
              p("(e) Find the pair of integers with a sum of 2 and a product of −8. &nbsp;(f) Find the pair with a sum of −10 and a product of 16."),
           p("(a) Different signs: <strong>−80</strong>.") +
           p("(b) Three negatives, so the answer is negative. 3 × 2 × 5 × 4 × 10 = 1200, so <strong>−1200</strong>.") +
           p("(c) 3 × 6 = 18 with 2 + 2 = 4 zeros: <strong>1 800 000</strong>. &nbsp;(d) 2 × 4 × 6 = 48 with three zeros: <strong>48 000</strong>.") +
           p("(e) A negative product means one positive and one negative number; the factor pairs of 8 are 1, 8 and 2, 4. 4 + (−2) = 2: <strong>4 and −2</strong>.") +
           p("(f) A positive product and a negative sum means both are negative: −2 + (−8) = −10 and (−2) × (−8) = 16: <strong>−2 and −8</strong>.") +
           p("Check (b) step by step: 3 × (−2) = −6; −6 × (−5) = 30; 30 × 4 = 120; 120 × (−10) = −1200 ✓.", "color:#4A5568;")))

s3 = card(h2("3. The Order of Operations") +
    p("When a calculation has more than one operation, work in this order. Many people remember it as <strong>BIDMAS</strong>.") +
    table(["Order", "What to do"], [
        ["<strong>B</strong>rackets", "Work out anything inside brackets first."],
        ["<strong>I</strong>ndices", "Then powers and roots (squares, cubes, √)."],
        ["<strong>D</strong>ivision and <strong>M</strong>ultiplication", "Then divisions and multiplications, in the order they appear from left to right."],
        ["<strong>A</strong>ddition and <strong>S</strong>ubtraction", "Finally additions and subtractions, in the order they appear from left to right."]]) +
    p("A fraction line acts as a bracket: work out the whole top and the whole bottom before dividing. A root sign acts as a bracket around everything under it.") +
    worked(3, p("Work out (a) 2 + 3 × 4 − 5, &nbsp;(b) 15 − (2 + 3) × 2, &nbsp;(c) 2<sup>3</sup> + √16, &nbsp;(d) 20 ÷ 4 × 5, &nbsp;(e) (−3)<sup>2</sup> − 4 × (−2), &nbsp;(f) (12 + 18) ÷ (2 × 3)."),
           p("(a) 3 × 4 = 12 first: 2 + 12 − 5 = <strong>9</strong>.") +
           p("(b) Bracket: 5; then 5 × 2 = 10; 15 − 10 = <strong>5</strong>.") +
           p("(c) 8 + 4 = <strong>12</strong>.") +
           p("(d) Left to right: 20 ÷ 4 = 5, then 5 × 5 = <strong>25</strong> (not 20 ÷ 20 = 1).") +
           p("(e) 9 − (−8) = 9 + 8 = <strong>17</strong>.") +
           p("(f) 30 ÷ 6 = <strong>5</strong>.") +
           p("Check: a scientific calculator follows the same order, so type each calculation exactly as written to confirm.", "color:#4A5568;")) +
    note("Take care", "D before M in BIDMAS does not mean that division comes before multiplication: they have equal priority and go left to right. The same is true for addition and subtraction: 10 − 4 + 3 = 9, not 3."))

s4 = card(h2("4. Fractions and Mixed Numbers") +
    table(["Operation", "Method", "Example"], [
        ["Add or subtract", "Write with a common denominator, then add or subtract the numerators.", "2/3 + 1/4 = 8/12 + 3/12 = 11/12"],
        ["Multiply", "Multiply the numerators and multiply the denominators; cancel common factors first.", "3/5 × 10/9 = (3 × 10)/(5 × 9) = 30/45 = 2/3"],
        ["Divide", "Multiply by the reciprocal of the second fraction.", "4/7 ÷ 2/3 = 4/7 × 3/2 = 12/14 = 6/7"]]) +
    p("Change mixed numbers to improper fractions before you multiply or divide (and, if you prefer, before you add or subtract). Give the final answer in its simplest form, as a mixed number if the question uses mixed numbers.") +
    worked(4, p("Without using a calculator, work out (a) 3 1/2 − 1 4/5, &nbsp;(b) 2 1/4 × 1 1/3, &nbsp;(c) 1 7/8 ÷ 2 1/2. Show all your working."),
           p("(a) 7/2 − 9/5 = 35/10 − 18/10 = 17/10 = <strong>1 7/10</strong>.") +
           p("(b) 9/4 × 4/3 = 36/12 = <strong>3</strong> (or cancel the 4s and 9 with 3 first).") +
           p("(c) 15/8 ÷ 5/2 = 15/8 × 2/5 = 30/40 = <strong>3/4</strong>.") +
           p("Check (c): 3/4 × 2 1/2 = 3/4 × 5/2 = 15/8 = 1 7/8 ✓.", "color:#4A5568;")) +
    note("Take care", "Do not add the denominators: 1/2 + 1/3 is not 2/5. With a common denominator, 1/2 + 1/3 = 3/6 + 2/6 = 5/6."))

s5 = card(h2("5. Decimals") +
    p("To <strong>multiply</strong> decimals, ignore the decimal points, multiply the whole numbers, then give the answer as many decimal places as the two numbers have together. To <strong>divide</strong> by a decimal, multiply both numbers by the same power of 10 so that you divide by a whole number.") +
    worked(5, p("Without using a calculator, work out (a) 0.3 × 0.04, &nbsp;(b) 2.4 × 1.5, &nbsp;(c) 12.5 ÷ 2.5, &nbsp;(d) 3.6 ÷ 0.04."),
           p("(a) 3 × 4 = 12, with 1 + 2 = 3 decimal places: <strong>0.012</strong>.") +
           p("(b) 24 × 15 = 360, with 2 decimal places: 3.60 = <strong>3.6</strong>.") +
           p("(c) Multiply both by 10: 125 ÷ 25 = <strong>5</strong>.") +
           p("(d) Multiply both by 100: 360 ÷ 4 = <strong>90</strong>.") +
           p("Check (d): dividing by a number less than 1 makes the answer larger than 3.6 ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Two negatives make a positive, so −3 − 5 = 8 (or 2).&rdquo;",
     "The rule &ldquo;same signs give a positive&rdquo; is for <strong>multiplying and dividing</strong>. For −3 − 5, start at −3 and move 5 left: <strong>−8</strong>."),
    ("&ldquo;2 + 3 × 4 = 20, working from left to right.&rdquo;",
     "Multiplication comes before addition: 3 × 4 = 12, then 2 + 12 = <strong>14</strong>. Only operations of equal priority go left to right.")])

apps = applications([
    ("Weather", "A temperature that falls from 4 °C to −9 °C has changed by 4 − (−9) = 13 degrees; scientists record such changes with directed numbers."),
    ("Banking", "An account at −250 (overdrawn) that receives 400 shows −250 + 400 = 150; withdrawing again is subtraction of a positive number."),
    ("Cooking", "Scaling a recipe that uses 2 1/4 cups of flour by 1 1/3 needs 2 1/4 × 1 1/3 = 3 cups."),
    ("Spreadsheets and coding", "Computers follow the order of operations exactly: =2+3*4 gives 14, so formulas need brackets in the right places.")])

summ = summary([
    "Use mental tricks: change to an easier calculation and adjust, or change both numbers without changing the answer.",
    "Adding a negative moves left; subtracting a negative moves right: a − (−b) = a + b.",
    "Multiplying or dividing: same signs give +, different signs give −. With many factors, count the negatives.",
    "Order of operations: Brackets, Indices, then × and ÷ (left to right), then + and − (left to right).",
    "Fractions: common denominator to add or subtract; multiply tops and bottoms; divide by multiplying by the reciprocal.",
    "Change mixed numbers to improper fractions before multiplying or dividing.",
    "Decimals: count decimal places when multiplying; make the divisor a whole number when dividing."])

prac = practice([
    (p("(a) The temperature at midnight was −7 °C. By noon it had risen by 12 °C. Find the temperature at noon.") +
     p("(b) Work out −15 − (−9). &nbsp;&nbsp;(c) Work out (−4) × (−6) ÷ (−3)."),
     "(a) 5 °C &nbsp;(b) −15 + 9 = −6 &nbsp;(c) 24 ÷ (−3) = −8"),
    (p("Work out") +
     p("(a) 15 − (2 + 3) × 2 &nbsp;&nbsp;(b) 2<sup>3</sup> + √16 &nbsp;&nbsp;(c) (18 − 3<sup>2</sup>) ÷ (−3)"),
     "(a) 5 &nbsp;(b) 12 &nbsp;(c) 9 ÷ (−3) = −3"),
    (p("Without using a calculator, work out the following. Show all your working and give each answer as a fraction or mixed number in its simplest form.") +
     p("(a) 2 3/4 + 1 5/6 &nbsp;&nbsp;(b) 3 1/3 ÷ 1 1/9"),
     "(a) 11/4 + 11/6 = 33/12 + 22/12 = 55/12 = 4 7/12 &nbsp;(b) 10/3 ÷ 10/9 = 10/3 × 9/10 = 90/30 = 3"),
    (p("(a) Without using a calculator, work out 0.6 × 0.07 and 4.8 ÷ 0.06.") +
     p("(b) Given that 47 × 23 = 1081, find the value of (i) 4.7 × 0.23, &nbsp;(ii) 1081 ÷ 0.23."),
     "(a) 0.042 and 480 ÷ 6 = 80 &nbsp;(b) (i) 1.081 &nbsp;(ii) 1081 ÷ 23 = 47, so 1081 ÷ 0.23 = 4700"),
    (p("(a) Insert one pair of brackets to make this statement correct: &nbsp;6 + 4 × 5 − 2 = 48") +
     p("(b) Find two integers whose sum is −3 and whose product is −40.") +
     p("(c) A water tank is 3/5 full. After 42 litres are used, it is 1/4 full. Work out the capacity of the tank."),
     "(a) (6 + 4) × 5 − 2 = 48 &nbsp;(b) 5 and −8 &nbsp;(c) 3/5 − 1/4 = 7/20 of the tank is 42 litres, so the capacity is 42 ÷ 7/20 = 42 × 20/7 = <strong>120 litres</strong>")])

book = bookrefs([{'section': 'Section 1.1 <em>Arithmetic</em>: decimals, the order of operations, fractions and decimals', 'pages': '2&ndash;6', 'examples': 'Examples on pages 2, 4, 5 and 6', 'exercise': 'Exercises 1&ndash;4 (pages 2&ndash;6)'}, {'section': 'Section 2.2 <em>Directed numbers</em>', 'pages': '57&ndash;58', 'examples': 'Example on page 57', 'exercise': 'Chapter 2 Exercises 2 and 3 (pages 57&ndash;58)'}])
res = resources(book, "C1.6 / E1.6", "14 (Core) and 33 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, s5, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 7: Indices I",
                     "You will use positive, zero and negative indices and (Extended) fractional indices, and apply the rules of indices to numbers.")]
HTML = lesson(N, "The Four Operations", "Topic 1: Number &middot; Lesson 6", parts)
