import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 10
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 10.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.10", name="Limits of accuracy", page="14 (Core) and 34 (Extended)",
    core=[("Give upper and lower bounds for data rounded to a specified accuracy.",
           "e.g. write down the upper bound of a length measured correct to the nearest metre. (Core: candidates are not expected to find the bounds of the results of calculations.)")],
    ext=[("Find upper and lower bounds of the results of calculations which have used data rounded to a specified accuracy.",
          "e.g. calculate the upper bound of the perimeter or the area of a rectangle with sides measured correct to the nearest centimetre; calculate the lower bound of a speed from a distance and a time that have both been rounded.")],
    extra_note="Statement 1 is the same for Core and Extended; statement 2 is Extended only.")],
    p("You need Lesson 9 (rounding to decimal places, significant figures and the nearest 10, 100, &hellip;). You should also know:") +
    ul(["the inequality symbols ≤ and &lt; and how to show them on a number line (Lesson 5)",
        "the perimeter and area of a rectangle, and speed = distance ÷ time"]))

intro = card(h2("Introduction") +
    p("Every measurement is rounded. A ruler reading of 12 cm (to the nearest centimetre) could come from any length from 11.5 cm up to, but not including, 12.5 cm. These two values are the <strong>lower bound</strong> and the <strong>upper bound</strong>, the <strong>limits of accuracy</strong> of the measurement.") +
    p("Bounds matter when safety or money depends on a calculation: an engineer must know the greatest load a beam might carry, and a pharmacist the smallest dose that might be given. Using rounded values in a calculation can change the answer, and bounds tell you by how much.") +
    p("In this lesson you will write down the bounds of rounded values and (Extended) find the bounds of sums, differences, products and quotients that use rounded data."))

s1 = card(h2("1. Bounds of a Rounded Value") +
    p("Find the <strong>degree of accuracy</strong> (the unit the value was rounded to), then halve it. The lower bound is the rounded value minus this half-unit; the upper bound is the rounded value plus it.") +
    formula("lower bound = value − ½ unit &nbsp;&nbsp;&nbsp; upper bound = value + ½ unit", "For 12 cm to the nearest cm: half-unit 0.5 cm, so 11.5 ≤ length &lt; 12.5.") +
    fig("fig10-1-bounds-number-line.png", 1, "The interval of lengths that round to 12 cm. The lower bound is included; the upper bound is not, because 12.5 would round up to 13.",
        "A number line from 10.5 to 13.5. The interval from 11.5 (filled circle, labelled lower bound) to 12.5 (open circle, labelled upper bound) is shaded. Caption: 11.5 is less than or equal to length, which is less than 12.5.", 700) +
    p("The interval is written as an inequality called an <strong>error interval</strong>: 11.5 ≤ l &lt; 12.5. In exam answers you may simply write the upper bound as 12.5, even though 12.5 itself would round up.") +
    worked(1, p("Write down the lower and upper bounds of each value.") +
              p("(a) 50 kg, to the nearest kilogram &nbsp;(b) 3.2 s, correct to 1 decimal place &nbsp;(c) 150 m, to the nearest 10 m &nbsp;(d) 2400 people, correct to 2 significant figures &nbsp;(e) 0.36 litres, correct to 2 significant figures"),
           p("(a) Unit 1 kg, half 0.5: <strong>49.5 kg and 50.5 kg</strong>.") +
           p("(b) Unit 0.1 s, half 0.05: <strong>3.15 s and 3.25 s</strong>.") +
           p("(c) Unit 10 m, half 5: <strong>145 m and 155 m</strong>.") +
           p("(d) The second significant figure is the hundreds digit, so the unit is 100, half 50: <strong>2350 and 2450</strong>.") +
           p("(e) The unit is 0.01, half 0.005: <strong>0.355 litres and 0.365 litres</strong>.") +
           p("Check: the rounded value is always exactly halfway between its bounds.", "color:#4A5568;")) +
    worked(2, p("The mass, m kilograms, of a bag is 6.4 kg correct to 1 decimal place. Write down the error interval for m."),
           p("Unit 0.1 kg, half 0.05 kg: <strong>6.35 ≤ m &lt; 6.45</strong>.") +
           p("Check: 6.449 rounds to 6.4 ✓ and 6.45 rounds to 6.5, so 6.45 is excluded.", "color:#4A5568;")) +
    note("Take care", "Halve the unit of rounding, not the value: for 150 m to the nearest 10 m the bounds are 145 m and 155 m, not 149.5 m and 150.5 m. The accuracy tells you the unit, not the number of digits in the value."))

s2 = card(h2("2. Bounds of Calculations (Extended)") +
    p("To find the bounds of a calculation, decide which bound of each value makes the result as large (or as small) as possible.") +
    table(["Calculation", "Upper bound of result", "Lower bound of result"], [
        ["a + b", "UB of a + UB of b", "LB of a + LB of b"],
        ["a − b", "UB of a − <strong>LB</strong> of b", "LB of a − <strong>UB</strong> of b"],
        ["a × b", "UB of a × UB of b", "LB of a × LB of b"],
        ["a ÷ b", "UB of a ÷ <strong>LB</strong> of b", "LB of a ÷ <strong>UB</strong> of b"]]) +
    p("For subtraction and division the bounds are &ldquo;crossed&rdquo;: to make a − b or a ÷ b as big as possible, take a as big as possible and b as <strong>small</strong> as possible.") +
    fig("fig10-2-rectangle-bounds.png", 2, "A rectangle measured as 8 cm by 5 cm (each to the nearest cm) could be as small as 7.5 cm by 4.5 cm or almost as large as 8.5 cm by 5.5 cm.",
        "Three rectangles drawn from the same corner: a green smallest rectangle 7.5 by 4.5, a navy measured rectangle 8 by 5, and a red dashed largest rectangle 8.5 by 5.5. Text: largest possible 8.5 x 5.5, upper bound of area 46.75 square cm; smallest possible 7.5 x 4.5, lower bound of area 33.75 square cm; upper bound of perimeter 2 x (8.5 + 5.5) = 28 cm.", 720) +
    worked(3, p("A rectangle measures 8 cm by 5 cm, each correct to the nearest centimetre.") +
              p("Calculate (a) the upper bound of its perimeter, &nbsp;(b) the lower and upper bounds of its area."),
           p("Bounds of the sides: 7.5 and 8.5 cm; 4.5 and 5.5 cm.") +
           p("(a) 2 × (8.5 + 5.5) = <strong>28 cm</strong>.") +
           p("(b) Lower bound 7.5 × 4.5 = <strong>33.75 cm<sup>2</sup></strong>; upper bound 8.5 × 5.5 = <strong>46.75 cm<sup>2</sup></strong>.") +
           p("Check: the area from the rounded values, 8 × 5 = 40 cm<sup>2</sup>, lies between the bounds ✓.", "color:#4A5568;")) +
    worked(4, p("A runner covers 100 m, measured to the nearest metre, in 12.4 seconds, measured to the nearest tenth of a second.") +
              p("Calculate the lower bound and the upper bound of the runner&rsquo;s average speed. Give your answers correct to 3 significant figures."),
           p("Distance: 99.5 ≤ d &lt; 100.5. Time: 12.35 ≤ t &lt; 12.45.") +
           p("Lower bound of speed = LB distance ÷ <strong>UB</strong> time = 99.5 ÷ 12.45 = 7.9919&hellip; = <strong>7.99 m/s</strong>.") +
           p("Upper bound of speed = UB distance ÷ <strong>LB</strong> time = 100.5 ÷ 12.35 = 8.1376&hellip; = <strong>8.14 m/s</strong>.") +
           p("Check: 100 ÷ 12.4 = 8.06 m/s lies between the bounds ✓.", "color:#4A5568;")) +
    worked(5, p("a = 7.2 and b = 3.6, both correct to 1 decimal place. Find the upper and lower bounds of a − b, and the upper bound of a ÷ b."),
           p("7.15 ≤ a &lt; 7.25 and 3.55 ≤ b &lt; 3.65.") +
           p("Upper bound of a − b = 7.25 − 3.55 = <strong>3.7</strong>. Lower bound = 7.15 − 3.65 = <strong>3.5</strong>.") +
           p("Upper bound of a ÷ b = 7.25 ÷ 3.55 = 2.0422&hellip; = <strong>2.04</strong> (3 s.f.).") +
           p("Check: subtracting the upper bound of b would give 7.25 − 3.65 = 3.6, which is not the largest possible difference.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The upper bound of a − b is the upper bound of a minus the upper bound of b.&rdquo;",
     "To make a difference as large as possible, subtract the <strong>smallest</strong> possible b: UB(a − b) = UB(a) − LB(b)."),
    ("&ldquo;A length of 12 cm to the nearest cm has an upper bound of 12.4 cm, because 12.5 rounds up.&rdquo;",
     "The upper bound is <strong>12.5 cm</strong>. Lengths such as 12.49, 12.499, &hellip; all round to 12, so no number less than 12.5 is the largest; we use 12.5 and write l &lt; 12.5.")])

apps = applications([
    ("Engineering", "A beam&rsquo;s safe load is calculated with the lower bound of its strength and the upper bound of the load, so the design is safe in the worst case."),
    ("Medicine", "A dose worked out from a body mass rounded to the nearest kilogram could be slightly too high or low; bounds show the possible range."),
    ("Manufacturing", "Parts are made to a tolerance such as 25 mm ± 0.05 mm; a part fits only if its size is between the bounds."),
    ("Sport", "Race times are given to 0.01 s, so two runners with the same displayed time may still have different real times within the bounds.")])

summ = summary([
    "The bounds of a rounded value are the value ± half the unit of rounding.",
    "Error interval: lower bound ≤ x &lt; upper bound, e.g. 11.5 ≤ l &lt; 12.5.",
    "For significant figures, find the place value of the last significant figure to get the unit.",
    "Extended: add or multiply with matching bounds (UB with UB, LB with LB).",
    "Extended: for subtraction and division cross the bounds: UB(a − b) = UB(a) − LB(b) and UB(a ÷ b) = UB(a) ÷ LB(b).",
    "Round the final bound only at the end, usually to 3 significant figures."])

prac = practice([
    (p("Write down the lower bound and the upper bound of each value.") +
     p("(a) A mass of 50 kg, to the nearest kilogram. &nbsp;(b) A time of 3.2 seconds, correct to 1 decimal place. &nbsp;(c) A length of 150 m, to the nearest 10 metres."),
     "(a) 49.5 kg, 50.5 kg &nbsp;(b) 3.15 s, 3.25 s &nbsp;(c) 145 m, 155 m"),
    (p("(a) The mass, m kg, of a parcel is 3.4 kg correct to 1 decimal place. Complete the statement: &hellip; ≤ m &lt; &hellip;") +
     p("(b) The population, p, of a town is 46 000 correct to 2 significant figures. Write down the error interval for p."),
     "(a) 3.35 ≤ m &lt; 3.45 &nbsp;(b) 45 500 ≤ p &lt; 46 500"),
    (p("The side of a square is 6.3 cm, correct to the nearest millimetre.") +
     p("Calculate the lower bound and the upper bound of the area of the square."),
     "Side bounds 6.25 cm and 6.35 cm. Area: 6.25<sup>2</sup> = <strong>39.0625 cm<sup>2</sup></strong> and 6.35<sup>2</sup> = <strong>40.3225 cm<sup>2</sup></strong>"),
    (p("A car travels 240 km, correct to the nearest 10 km, in 3.5 hours, correct to the nearest tenth of an hour.") +
     p("Calculate the upper bound and the lower bound of the average speed. Give your answers correct to 3 significant figures."),
     "Upper bound = 245 ÷ 3.45 = 71.01&hellip; = <strong>71.0 km/h</strong>. Lower bound = 235 ÷ 3.55 = 66.19&hellip; = <strong>66.2 km/h</strong>"),
    (p("x = 12.6 and y = 4.3, both correct to 1 decimal place.") +
     p("Calculate the upper bound and the lower bound of (x − y) ÷ y. Give your answers correct to 3 significant figures."),
     "(x − y) ÷ y = x ÷ y − 1, which is largest for the largest x and smallest y. Upper bound = (12.65 − 4.25) ÷ 4.25 = 1.976&hellip; = <strong>1.98</strong>. Lower bound = (12.55 − 4.35) ÷ 4.35 = 1.885&hellip; = <strong>1.89</strong>")])

book = bookrefs([{'section': 'Section 1.3 <em>Approximations and estimation</em>: measurements and bounds', 'pages': '15&ndash;17', 'examples': 'Examples 1&ndash;3 on page 15', 'exercise': 'Exercise 12 (page 16) and Exercise 13 (page 17)'}])
res = resources(book, "C1.10 / E1.10", "14 (Core) and 34 (Extended)")

parts = [obj, intro, s1, s2, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 11: Ratio and Proportion",
                     "You will simplify ratios, divide a quantity in a given ratio, and use proportional reasoning with recipes, map scales and best buys.")]
HTML = lesson(N, "Limits of Accuracy", "Topic 1: Number &middot; Lesson 10", parts)
