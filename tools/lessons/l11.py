import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 11
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 11.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.11", name="Ratio and proportion", page="15 (Core) and 34 (Extended)",
    core=[("Understand and use ratio and proportion to: give ratios in their simplest form; divide a quantity in a given ratio; use proportional reasoning and ratios in context.",
           "e.g. 20 : 30 : 40 in its simplest form is 2 : 3 : 4. Contexts include adapting recipes, using map scales and determining best value.")],
    ext=[],
    extra_note="E1.11 has exactly the same wording as C1.11. Direct and inverse proportion with algebra is in Lesson 25.")],
    p("You need Lesson 1 (HCF), Lesson 4 (fractions and simplest form) and Lesson 6 (the four operations). You should also know:") +
    ul(["metric unit conversions: 1 m = 100 cm, 1 km = 1000 m, 1 kg = 1000 g, 1 litre = 1000 ml",
        "how to find a fraction of a quantity, e.g. 3/5 of 60 = 36"]))

intro = card(h2("Introduction") +
    p("A girl makes a necklace: each time she adds two red beads, she adds one blue bead. The <strong>ratio</strong> of red beads to blue beads is 2 : 1 (&ldquo;two to one&rdquo;). The ratio does not say how many beads there are, only how the numbers compare: 8 red with 4 blue, or 20 red with 10 blue, are both in the ratio 2 : 1.") +
    p("Ratios and <strong>proportion</strong> are everywhere: mixing paint or concrete, scaling a recipe, reading a map, sharing profits, comparing prices. The key idea is that quantities in proportion change by the <strong>same multiplier</strong>.") +
    p("In this lesson you will simplify ratios, link ratios to fractions, divide a quantity in a given ratio, compare ratios, and solve problems with proportional reasoning: recipes, map scales and best buys."))

s1 = card(h2("1. Simplifying Ratios") +
    p("Simplify a ratio as you simplify a fraction: divide every part by a common factor until the only common factor is 1. Write ratios with whole numbers, and make the units the same before you simplify.") +
    table(["Ratio", "Method", "Simplest form"], [
        ["35 : 21", "÷ 7", "5 : 3"],
        ["20 : 30 : 40", "÷ 10", "2 : 3 : 4"],
        ["3 : 0.25", "× 4 to clear the decimal", "12 : 1"],
        ["1/2 : 2/3", "× 6 (the LCM of the denominators)", "3 : 4"],
        ["50 cm : 2 m", "change to 50 cm : 200 cm, then ÷ 50", "1 : 4"]]) +
    p("A <strong>unitary ratio</strong> has one part equal to 1, such as 1 : 1.5. It is not usually the simplest form, but it is useful for comparing ratios and for map scales.") +
    h3("Ratios and fractions") +
    p("If red : blue = 2 : 3, there are 2 + 3 = 5 parts altogether. So 2/5 of the beads are red and 3/5 are blue. Comparing the two parts directly gives other fractions: the number of red beads is 2/3 of the number of blue beads, and the number of blue beads is 3/2 of the number of red beads.") +
    worked(1, p("(a) Write 1.2 kg : 400 g in its simplest form. &nbsp;(b) In a class the ratio of boys to girls is 4 : 5. What fraction of the class are girls? &nbsp;(c) Write 2 : 3 in the form 1 : n."),
           p("(a) Same units: 1200 g : 400 g. Divide by 400: <strong>3 : 1</strong>.") +
           p("(b) 4 + 5 = 9 parts, of which 5 are girls: <strong>5/9</strong>.") +
           p("(c) Divide both parts by 2: <strong>1 : 1.5</strong>.") +
           p("Check (a): 1.2 kg is three times 400 g ✓.", "color:#4A5568;")) +
    note("Take care", "Order matters: boys : girls = 4 : 5 is not the same as girls : boys = 4 : 5. And 4 : 5 does not mean 4/5 of the class are boys; boys are 4/9 of the class."))

s2 = card(h2("2. Dividing a Quantity in a Given Ratio") +
    p("Add the parts of the ratio to get the total number of parts. Divide the quantity by this total to find <strong>one part</strong>, then multiply by each part of the ratio (Figure 11.1).") +
    fig("fig11-1-bar-model.png", 1, "Dividing 60 in the ratio 2 : 3: five equal parts of 12.",
        "A bar of 5 equal boxes each containing 12; the first 2 boxes are blue and the last 3 orange. The whole bar is labelled total 60 = 5 equal parts, so 1 part = 12. Below: first share 2 x 12 = 24 (2/5 of 60); second share 3 x 12 = 36 (3/5 of 60).", 700) +
    worked(2, p("(a) Divide 60 dollars in the ratio 2 : 3. &nbsp;(b) Share 240 kg of fertiliser in the ratio 1 : 2 : 5."),
           p("(a) 2 + 3 = 5 parts; one part = 60 ÷ 5 = 12. Shares: 2 × 12 = <strong>24 dollars</strong> and 3 × 12 = <strong>36 dollars</strong>.") +
           p("(b) 1 + 2 + 5 = 8 parts; one part = 240 ÷ 8 = 30 kg. Shares: <strong>30 kg, 60 kg and 150 kg</strong>.") +
           p("Check: 24 + 36 = 60 ✓ and 30 + 60 + 150 = 240 ✓. The shares always add up to the original quantity.", "color:#4A5568;")) +
    worked(3, p("Amira and Ben share some sweets in the ratio 3 : 5. Ben gets 18 more sweets than Amira. How many sweets does each get?"),
           p("The difference between the shares is 5 − 3 = 2 parts, and this is 18 sweets. So one part = 18 ÷ 2 = 9.") +
           p("Amira gets 3 × 9 = <strong>27</strong> and Ben gets 5 × 9 = <strong>45</strong>.") +
           p("Check: 45 − 27 = 18 ✓ and 27 : 45 = 3 : 5 (÷ 9) ✓.", "color:#4A5568;")) +
    note("Take care", "Read what the given amount represents: the <strong>total</strong> (divide by the sum of the parts), <strong>one share</strong> (divide by that part) or the <strong>difference</strong> (divide by the difference of the parts)."))

s3 = card(h2("3. Comparing Ratios and Proportional Reasoning") +
    p("To compare ratios, write them as unitary ratios (1 : n). Summer pink paint mixes red and white in the ratio 2 : 3, and spring pink in the ratio 5 : 7. Which is lighter? Change each ratio so the red part is 1 (Figure 11.2).") +
    fig("fig11-2-unitary-ratios.png", 2, "Summer pink 2 : 3 = 1 : 1.5 and spring pink 5 : 7 = 1 : 1.4. Summer pink has more white for every litre of red, so it is lighter.",
        "Two bars of squares. Summer pink: 2 red squares and 3 white squares, red : white = 2 : 3 = 1 : 1.5. Spring pink: 5 red squares and 7 white squares, red : white = 5 : 7 = 1 : 1.4. Caption: more white for each litre of red, so summer pink is lighter.", 700) +
    p("Two quantities are in <strong>direct proportion</strong> when they increase or decrease by the same multiplier: double the people, double the flour. The <strong>unitary method</strong> finds the value of one unit first, then multiplies.") +
    worked(4, p("(a) 4 apples cost 2 dollars. How much do 10 apples cost?") +
              p("(b) A recipe for 4 people needs 200 g of flour. How much flour is needed for 6 people?") +
              p("(c) A map has a scale of 1 : 250 000. Two towns are 6.4 cm apart on the map. How far apart are they in real life, in kilometres?"),
           p("(a) One apple costs 2 ÷ 4 = 0.50 dollars, so 10 apples cost <strong>5 dollars</strong>.") +
           p("(b) For 1 person: 200 ÷ 4 = 50 g; for 6 people: 6 × 50 = <strong>300 g</strong>. (Or multiply by 6/4 = 1.5.)") +
           p("(c) Real distance = 6.4 × 250 000 = 1 600 000 cm = 16 000 m = <strong>16 km</strong>.") +
           p("Check (c): 1 cm on the map is 250 000 cm = 2.5 km, and 6.4 × 2.5 = 16 ✓.", "color:#4A5568;")) +
    worked(5, p("Rice is sold in a 400 g bag for 2.60 dollars and in a 750 g bag for 4.65 dollars. Which bag is better value? Show your working."),
           p("Compare the cost of the same amount. Per 100 g: small bag 2.60 ÷ 4 = 0.65 dollars; large bag 4.65 ÷ 7.5 = 0.62 dollars.") +
           p("The <strong>750 g bag</strong> is better value, because 100 g costs less.") +
           p("Check: you could also compare grams per dollar: 400 ÷ 2.60 = 153.8 g and 750 ÷ 4.65 = 161.3 g; the larger bag gives more rice per dollar ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;To divide 60 in the ratio 2 : 3, divide 60 by 2 and by 3: 30 and 20.&rdquo;",
     "Divide by the <strong>total</strong> number of parts, 2 + 3 = 5: one part is 12, so the shares are <strong>24 and 36</strong>, which add up to 60."),
    ("&ldquo;Simplifying 50 cm : 2 m gives 25 : 1.&rdquo;",
     "The units must be the same first: 50 cm : 200 cm = <strong>1 : 4</strong>.")])

apps = applications([
    ("Cooking", "A recipe for 4 people becomes a recipe for 10 by multiplying every ingredient by 10/4 = 2.5; the ratios between ingredients stay the same."),
    ("Maps and plans", "On a 1 : 50 000 map, 1 cm stands for 50 000 cm = 0.5 km, so a 7 cm route is 3.5 km long."),
    ("Building", "Concrete is mixed as cement : sand : gravel = 1 : 2 : 4; a builder with 2 bags of cement needs 4 bags of sand and 8 of gravel."),
    ("Business", "Partners who invest 20 000 and 30 000 dollars may share profits in the ratio 2 : 3.")])

summ = summary([
    "A ratio compares quantities; simplify it by dividing every part by a common factor, with the same units and whole numbers.",
    "If a : b, the parts are a/(a + b) and b/(a + b) of the whole.",
    "To divide a quantity in a ratio: add the parts, find one part, multiply by each part.",
    "If you are given a share or a difference, divide by that number of parts to find one part.",
    "Compare ratios by writing them in the form 1 : n.",
    "Direct proportion: use the unitary method (find one unit first) or a single multiplier.",
    "Best buy: compare the cost of the same quantity, or the quantity for the same cost."])

prac = practice([
    (p("Write each ratio in its simplest form.") +
     p("(a) 15 : 25 &nbsp;&nbsp;(b) 20 : 30 : 40 &nbsp;&nbsp;(c) 1.2 kg : 400 g"),
     "(a) 3 : 5 &nbsp;(b) 2 : 3 : 4 &nbsp;(c) 3 : 1"),
    (p("(a) Divide 80 dollars in the ratio 3 : 7.") +
     p("(b) A club has 36 members. The ratio of boys to girls is 4 : 5. How many girls are in the club, and what fraction of the members are boys?"),
     "(a) 24 dollars and 56 dollars &nbsp;(b) one part = 36 ÷ 9 = 4: 20 girls; boys are 16/36 = <strong>4/9</strong>"),
    (p("(a) A recipe for 4 people needs 200 g of flour. How much flour is needed for 6 people?") +
     p("(b) A map has a scale of 1 cm to 10 km. Two towns are 5 cm apart on the map. What is the actual distance between them?") +
     p("(c) A car travels 120 km in 2 hours at a constant speed. How far does it travel in 5 hours?"),
     "(a) 300 g &nbsp;(b) 50 km &nbsp;(c) 300 km"),
    (p("Orange juice is sold in a 500 ml bottle for 1.35 dollars and in a 2 litre bottle for 4.80 dollars.") +
     p("Which bottle is better value? Show your working."),
     "Per litre: 500 ml bottle 1.35 × 2 = 2.70 dollars; 2 litre bottle 4.80 ÷ 2 = 2.40 dollars. The <strong>2 litre bottle</strong> is better value."),
    (p("Ali and Ben share some money in the ratio 5 : 3. Ali receives 42 dollars more than Ben.") +
     p("(a) Work out the total amount of money.") +
     p("(b) Ali then gives some of his money to Ben so that the ratio of Ali&rsquo;s money to Ben&rsquo;s money becomes 3 : 4. How much does Ali give to Ben?"),
     "(a) 5 − 3 = 2 parts = 42, so one part = 21 and the total is 8 × 21 = <strong>168 dollars</strong> (Ali 105, Ben 63). &nbsp;(b) 168 in the ratio 3 : 4 is 72 : 96, so Ali gives 105 − 72 = <strong>33 dollars</strong>")])

book = bookrefs([{'section': 'Section 1.5 <em>Ratio and proportion</em>: ratio, proportion and map scales', 'pages': '21&ndash;27', 'examples': 'Examples 1&ndash;3 (pages 21&ndash;22) and the examples on pages 23 and 26', 'exercise': 'Exercise 17 (page 22), Exercise 18 (page 23), Exercise 20 (page 26) and Exercise 21 (page 27)'}])
res = resources(book, "C1.11 / E1.11", "15 (Core) and 34 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 12: Rates",
                     "You will use rates such as speed, pay per hour, exchange rates, density and pressure, and solve problems involving average speed.")]
HTML = lesson(N, "Ratio and Proportion", "Topic 1: Number &middot; Lesson 11", parts)
