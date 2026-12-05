import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 9
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 9.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.9", name="Estimation", page="14 (Core) and 34 (Extended)",
    core=[("Round values to a specified degree of accuracy.", "Includes decimal places and significant figures, e.g. write 5764 correct to the nearest thousand."),
          ("Make estimates for calculations involving numbers, quantities and measurements.", "e.g. by writing each number correct to 1 significant figure, estimate the value of a calculation."),
          ("Round answers to a reasonable degree of accuracy in the context of a given problem.", "")],
    ext=[],
    extra_note="E1.9 has exactly the same wording as C1.9. Bounds of rounded values follow in Lesson 10.")],
    p("You need Lesson 4 (place value in decimals) and Lesson 6 (the four operations). You should be able to:") +
    ul(["name the place value of any digit, e.g. the 7 in 3.0742 is worth 7 thousandths",
        "multiply and divide by multiples of 10 mentally, e.g. 400 × 2000 and 120 ÷ 0.2"]))

intro = card(h2("Introduction") +
    p("Not every answer needs every digit. A newspaper reports a crowd of &ldquo;about 45 000&rdquo;, not 44 857; a builder orders 4 tins of paint, not 3.76 tins. <strong>Rounding</strong> keeps the digits that matter, and <strong>estimating</strong> gives a quick answer that tells you whether a calculator result is sensible.") +
    p("In the exam, rounding instructions are precise: &ldquo;correct to 2 decimal places&rdquo;, &ldquo;correct to 3 significant figures&rdquo;, &ldquo;to the nearest thousand&rdquo;. Unless a question says otherwise, give non-exact answers correct to <strong>3 significant figures</strong> (angles in degrees to 1 decimal place).") +
    p("In this lesson you will round to a given number of decimal places or significant figures, estimate calculations by rounding to 1 significant figure, and choose a sensible accuracy for answers in context."))

s1 = card(h2("1. Rounding to a Given Accuracy") +
    p("To round, find the last digit you are keeping and look at the <strong>next digit</strong> to its right. If that digit is 5 or more, round up (add 1 to the last digit kept); if it is less than 5, leave the last digit as it is. The number line in Figure 9.1 shows why: you move to whichever end is nearer.") +
    fig("fig9-1-rounding.png", 1, "5764 lies nearer 6000 than 5000; 3.14159 lies nearer 3.14 than 3.15.",
        "Two number lines. The first runs from 5000 to 6000 with a dashed line at the halfway point 5500; 5764 is marked past halfway, so it rounds up to 6000. The second runs from 3.14 to 3.15 with halfway at 3.145; 3.14159 is marked below halfway, so it rounds down to 3.14.", 700) +
    worked(1, p("(a) Write 5764 correct to the nearest thousand and correct to the nearest ten.") +
              p("(b) Round 3.14159, 7.835 and 0.0697 correct to 2 decimal places."),
           p("(a) Thousands digit 5, next digit 7 (≥ 5): <strong>6000</strong>. Tens digit 6, next digit 4 (&lt; 5): <strong>5760</strong>.") +
           p("(b) 3.14|159: next digit 1, so <strong>3.14</strong>. 7.83|5: next digit 5, so round up: <strong>7.84</strong>. 0.06|97: next digit 9, so round up: 0.07 (write <strong>0.07</strong>, keeping 2 decimal places).") +
           p("Check: a rounded value must have the same size as the original: 5764 to the nearest thousand is 6000, not 6.", "color:#4A5568;")) +
    h3("Significant figures") +
    p("The <strong>first significant figure</strong> is the first non-zero digit, reading from the left. Count significant figures from there. Zeros <strong>before</strong> the first non-zero digit are not significant; zeros <strong>between</strong> non-zero digits are (Figure 9.2). After rounding a whole number, fill the empty places with zeros to keep its size.") +
    fig("fig9-2-significant-figures.png", 2, "Which digits are significant in 0.004 072 and 70 049.",
        "Digit boxes for 0.004072: the three leading zeros are grey (not significant); 4, 0, 7 and 2 are green (significant), 4 significant figures. Digit boxes for 70049: all five digits are green, including the two zeros between 7 and 4, 5 significant figures.", 700) +
    worked(2, p("Write (a) 48 362 correct to 2 significant figures, &nbsp;(b) 0.004 072 correct to 3 significant figures and to 2 significant figures, &nbsp;(c) 3.996 correct to 3 significant figures, &nbsp;(d) 70 049 correct to 3 significant figures."),
           p("(a) 48|362: next digit 3, so <strong>48 000</strong> (the zeros keep the size).") +
           p("(b) 0.00407|2: next digit 2, so <strong>0.00407</strong>. To 2 s.f.: 0.0040|72, next digit 7, so <strong>0.0041</strong>.") +
           p("(c) 3.99|6: rounding up carries through: <strong>4.00</strong> (write both zeros to show 3 s.f.).") +
           p("(d) 700|49: next digit 4, so <strong>70 000</strong>.") +
           p("Check (c): 4.00 shows the answer is accurate to 3 s.f.; writing just 4 would show only 1 s.f.", "color:#4A5568;")) +
    note("Take care", "Decimal places count digits after the decimal point; significant figures count from the first non-zero digit. 0.0697 is 0.07 to 2 d.p. but 0.070 to 2 s.f."))

s2 = card(h2("2. Estimating Calculations") +
    p("To estimate, round <strong>every number to 1 significant figure</strong>, then work out the easier calculation, usually in your head. Use the symbol <strong>≈</strong> (&ldquo;is approximately equal to&rdquo;); writing = between the original and the rounded calculation would be wrong, because they are not equal.") +
    worked(3, p("By writing each number correct to 1 significant figure, estimate the value of (a) 416 × 1723, &nbsp;(b) (29.7 × 4.13) ÷ 0.48, &nbsp;(c) (6.12 × 19.6) ÷ 0.208. You must show your working."),
           p("(a) 416 × 1723 ≈ 400 × 2000 = <strong>800 000</strong>. (A calculator gives 716 768: the estimate shows the size is right.)") +
           p("(b) (30 × 4) ÷ 0.5 = 120 ÷ 0.5 = <strong>240</strong>. (Exact value 255.5&hellip;)") +
           p("(c) (6 × 20) ÷ 0.2 = 120 ÷ 0.2 = <strong>600</strong>. (Exact value 576.7&hellip;)") +
           p("Check: dividing by a number less than 1 makes the answer bigger, so 120 ÷ 0.2 must be more than 120.", "color:#4A5568;")) +
    p("Other helpful strategies: choose <strong>compatible numbers</strong> that divide easily (198 ÷ 9 ≈ 200 ÷ 10 = 20), or round to the nearest whole number when adding prices.") +
    worked(4, p("(a) Estimate the total cost of three items priced at 12.95, 7.89 and 15.23 dollars.") +
              p("(b) A car travels 238 km in 4.2 hours. Estimate its average speed."),
           p("(a) To the nearest dollar: 13 + 8 + 15 = <strong>about 36 dollars</strong> (exact 36.07).") +
           p("(b) To 1 s.f.: 200 ÷ 4 = 50 km/h. Compatible numbers give a closer estimate: 240 ÷ 4 = <strong>about 60 km/h</strong> (exact 56.7 km/h).") +
           p("Check: an estimate should be easy to work out mentally; it does not have to be very close.", "color:#4A5568;")))

s3 = card(h2("3. Answers to a Reasonable Accuracy") +
    p("Choose an accuracy that suits the <strong>context</strong> and the accuracy of the data. Lengths measured to the nearest centimetre do not give an answer to the nearest micrometre. Some answers must be whole numbers, and the context decides whether to round up or down.") +
    table(["Situation", "Calculator answer", "Sensible answer"], [
        ["158 students; each coach holds 45", "3.51&hellip; coaches", "4 coaches (round up: everyone must travel)"],
        ["How many 0.35 kg bags can be filled from 5 kg?", "14.28&hellip; bags", "14 bags (round down: only full bags count)"],
        ["Average speed of a car", "56.666&hellip; km/h", "56.7 km/h (3 s.f.)"],
        ["Mean height of a class, measured to the nearest cm", "157.3846&hellip; cm", "157 cm or 157.4 cm"]]) +
    worked(5, p("A room has 4 walls, each 4.65 m long and 2.4 m high. The walls need two coats of paint. One litre of paint covers 9.5 m<sup>2</sup> and paint is sold in 2.5 litre tins. How many tins must be bought?"),
           p("Area of one coat: 4 × 4.65 × 2.4 = 44.64 m<sup>2</sup>. Two coats: 89.28 m<sup>2</sup>.") +
           p("Paint needed: 89.28 ÷ 9.5 = 9.397&hellip; litres. Tins: 9.397&hellip; ÷ 2.5 = 3.76&hellip;") +
           p("3 tins would not be enough, so <strong>4 tins</strong>.") +
           p("Check with an estimate: 4 × 5 × 2 × 2 = 80 m<sup>2</sup>, 80 ÷ 10 = 8 litres, about 3 or 4 tins ✓.", "color:#4A5568;")) +
    note("Take care", "Do not round in the middle of a calculation. Keep the full calculator value (use the ANS key or memory) and round only the final answer, or the error can grow."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;0.004 072 to 2 significant figures is 0.00.&rdquo;",
     "Leading zeros are not significant. The first significant figure is the 4, so to 2 s.f. the answer is <strong>0.0041</strong>."),
    ("&ldquo;48 362 to 2 significant figures is 48.&rdquo;",
     "Rounding must keep the size of the number. Fill the remaining places with zeros: <strong>48 000</strong>.")])

apps = applications([
    ("Shopping", "Rounding prices to the nearest dollar and adding them in your head checks that you have enough money before you reach the till."),
    ("Engineering and building", "Engineers estimate loads and quantities of material before detailed calculations, then order whole numbers of beams, bags or tins."),
    ("News and statistics", "Populations, crowds and budgets are reported to 2 or 3 significant figures, such as &ldquo;48 million people&rdquo;, because more digits would give false precision."),
    ("Science", "Measurements are recorded to the accuracy of the instrument: a ruler to the nearest millimetre, a stopwatch to 0.01 s.")])

summ = summary([
    "Look at the next digit: 5 or more rounds up; less than 5 leaves the last kept digit unchanged.",
    "Decimal places count after the point; significant figures count from the first non-zero digit.",
    "Zeros before the first non-zero digit are not significant; zeros between non-zero digits are.",
    "Keep the size of a rounded whole number with zeros (48 362 ≈ 48 000 to 2 s.f.).",
    "Estimate by rounding every number to 1 significant figure; use ≈ and show the rounded values.",
    "Give answers to a sensible accuracy for the context: 3 s.f. by default, and round up or down when the answer must be a whole number."])

prac = practice([
    (p("(a) Write 5764 correct to the nearest thousand. &nbsp;(b) Round 7.835 correct to 2 decimal places.") +
     p("(c) Write 0.030 59 correct to 3 significant figures. &nbsp;(d) A recipe needs 2.75 cups of flour. Round this to the nearest whole number."),
     "(a) 6000 &nbsp;(b) 7.84 &nbsp;(c) 0.0306 &nbsp;(d) 3"),
    (p("By rounding each number to 1 significant figure, estimate the value of 48 × 22. Show your working.") +
     p("Without working out the exact answer, explain whether your estimate is larger or smaller than the exact value."),
     "50 × 20 = 1000. (Exact 1056.) One number was rounded up by 2 and the other down by 2; rounding 22 down to 20 removes 2 × 48 = 96, more than the 2 × 22 = 44 added by rounding 48 up to 50, so the estimate is smaller."),
    (p("By writing each number correct to 1 significant figure, estimate the value of") +
     p("(31.6 × 0.0487) ÷ 5.92", "text-align:center;font-weight:700;") +
     p("You must show all your working."),
     "(30 × 0.05) ÷ 6 = 1.5 ÷ 6 = <strong>0.25</strong> (exact value 0.2599&hellip;)"),
    (p("Use your calculator to work out √(17.8<sup>2</sup> − 4.62<sup>2</sup>) ÷ 3.05.") +
     p("(a) Write down all the figures on your calculator display. &nbsp;(b) Give your answer correct to 4 significant figures. &nbsp;(c) Give your answer correct to 2 decimal places."),
     "(a) 5.636060805&hellip; &nbsp;(b) 5.636 &nbsp;(c) 5.64"),
    (p("(a) 158 students go on a trip. Each coach holds 45 students. How many coaches are needed?") +
     p("(b) A room has 4 walls, each 3.8 m long and 2.5 m high. One litre of paint covers 12 m<sup>2</sup>. Paint is sold in 2.5 litre tins. The walls need two coats. How many tins of paint must be bought?"),
     "(a) 158 ÷ 45 = 3.51&hellip;, so <strong>4 coaches</strong> &nbsp;(b) area = 4 × 3.8 × 2.5 × 2 = 76 m<sup>2</sup>; 76 ÷ 12 = 6.33&hellip; litres; 6.33&hellip; ÷ 2.5 = 2.53&hellip;, so <strong>3 tins</strong>")])

book = bookrefs([{'section': 'Section 1.3 <em>Approximations and estimation</em>: rounding and estimation', 'pages': '14 and 18', 'examples': 'Examples on pages 14 and 18', 'exercise': 'Exercise 11 (page 14) and Exercise 14 (page 18)'}])
res = resources(book, "C1.9 / E1.9", "14 (Core) and 34 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 10: Limits of Accuracy",
                     "You will find the upper and lower bounds of rounded values and (Extended) the bounds of calculations that use rounded data.")]
HTML = lesson(N, "Estimation", "Topic 1: Number &middot; Lesson 9", parts)
