import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 16
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 16.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.17", name="Exponential growth and decay", page="36 (Extended)",
    core=[],
    ext=[("Use exponential growth and decay.",
          "e.g. depreciation, population change. Knowledge of e is not required.")],
    extra_note="C1.17 is Extended content only. Graphs of exponential functions are in Lesson 27.")],
    p("You need Lesson 7 (indices) and Lesson 13 (percentage change, multipliers, compound interest and repeated percentage change). You should also know:") +
    ul(["the multiplier for an increase of r% is 1 + r/100 and for a decrease of r% is 1 − r/100",
        "how to use the power key on your calculator, e.g. 0.9⁶"]))

intro = card(h2("Introduction") +
    p("In Lesson 13 an amount of money grew by the same percentage every year with compound interest. Growth by the <strong>same percentage</strong> in equal time intervals is called <strong>exponential growth</strong>; a fall by the same percentage in equal time intervals is <strong>exponential decay</strong>.") +
    p("Take a sheet of paper 0.1 mm thick and fold it in half again and again. Each fold doubles the thickness, a 100% increase. After 14 folds it would be more than 1 metre thick, and after 42 folds it would be thicker than the distance from the Earth to the Moon. Adding a fixed number of sheets each time (linear growth) would take far, far longer.") +
    p("In this lesson you will compare linear and exponential change, write and use the formula for exponential growth and decay, and solve problems on population change, depreciation and other real situations, including finding the number of periods and the rate."))

s1 = card(h2("1. Linear and Exponential Growth") +
    table(["Linear growth", "Exponential growth"], [
        ["Growth by equal <strong>amounts</strong> in equal time periods.", "Growth by equal <strong>percentages</strong> in equal time periods."],
        ["The amount of growth in each period is always the same.", "The amount of growth in each period is greater each time."],
        ["The graph of amount against time is a straight line.", "The graph of amount against time is a curve of increasing steepness."],
        ["Simple interest makes money grow linearly.", "Compound interest makes money grow exponentially."]]) +
    fig("fig16-1-linear-exponential.png", 1, "Starting at 100: adding 20 each period (linear) and multiplying by 1.2 each period (exponential).",
        "Graph of amount against periods 0 to 10. Linear: 100, 120, 140, up to 300, a straight line. Exponential: 100, 120, 144, 172.8, up to 619.17, a curve that gets steeper. The two agree after one period and then the exponential curve pulls away.", 720) +
    p("Both start at 100 and both reach 120 after one period, but after 10 periods the exponential amount is more than twice the linear amount (Figure 16.1).") +
    formula("amount after n periods = starting amount × (1 + r/100)ⁿ", "growth: multiplier greater than 1 &nbsp;&middot;&nbsp; decay: amount × (1 − r/100)ⁿ, multiplier between 0 and 1") +
    worked(1, p("(a) A colony of 200 bacteria doubles in number every hour. How many bacteria are there after 6 hours?") +
              p("(b) A city has a population of 500 000. The population grows by 3% each year. Calculate the population after 10 years, correct to the nearest thousand."),
           p("(a) Doubling is a 100% increase, a multiplier of 2: 200 × 2⁶ = 200 × 64 = <strong>12 800</strong>.") +
           p("(b) Multiplier 1.03: 500 000 × 1.03¹⁰ = 671 958.1&hellip; = <strong>672 000</strong>.") +
           p("Check (b): simple growth of 3% would add 15 000 a year, 150 000 in 10 years, giving 650 000; exponential growth gives more ✓.", "color:#4A5568;")) +
    note("Take care", "The power is the number of <strong>periods</strong>. If a population grows by 3% per year for 10 years, the multiplier is 1.03 and the power is 10, not 3 × 10 = 30% added once."))

s2 = card(h2("2. Exponential Decay and Depreciation") +
    p("When the value of an item such as a car or a laptop falls over time, this is <strong>depreciation</strong>. If it falls by the same percentage each year, it is exponential decay: a 10% fall each year means the value is multiplied by 0.9 each year (Figure 16.2).") +
    fig("fig16-2-depreciation.png", 2, "A car worth 12 950 dollars losing 10% of its value each year.",
        "Graph of value in dollars against n years from 0 to 10. The curve starts at 12 950 and falls more slowly each year: 11 655, 10 490, 9441, and so on, reaching about 4515 after 10 years. The point after 6 years, 6882.16, is marked with dashed lines.", 720) +
    worked(2, p("A used-car seller finds that the value of a particular type of car decreases exponentially by 10% each year.") +
              p("(a) Write a formula for the value of the car after n years, when its starting value is s dollars.") +
              p("(b) A car of this type has a starting value of 12 950 dollars. Calculate its value after 6 years, correct to the nearest 10 dollars."),
           p("(a) Each year the value is 90% of the year before: value = <strong>s × 0.9ⁿ</strong>.") +
           p("(b) 12 950 × 0.9⁶ = 6882.16&hellip; = <strong>6880 dollars</strong> (to the nearest 10 dollars).") +
           p("Check: the value falls by less each year (1295, then 1165.50, &hellip;) because 10% is taken of a smaller amount each time ✓.", "color:#4A5568;")) +
    worked(3, p("Nidhi models the thickness of a layer of bubbles with the formula thickness after n minutes = s × 0.6ⁿ, where s cm is the starting thickness.") +
              p("(a) By what percentage does the thickness decrease each minute?") +
              p("(b) The layer is 8.0 cm thick. Calculate its thickness 5 minutes later, correct to the nearest millimetre."),
           p("(a) The multiplier is 0.6 = 1 − 0.4, so the thickness decreases by <strong>40%</strong> each minute.") +
           p("(b) 8.0 × 0.6⁵ = 0.622&hellip; cm = <strong>0.6 cm</strong> (6 mm).") +
           p("Check: a multiplier of 0.6 keeps 60%, so 40% is lost ✓.", "color:#4A5568;")) +
    note("Take care", "Exponential decay never reaches zero: the amount keeps getting smaller but is always a percentage of what was there before."))

s3 = card(h2("3. Finding the Number of Periods or the Rate") +
    p("To find <strong>how many periods</strong> it takes to pass a target, try whole numbers of periods on your calculator (trial and improvement) until the amount first goes past the target. To find the <strong>rate</strong> when the change over several periods is known, find the single multiplier that gives that change.") +
    worked(4, p("(a) A machine costs 20 000 dollars and depreciates by 8% each year. After how many complete years is its value first less than 10 000 dollars?") +
              p("(b) The population of a town increases from 8000 to 9680 in 2 years. The percentage increase is the same each year. Find this percentage."),
           p("(a) Value after n years = 20 000 × 0.92ⁿ. Try values of n: after 8 years 20 000 × 0.92⁸ = 10 264.38 (not yet); after 9 years 20 000 × 0.92⁹ = 9443.23. So <strong>9 years</strong>.") +
           p("(b) 8000 × m² = 9680, so m² = 9680 ÷ 8000 = 1.21 and m = √1.21 = 1.1. The population increases by <strong>10%</strong> each year.") +
           p("Check (b): 8000 × 1.1 = 8800 and 8800 × 1.1 = 9680 ✓. Dividing the total increase of 21% by 2 would give 10.5%, which is wrong.", "color:#4A5568;")) +
    note("Take care", "When a question asks for the first year the value is <strong>below</strong> or <strong>above</strong> a target, show the values for the year before and the year after, so the examiner can see why your answer is correct."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A car loses 10% of its value each year, so after 10 years it is worth nothing.&rdquo;",
     "Each year it loses 10% of its <strong>current</strong> value, so after 10 years it keeps 0.9¹⁰ = 0.349, about <strong>35%</strong>, of its starting value."),
    ("&ldquo;A 21% increase over 2 years means 10.5% each year.&rdquo;",
     "Percentages compound: 1.105² = 1.221, not 1.21. The yearly rate is √1.21 − 1 = 0.1, so <strong>10%</strong> each year.")])

apps = applications([
    ("Population", "Countries, cities and animal populations are modelled with a growth rate per year to plan housing, schools and conservation."),
    ("Depreciation", "Cars, phones and machinery lose value by a percentage each year; businesses use this to plan replacement and tax."),
    ("Medicine and science", "The amount of a medicine in the blood and the activity of a radioactive substance both decay exponentially."),
    ("Finance", "Savings with compound interest, loans and inflation all grow exponentially over time.")])

summ = summary([
    "Linear change: equal amounts in equal periods (straight-line graph). Exponential change: equal percentages in equal periods (curved graph).",
    "Growth by r% per period: amount = start × (1 + r/100)ⁿ.",
    "Decay by r% per period: amount = start × (1 − r/100)ⁿ; depreciation is exponential decay.",
    "From a formula such as s × 0.6ⁿ, the multiplier 0.6 means a 40% decrease each period.",
    "To find the number of periods, try whole numbers until the amount first passes the target; show the values either side.",
    "To find the rate from a change over n periods, take the nth root of the overall multiplier."])

prac = practice([
    (p("(a) Write down the multiplier for (i) an increase of 6% per year, (ii) a decrease of 15% per year.") +
     p("(b) 1000 dollars is invested at 4% per year compound interest. Calculate the amount after 7 years. Give your answer correct to the nearest cent."),
     "(a)(i) 1.06 &nbsp;(ii) 0.85 &nbsp;(b) 1000 × 1.04⁷ = <strong>1315.93 dollars</strong>"),
    (p("A city has a population of 500 000. The population is growing at 3% per year.") +
     p("Calculate the population after 10 years. Give your answer correct to 3 significant figures."),
     "500 000 × 1.03¹⁰ = 671 958.2&hellip; = <strong>672 000</strong>"),
    (p("A machine costs 20 000 dollars. It depreciates by 8% each year.") +
     p("(a) Calculate its value after 5 years, correct to the nearest dollar.") +
     p("(b) After how many complete years is its value first less than half of its original value?"),
     "(a) 20 000 × 0.92⁵ = 13 181.63&hellip; = <strong>13 182 dollars</strong> &nbsp;(b) half is 10 000 dollars; after 8 years 10 264.38, after 9 years 9443.23, so <strong>9 years</strong>"),
    (p("The thickness of a layer of bubbles after n minutes is modelled by s × 0.6ⁿ, where s cm is the starting thickness.") +
     p("(a) By what percentage does the thickness decrease each minute?") +
     p("(b) The layer is 8.0 cm thick. Calculate its thickness 5 minutes later, correct to the nearest millimetre."),
     "(a) <strong>40%</strong> &nbsp;(b) 8.0 × 0.6⁵ = 0.622&hellip; = <strong>0.6 cm</strong>"),
    (p("The population of a town increased from 8000 to 9680 in 2 years. The percentage increase was the same each year.") +
     p("(a) Find the percentage increase each year.") +
     p("(b) The population continues to grow at the same rate. Calculate the population 3 years after it reached 9680.") +
     p("(c) Explain why this model may not be reliable for predicting the population in 50 years&rsquo; time."),
     "(a) √(9680 ÷ 8000) = √1.21 = 1.1, so <strong>10%</strong> &nbsp;(b) 9680 × 1.1³ = <strong>12 884</strong> &nbsp;(c) e.g. the growth rate is unlikely to stay constant for so long (space, jobs, housing and migration change)")])

book = bookrefs([{'section': 'Section 1.6 <em>Percentages</em>: compound interest, repeated growth and population growth', 'pages': '33&ndash;35', 'examples': 'Example on page 34', 'exercise': 'Exercise 26 (pages 34&ndash;35)'}, {'section': 'Section 1.2 <em>Number facts and sequences</em>: exponential sequences', 'pages': '13', 'examples': 'Example on page 13'}])
res = resources(book, "E1.17", "36 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 17: Surds",
                     "You will simplify surds such as √20 = 2√5, add and multiply surds, and rationalise the denominator of a fraction. It is the last lesson of Topic 1.")]
HTML = lesson(N, "Exponential Growth and Decay", "Topic 1: Number &middot; Lesson 16", parts)
