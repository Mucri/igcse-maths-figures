import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 13
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 13.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.13", name="Percentages", page="15 (Core) and 35 (Extended)",
    core=[("Calculate a given percentage of a quantity.", ""),
          ("Express one quantity as a percentage of another.", ""),
          ("Calculate percentage increase or decrease.", ""),
          ("Calculate with simple and compound interest.",
           "Formulas are <strong>not</strong> given. Percentage calculations may include: deposit; discount; profit and loss (as an amount or a percentage); earnings; percentages over 100%.")],
    ext=[("Calculate using reverse percentages.",
          "e.g. find the cost price given the selling price and the percentage profit. (Extended, statement 4: problems may include repeated percentage change.)")],
    extra_note="Statements 1&ndash;4 are the same for Core and Extended; statement 5 is Extended only. Exponential growth and decay are developed in Lesson 16.")],
    p("You need Lesson 4 (converting between fractions, decimals and percentages), Lesson 9 (rounding) and Lesson 11 (proportion). You should also know:") +
    ul(["that &ldquo;per cent&rdquo; means &ldquo;out of 100&rdquo;, so 35% = 35/100 = 0.35",
        "how to use the power key on your calculator, e.g. 1.08² and 1.032⁵"]))

intro = card(h2("Introduction") +
    p("Percentages are the language of money and statistics. Shops advertise 15% off, banks pay 3.2% interest, governments collect 25% tax, and news reports say a population grew by 4%. Because every percentage is &ldquo;out of 100&rdquo;, percentages make it easy to compare amounts of different sizes.") +
    p("The key tool in this lesson is the <strong>multiplier</strong>: a single number that does a percentage calculation in one step. An increase of 15% means multiply by 1.15; a decrease of 15% means multiply by 0.85. Multipliers also make compound interest and (Extended) reverse percentages straightforward.") +
    p("In this lesson you will find percentages of quantities, write one quantity as a percentage of another, work out percentage change, profit and loss, simple and compound interest, and reverse percentages."))

s1 = card(h2("1. Percentages of Quantities") +
    p("&ldquo;Of&rdquo; means multiply. To find a percentage of a quantity, change the percentage to a decimal (the quickest method on a calculator) or a fraction, then multiply.") +
    table(["Find 80% of 120", "Working"], [
        ["Decimal method", "80% = 0.80, so 0.80 × 120 = 96"],
        ["Fraction method", "80% = 80/100 = 4/5, so 4/5 × 120 = 96"]]) +
    p("To <strong>express one quantity as a percentage of another</strong>, write it as a fraction of the other and multiply by 100. The quantities must be in the same units. If the first quantity is larger, the answer is more than 100%.") +
    worked(1, p("(a) A person earns 25 000 dollars in one year and pays 25% of this as tax. Work out the tax paid.") +
              p("(b) Express 15 as a percentage of 60.") +
              p("(c) In a year group, 67 of the 85 students study Economics. What percentage is this? Give your answer correct to 1 decimal place.") +
              p("(d) A painting sells for 440 dollars and a sculpture for 1200 dollars. Calculate the price of the sculpture as a percentage of the price of the painting, correct to the nearest 1%."),
           p("(a) 0.25 × 25 000 = <strong>6250 dollars</strong>.") +
           p("(b) 15/60 × 100 = <strong>25%</strong>.") +
           p("(c) 67/85 × 100 = 78.82&hellip; = <strong>78.8%</strong>.") +
           p("(d) 1200/440 × 100 = 272.7&hellip; = <strong>273%</strong>.") +
           p("Check (d): the sculpture costs nearly three times as much, so an answer near 300% is sensible ✓.", "color:#4A5568;")) +
    note("Take care", "In (d) the question asks for the sculpture as a percentage <strong>of</strong> the painting, so the painting&rsquo;s price goes on the bottom of the fraction."))

s2 = card(h2("2. Percentage Increase and Decrease") +
    formula("percentage change = (change ÷ original amount) × 100", "the change is the actual increase or decrease; always divide by the <strong>original</strong> amount") +
    p("To increase or decrease an amount by a percentage, use a <strong>multiplier</strong>: an increase of 15% gives 100% + 15% = 115%, so multiply by 1.15; a decrease of 15% gives 85%, so multiply by 0.85 (Figure 13.1).") +
    fig("fig13-1-multipliers.png", 1, "Multipliers for a 15% increase and a 15% decrease, and the reverse operations.",
        "Top: Original 340 (100%) times 1.15 gives New price 391 (115%); an arrow back shows divide by 1.15 (reverse). Bottom: Original 62 (100%) times 0.85 gives Sale price 52.70 (85%); an arrow back shows divide by 0.85 (reverse). Caption: multiplier = (100 plus or minus percentage change) / 100.", 720) +
    p("Business words: <strong>profit</strong> = selling price − cost price, and percentage profit uses the <strong>cost price</strong> as the original amount (a <strong>loss</strong> is a negative profit). A <strong>discount</strong> is a reduction in price. A <strong>deposit</strong> is the first payment when buying in instalments.") +
    worked(2, p("(a) A price increases from 50 dollars to 60 dollars. Find the percentage increase.") +
              p("(b) Increase 340 dollars by 15%.") +
              p("(c) A salary decreases from 30 000 dollars to 27 000 dollars. Find the percentage decrease.") +
              p("(d) A shopkeeper buys a bag for 24 dollars and sells it for 30 dollars. Work out the percentage profit."),
           p("(a) Change = 10; 10/50 × 100 = <strong>20%</strong> increase.") +
           p("(b) 340 × 1.15 = <strong>391 dollars</strong>.") +
           p("(c) Change = 3000; 3000/30 000 × 100 = <strong>10%</strong> decrease.") +
           p("(d) Profit = 30 − 24 = 6 dollars; 6/24 × 100 = <strong>25%</strong> profit.") +
           p("Check (b): 15% of 340 is 51, and 340 + 51 = 391 ✓.", "color:#4A5568;")) +
    note("Take care", "Divide by the <strong>original</strong> value, not the new one. A rise from 50 to 60 is a 20% increase, but a fall from 60 to 50 is only a 16.7% decrease."))

s3 = card(h2("3. Simple and Compound Interest") +
    p("<strong>Simple interest</strong> is paid only on the original amount (the <strong>principal</strong>), so it is the same every year. <strong>Compound interest</strong> is added to the amount each year, and the next year&rsquo;s interest is worked out on the new total, so the interest grows (Figure 13.2). The formulas are <strong>not</strong> given in the exam.") +
    formula("simple interest I = P × R × T ÷ 100", "P = principal, R = rate per cent per year, T = time in years") +
    formula("compound interest: value after n years = P × (1 + r/100)ⁿ", "interest earned = final value − P. A rate of r% per year compounded annually.") +
    fig("fig13-2-simple-compound.png", 2, "1000 dollars invested at 8% per year for 5 years: simple interest adds 80 dollars a year, compound interest multiplies by 1.08 a year.",
        "Line graph of value in dollars against years 0 to 5. Simple interest: 1000, 1080, 1160, 1240, 1320, 1400 (a straight line). Compound interest: 1000, 1080, 1166.40, 1259.71, 1360.49, 1469.33 (curving upwards above the simple interest line).", 720) +
    worked(3, p("(a) Find the simple interest on 2000 dollars invested at 5% per year for 3 years.") +
              p("(b) 1000 dollars is invested at 8% per year compound interest. Work out the value after 2 years and the interest earned.") +
              p("(c) A car costs 15 000 dollars. Its value decreases by 12% each year. Work out its value after 3 years."),
           p("(a) I = 2000 × 5 × 3 ÷ 100 = <strong>300 dollars</strong>.") +
           p("(b) Value = 1000 × 1.08² = <strong>1166.40 dollars</strong>; interest = 1166.40 − 1000 = <strong>166.40 dollars</strong>.") +
           p("(c) A 12% decrease each year is a multiplier of 0.88 each year: 15 000 × 0.88³ = <strong>10 222.08 dollars</strong>.") +
           p("Check (b): year 1 interest is 80, giving 1080; year 2 interest is 8% of 1080 = 86.40, giving 1166.40 ✓.", "color:#4A5568;")) +
    note("Take care", "Repeated percentage change multiplies: three years of 12% depreciation is × 0.88³, <strong>not</strong> a 36% decrease (that would give 9600 dollars). Some banks compound more than once a year; then the rate for each period is the yearly rate divided by the number of periods."))

s4 = card(h2("4. Reverse Percentages (Extended)") +
    p("In a reverse percentage problem you know the amount <strong>after</strong> a percentage change and need the <strong>original</strong>. Write the new amount as a percentage of the original, find the multiplier, and <strong>divide</strong> by it (the orange arrows in Figure 13.1).") +
    worked(4, p("(a) After a 20% increase, a price is 72 dollars. Find the original price.") +
              p("(b) In a sale, all prices are reduced by 15%. A jacket costs 52.70 dollars in the sale. Work out the original price.") +
              p("(c) A shop sells a radio for 87.40 dollars and makes a profit of 15%. Find the cost price."),
           p("(a) 72 is 120% of the original: 72 ÷ 1.2 = <strong>60 dollars</strong>.") +
           p("(b) 52.70 is 85% of the original: 52.70 ÷ 0.85 = <strong>62 dollars</strong>.") +
           p("(c) 87.40 is 115% of the cost price: 87.40 ÷ 1.15 = <strong>76 dollars</strong>.") +
           p("Check (b): 15% of 62 is 9.30, and 62 − 9.30 = 52.70 ✓.", "color:#4A5568;")) +
    note("Take care", "Do <strong>not</strong> find 15% of the sale price and add it on: 52.70 × 1.15 = 60.61 dollars, which is wrong, because the 15% was taken from the original price, not from 52.70."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A price rose by 20% and then fell by 20%, so it is back where it started.&rdquo;",
     "The multipliers are 1.2 and 0.8, and 1.2 × 0.8 = 0.96: the price ends <strong>4% lower</strong> than it started."),
    ("&ldquo;After a 25% increase the price is 150 dollars, so the original was 150 − 25% of 150 = 112.50 dollars.&rdquo;",
     "150 is 125% of the original, so the original is 150 ÷ 1.25 = <strong>120 dollars</strong>.")])

apps = applications([
    ("Shopping", "Discounts, sales tax and price rises are all percentage changes; a multiplier gives the new price in one step."),
    ("Saving and borrowing", "Banks pay compound interest on savings and charge it on loans and credit cards, so small rates grow large over many years."),
    ("Business", "Shops set selling prices by adding a percentage profit to the cost price, and accountants report profit and loss as percentages."),
    ("Population and science", "Populations, bacteria and investments that grow by a fixed percentage each year follow repeated percentage change.")])

summ = summary([
    "To find a percentage of a quantity, multiply by the percentage as a decimal or fraction.",
    "To express A as a percentage of B, work out A/B × 100 (same units); the answer can be more than 100%.",
    "Percentage change = change ÷ original × 100. Percentage profit uses the cost price.",
    "Multiplier for an increase of x%: 1 + x/100; for a decrease of x%: 1 − x/100.",
    "Simple interest: I = PRT/100. Compound interest: value = P(1 + r/100)ⁿ; interest = value − P. These formulas are not given.",
    "Repeated percentage change: multiply by the multiplier once for each period.",
    "(Extended) Reverse percentages: divide the new amount by the multiplier to find the original."])

prac = practice([
    (p("(a) Work out 35% of 240.") +
     p("(b) Express 18 as a percentage of 72.") +
     p("(c) What percentage of 80 is 24?"),
     "(a) 84 &nbsp;(b) 25% &nbsp;(c) 30%"),
    (p("(a) A price decreases from 80 dollars to 64 dollars. Find the percentage decrease.") +
     p("(b) A town&rsquo;s population increases from 2000 to 2400. Find the percentage increase.") +
     p("(c) Increase 650 by 12%."),
     "(a) 16/80 × 100 = <strong>20%</strong> &nbsp;(b) 400/2000 × 100 = <strong>20%</strong> &nbsp;(c) 650 × 1.12 = <strong>728</strong>"),
    (p("(a) Kofi buys a shirt for 12.50 dollars and sells it for 20 dollars. Calculate his percentage profit.") +
     p("(b) A television costs 840 dollars. It can also be bought with a deposit of 15% of the price followed by 12 monthly payments of 63.50 dollars. How much more does it cost to buy the television this way? Give this extra amount as a percentage of 840 dollars, correct to 3 significant figures."),
     "(a) profit 7.50; 7.50/12.50 × 100 = <strong>60%</strong> &nbsp;(b) deposit 126 + payments 762 = 888 dollars, so <strong>48 dollars</strong> more, which is 48/840 × 100 = <strong>5.71%</strong>"),
    (p("Ana invests 4500 dollars for 5 years.") +
     p("(a) Bank A pays simple interest at 3.2% per year. Calculate the interest she would receive.") +
     p("(b) Bank B pays compound interest at 3.2% per year. Calculate the interest she would receive. Give your answer correct to the nearest cent.") +
     p("(c) How much more interest does Bank B pay?"),
     "(a) 4500 × 3.2 × 5 ÷ 100 = <strong>720 dollars</strong> &nbsp;(b) 4500 × 1.032⁵ = 5267.578&hellip;, so interest = <strong>767.58 dollars</strong> &nbsp;(c) <strong>47.58 dollars</strong>"),
    (p("(a) In a sale, prices are reduced by 15%. The sale price of a pair of shoes is 52.70 dollars. Calculate the original price.") +
     p("(b) The population of a town increases by 4% each year. After 2 years the population is 67 600. Calculate the population at the start of the 2 years.") +
     p("(c) Starting from your answer to part (b), after how many complete years will the population first be more than 80 000?"),
     "(a) 52.70 ÷ 0.85 = <strong>62 dollars</strong> &nbsp;(b) 67 600 ÷ 1.04² = <strong>62 500</strong> &nbsp;(c) 62 500 × 1.04⁶ = 79 082 and 62 500 × 1.04⁷ = 82 246, so after <strong>7 years</strong>")])

book = bookrefs([{'section': 'Section 1.6 <em>Percentages</em>: percentages of quantities, percentage change, simple and compound interest', 'pages': '28&ndash;34', 'examples': 'Examples on pages 28, 29, 31, 33 and 34', 'exercise': 'Exercises 22&ndash;26 (pages 28&ndash;34)'}])
res = resources(book, "C1.13 / E1.13", "15 (Core) and 35 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 14: Using a Calculator",
                     "You will use a calculator efficiently, enter values such as times and fractions correctly, and interpret the display, rounding only the final answer.")]
HTML = lesson(N, "Percentages", "Topic 1: Number &middot; Lesson 13", parts)
