import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 12
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 12.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.12", name="Rates", page="15 (Core) and 35 (Extended)",
    core=[("Use common measures of rate.",
           "e.g. calculate with: hourly rates of pay; exchange rates between currencies; flow rates; fuel consumption."),
          ("Apply other measures of rate.",
           "e.g. calculate with: pressure; density; population density. Required formulas will be given in the question."),
          ("Solve problems involving average speed.",
           "Knowledge of speed/distance/time formula is required. e.g. A cyclist travels 45 km in 3 hours 45 minutes. What is their average speed? Notation used will be, e.g. m/s (metres per second), g/cm³ (grams per cubic centimetre).")],
    ext=[],
    extra_note="E1.12 has exactly the same wording as C1.12. Travel graphs and speed&ndash;time graphs are in Lesson 26.")],
    p("You need Lesson 6 (the four operations), Lesson 9 (rounding) and Lesson 11 (proportion and the unitary method). You should also know:") +
    ul(["metric units: 1 km = 1000 m, 1 hour = 60 minutes = 3600 seconds, 1 litre = 1000 cm³, 1 m² = 10 000 cm²",
        "how to change minutes to a fraction of an hour, e.g. 45 minutes = 45/60 = 0.75 hours"]))

intro = card(h2("Introduction") +
    p("A <strong>rate</strong> compares two quantities measured in <strong>different units</strong>. A car travelling at 60 km/h covers 60 kilometres for every hour; a tap running at 5 litres per minute delivers 5 litres every minute; a worker paid 12.40 dollars per hour earns 12.40 dollars for every hour worked.") +
    p("The word <strong>per</strong> means &ldquo;for each&rdquo; and the unit of a rate shows the division: km/h is kilometres ÷ hours, g/cm³ is grams ÷ cubic centimetres. Reading the unit tells you how to calculate the rate and how to use it.") +
    p("In this lesson you will use everyday rates (pay, exchange rates, flow rates and fuel consumption), apply density, pressure and population density, and solve problems on average speed."))

s1 = card(h2("1. Common Measures of Rate") +
    p("Every rate works like a unitary ratio: it tells you the amount for <strong>one</strong> unit. Multiply the rate by the number of units to find a total; divide a total by the rate to find the number of units.") +
    table(["Rate", "Meaning", "Typical units"], [
        ["Rate of pay", "money earned per hour worked", "dollars per hour"],
        ["Exchange rate", "amount of one currency for 1 unit of another", "e.g. 1 USD = 0.92 EUR"],
        ["Flow rate", "volume per unit of time", "litres/min, m³/h"],
        ["Fuel consumption", "fuel used per distance, or distance per unit of fuel", "litres per 100 km, km per litre"],
        ["Unit price", "cost per unit of quantity", "dollars per kg"]]) +
    worked(1, p("(a) Maria is paid 12.40 dollars per hour for a basic 37.5-hour week. Overtime is paid at time and a half. One week she works 37.5 hours plus 6 hours of overtime. Work out her total pay for the week.") +
              p("(b) The exchange rate is 1 US dollar (USD) = 0.92 euros (EUR). (i) Change 450 USD into euros. (ii) Change 230 EUR into US dollars."),
           p("(a) Basic pay = 37.5 × 12.40 = 465.00 dollars. Overtime rate = 1.5 × 12.40 = 18.60 dollars per hour, so overtime pay = 6 × 18.60 = 111.60 dollars.") +
           p("Total pay = 465.00 + 111.60 = <strong>576.60 dollars</strong>.") +
           p("(b)(i) 450 × 0.92 = <strong>414 EUR</strong>. &nbsp;(ii) 230 ÷ 0.92 = <strong>250 USD</strong>.") +
           p("Check (b): changing 250 USD back gives 250 × 0.92 = 230 EUR ✓. Multiply when you change <em>from</em> the currency on the &ldquo;1&rdquo; side; divide when you change back.", "color:#4A5568;")) +
    worked(2, p("(a) A tap fills a 10-litre bucket in 2 minutes. Work out the flow rate, then find how long the tap takes to fill a 1200-litre tank. Give your answer in hours.") +
              p("(b) A car uses 6.5 litres of fuel per 100 km. Fuel costs 1.80 dollars per litre. Work out the cost of the fuel for a journey of 340 km."),
           p("(a) Flow rate = 10 ÷ 2 = <strong>5 litres per minute</strong>. Time = 1200 ÷ 5 = 240 minutes = <strong>4 hours</strong>.") +
           p("(b) Fuel used = 340 ÷ 100 × 6.5 = 22.1 litres. Cost = 22.1 × 1.80 = <strong>39.78 dollars</strong>.") +
           p("Check (b): about 3.4 × 6.5 ≈ 22 litres at about 2 dollars is about 44 dollars, so 39.78 is sensible ✓.", "color:#4A5568;")) +
    note("Take care", "Check the units before you use a rate. A flow rate in litres per <strong>minute</strong> cannot be multiplied by a time in <strong>hours</strong> until you change one of them."))

s2 = card(h2("2. Other Measures of Rate: Density, Pressure and Population Density") +
    p("In the exam, the formula for these rates is given in the question, but you must be able to rearrange and use it. Each has the same shape as speed = distance ÷ time, so the same <strong>formula triangle</strong> works for all of them (Figure 12.1): cover the quantity you want, and the other two show whether to multiply or divide.") +
    fig("fig12-1-formula-triangles.png", 1, "Formula triangles for speed, density and pressure, with the three arrangements of each formula.",
        "Three triangles. Speed: D on top, S and T at the bottom; S = D / T, D = S x T, T = D / S. Density: M on top, D and V at the bottom; D = M / V, M = D x V, V = M / D. Pressure: F on top, P and A at the bottom; P = F / A, F = P x A, A = F / P.", 760) +
    table(["Rate", "Formula", "Typical units"], [
        ["Density", "density = mass ÷ volume", "g/cm³, kg/m³"],
        ["Pressure", "pressure = force ÷ area", "N/m² (newtons per square metre)"],
        ["Population density", "population density = population ÷ area", "people per km²"]]) +
    worked(3, p("(a) A block of wood has a mass of 200 g and a volume of 50 cm³. Work out its density.") +
              p("(b) Gold has a density of 19.3 g/cm³. Work out the mass of a gold bar with volume 50 cm³.") +
              p("(c) A crate exerts a force of 600 N on the floor. The area of its base is 0.25 m². Work out the pressure, using pressure = force ÷ area.") +
              p("(d) A city with an area of 100 km² has a population of 2 million. Work out its population density."),
           p("(a) Density = 200 ÷ 50 = <strong>4 g/cm³</strong>.") +
           p("(b) Mass = density × volume = 19.3 × 50 = <strong>965 g</strong>.") +
           p("(c) Pressure = 600 ÷ 0.25 = <strong>2400 N/m²</strong>.") +
           p("(d) 2 000 000 ÷ 100 = <strong>20 000 people per km²</strong>.") +
           p("Check (c): the same 600 N on a smaller area gives a larger pressure; dividing by 0.25 is the same as multiplying by 4 ✓.", "color:#4A5568;")) +
    note("Take care", "Keep units consistent. If a mass is in kg and the density is in g/cm³, change the mass to grams first: 3.2 kg = 3200 g."))

s3 = card(h2("3. Average Speed") +
    formula("speed = distance ÷ time", "distance = speed × time &nbsp;&middot;&nbsp; time = distance ÷ speed") +
    p("This formula is <strong>not</strong> given in the exam, so learn it. For a whole journey with stops or changes of speed, use") +
    formula("average speed = total distance ÷ total time") +
    p("Times in hours and minutes must be changed to hours as a decimal or fraction before you divide: 3 hours 45 minutes = 3 + 45/60 = 3.75 hours. To change between km/h and m/s, use 1 km/h = 1000 m ÷ 3600 s, so <strong>divide by 3.6</strong> to go from km/h to m/s, and <strong>multiply by 3.6</strong> to go back.") +
    worked(4, p("(a) A cyclist travels 45 km in 3 hours 45 minutes. What is their average speed?") +
              p("(b) Change 72 km/h into m/s.") +
              p("(c) A sprinter runs at 9.5 m/s. Change this speed into km/h."),
           p("(a) 3 hours 45 minutes = 3.75 hours. Average speed = 45 ÷ 3.75 = <strong>12 km/h</strong>.") +
           p("(b) 72 km/h = 72 000 m in 3600 s, so 72 000 ÷ 3600 = <strong>20 m/s</strong> (or 72 ÷ 3.6).") +
           p("(c) 9.5 × 3.6 = <strong>34.2 km/h</strong>.") +
           p("Check (a): 12 km/h for 3.75 h gives 12 × 3.75 = 45 km ✓.", "color:#4A5568;")) +
    p("When a journey has stages at different speeds, the average speed is <strong>not</strong> the mean of the speeds, because the car spends longer at the slower speed (Figure 12.2).") +
    fig("fig12-2-two-stage-journey.png", 2, "A journey in two stages drawn to a time scale: the slower stage takes more of the time.",
        "A bar along a time axis. The first part, 60 km at 40 km/h, takes 1.5 hours; the second part, 80 km at 60 km/h, takes 1 hour 20 minutes. The whole journey is 140 km in 2 hours 50 minutes. Average speed = 140 km divided by 2 h 50 min = 49.4 km/h, not (40 + 60) / 2 = 50.", 760) +
    worked(5, p("A car travels 60 km at 40 km/h and then 80 km at 60 km/h. Work out the average speed for the whole journey. Give your answer correct to 1 decimal place."),
           p("Time for stage 1 = 60 ÷ 40 = 1.5 h. Time for stage 2 = 80 ÷ 60 = 1 1/3 h = 1 h 20 min.") +
           p("Total distance = 140 km; total time = 1.5 + 1 1/3 = 2 5/6 h (2 h 50 min).") +
           p("Average speed = 140 ÷ 2 5/6 = 840/17 = 49.411&hellip; = <strong>49.4 km/h</strong>.") +
           p("Check: keep the exact time 17/6 h in the calculator. Rounding it to 2.83 h first gives 49.5 km/h, which is wrong to 1 decimal place.", "color:#4A5568;")) +
    note("Take care", "Do not round times in the middle of a calculation. 1 h 20 min is 1.333&hellip; h, not 1.20 h and not 1.3 h."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A car drives at 40 km/h and then at 60 km/h, so its average speed is (40 + 60) ÷ 2 = 50 km/h.&rdquo;",
     "Average speed is <strong>total distance ÷ total time</strong>. The mean of the speeds is only correct when the car spends equal <em>times</em> at each speed."),
    ("&ldquo;2 hours 30 minutes is 2.30 hours, so 90 km in 2 h 30 min is 90 ÷ 2.3 = 39.1 km/h.&rdquo;",
     "30 minutes is 30/60 = 0.5 hour, so the time is <strong>2.5 hours</strong> and the speed is 90 ÷ 2.5 = <strong>36 km/h</strong>.")])

apps = applications([
    ("Travel and transport", "Drivers and pilots plan journeys with distance = speed × time, and timetables are built from average speeds that include stops."),
    ("Money", "Wages are worked out from hourly rates and overtime; banks and travellers change currencies using exchange rates."),
    ("Science and engineering", "Density tells an engineer whether a material will float; pressure = force ÷ area explains why snowshoes spread weight and knives have thin edges."),
    ("Geography and planning", "Population density (people per km²) helps governments plan schools, hospitals and transport for crowded and empty regions.")])

summ = summary([
    "A rate compares two quantities in different units; &ldquo;per&rdquo; means &ldquo;for each&rdquo; and the unit shows the division (km/h, g/cm³).",
    "Multiply a rate by the number of units to find a total; divide a total by a rate to find the number of units.",
    "Exchange rates: multiply to change from the currency on the &ldquo;1&rdquo; side, divide to change back.",
    "Density = mass ÷ volume; pressure = force ÷ area; population density = population ÷ area. These formulas are given in the question.",
    "Speed = distance ÷ time must be learnt. Average speed = total distance ÷ total time.",
    "Change minutes to hours by dividing by 60; change km/h to m/s by dividing by 3.6.",
    "Keep exact values in the calculator and round only the final answer."])

prac = practice([
    (p("(a) A tap fills a 10-litre bucket in 2 minutes. Work out the flow rate of the tap in litres per minute.") +
     p("(b) 5 kg of apples cost 8 dollars. Work out the cost of 2 kg of these apples.") +
     p("(c) A runner completes a 10 km race in 45 minutes. Work out the runner&rsquo;s average speed in km/h."),
     "(a) 5 litres per minute &nbsp;(b) 1.60 dollars per kg, so 2 kg cost <strong>3.20 dollars</strong> &nbsp;(c) 10 ÷ 0.75 = <strong>13.3 km/h</strong> (13 1/3)"),
    (p("The exchange rate is 1 pound (GBP) = 1.27 US dollars (USD).") +
     p("(a) Change 250 GBP into US dollars.") +
     p("(b) Change 508 USD into pounds."),
     "(a) 250 × 1.27 = <strong>317.50 USD</strong> &nbsp;(b) 508 ÷ 1.27 = <strong>400 GBP</strong>"),
    (p("(a) A metal block has a mass of 3.2 kg. The density of the metal is 8 g/cm³. Work out the volume of the block in cm³. [density = mass ÷ volume]") +
     p("(b) A box has a weight of 480 N. It rests on a face that measures 0.6 m by 0.4 m. Work out the pressure on the floor in N/m². [pressure = force ÷ area]") +
     p("(c) A country has a population of 5.4 million and an area of 120 000 km². Work out its population density."),
     "(a) 3200 ÷ 8 = <strong>400 cm³</strong> &nbsp;(b) area 0.24 m², pressure 480 ÷ 0.24 = <strong>2000 N/m²</strong> &nbsp;(c) 5 400 000 ÷ 120 000 = <strong>45 people per km²</strong>"),
    (p("(a) A train travels at 60 km/h for 2 hours and then at 80 km/h for 3 hours. Work out the average speed for the whole journey.") +
     p("(b) A cyclist travels 20 km in 1 hour and then 30 km in 2 hours. Work out the average speed for the whole journey. Give your answer correct to 1 decimal place."),
     "(a) 120 + 240 = 360 km in 5 h: <strong>72 km/h</strong> &nbsp;(b) 50 km in 3 h: 50 ÷ 3 = <strong>16.7 km/h</strong>"),
    (p("A car travels from town A to town B, a distance of 150 km, at an average speed of 60 km/h. It leaves town A at 08 45.") +
     p("(a) Work out the time the car arrives at town B.") +
     p("(b) The car returns from B to A by the same road at an average speed of 75 km/h. Work out the average speed for the whole return trip, A to B and back to A.") +
     p("(c) Change your answer to part (b) into metres per second. Give your answer correct to 3 significant figures."),
     "(a) 150 ÷ 60 = 2.5 h, so it arrives at <strong>11 15</strong> &nbsp;(b) return time 150 ÷ 75 = 2 h; 300 km ÷ 4.5 h = <strong>66.7 km/h</strong> (66 2/3) &nbsp;(c) 66 2/3 ÷ 3.6 = <strong>18.5 m/s</strong>")])

book = bookrefs([{'section': 'Section 1.7 <em>Speed, distance and time</em>', 'pages': '36&ndash;39', 'examples': 'Examples 1 and 2 (page 36) and the example on page 39', 'exercise': 'Exercise 28 (page 37) and Exercise 29 (page 39)'}])
res = resources(book, "C1.12 / E1.12", "15 (Core) and 35 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 13: Percentages",
                     "You will find percentages of quantities, express one quantity as a percentage of another, work out percentage change, simple and compound interest, and (Extended) reverse percentages.")]
HTML = lesson(N, "Rates", "Topic 1: Number &middot; Lesson 12", parts)
