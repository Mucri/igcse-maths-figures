import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 46
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 46.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="5.1", name="Units of measure", page="25 (Core) and 49 (Extended)",
    core=[("Use metric units of mass, length, area, volume and capacity in practical situations and convert quantities into larger or smaller units.",
           "Units include: mm, cm, m, km; mm², cm², m², km²; mm³, cm³, m³; ml, l; g, kg. Conversion between units includes: between different units of area, e.g. cm² ↔ m²; between units of volume and capacity, e.g. m³ ↔ litres.")],
    ext=[("Same as Core.", "")],
    extra_note="C5.1 and E5.1 have the same wording.")],
    p("You need Lesson 6 (multiplying and dividing by 10, 100 and 1000) and Lesson 8 (standard form, for very large or small answers). You should also know:") +
    ul(["the area of a rectangle (length × width) and the volume of a cuboid (length × width × height)"]))

intro = card(h2("Introduction") +
    p("A builder orders sand in cubic metres, a nurse measures medicine in millilitres, and a farmer measures land in square metres or hectares. The metric system makes conversion easy because every step is a power of 10.") +
    p("In this lesson you will convert units of length, mass and capacity, and then the units of <strong>area</strong> and <strong>volume</strong>, where most mistakes happen. You will also link volume to capacity: 1 cm³ holds 1 ml."))

s1 = card(h2("1. Length, Mass and Capacity") +
    fig("fig46-1-conversion-ladders.png", 1, "To change to a smaller unit, multiply; to change to a larger unit, divide.",
        "Three conversion ladders. Length: km times 1000 gives m, m times 100 gives cm, cm times 10 gives mm, with divide arrows going back. Mass: kg times 1000 gives g. Capacity: litres times 1000 gives ml. A note says big unit to small unit multiply, small unit to big unit divide.", 720) +
    table(["Quantity", "Conversions"],
          [["Length", "1 cm = 10 mm, 1 m = 100 cm, 1 km = 1000 m"],
           ["Mass", "1 kg = 1000 g"],
           ["Capacity", "1 l = 1000 ml"]]) +
    worked(1, p("Convert (a) 2.5 km to metres, (b) 3.2 kg to grams, (c) 2.5 litres to millilitres, (d) 45 mm to metres."),
           p("(a) 2.5 × 1000 = <strong>2500 m</strong>. &nbsp;(b) 3.2 × 1000 = <strong>3200 g</strong>. &nbsp;(c) 2.5 × 1000 = <strong>2500 ml</strong>.") +
           p("(d) 45 mm ÷ 10 = 4.5 cm, then 4.5 ÷ 100 = <strong>0.045 m</strong> (or 45 ÷ 1000 directly).") +
           p("Check: a smaller unit always gives a bigger number ✓.", "color:#4A5568;")) +
    note("Take care", "Change all quantities to the <strong>same unit</strong> before you add, subtract or compare them."))

s2 = card(h2("2. Units of Area") +
    p("A square of side 1 cm is also a square of side 10 mm, so its area is 10 × 10 = 100 mm². The length factor is <strong>squared</strong>.") +
    fig("fig46-2-area-volume.png", 2, "Left: 1 cm² = 100 mm². Right: a 10 cm cube has volume 1000 cm³, which is 1 litre.",
        "Left: a square of side 1 cm divided into a 10 by 10 grid of 1 mm squares, so 1 square centimetre equals 100 square millimetres. Right: a cube with edges of 10 cm; its volume is 1000 cubic centimetres, which equals 1 litre; a small orange cube in the corner is 1 cubic centimetre, which equals 1 millilitre.", 720) +
    table(["Length", "Area"],
          [["1 cm = 10 mm", "1 cm² = 10² = 100 mm²"],
           ["1 m = 100 cm", "1 m² = 100² = 10 000 cm²"],
           ["1 km = 1000 m", "1 km² = 1000² = 1 000 000 m²"]]) +
    worked(2, p("(a) Convert 3 m² to cm². (b) Convert 4500 mm² to cm². (c) A field is 80 m long and 50 m wide. Find its area in m² and in km²."),
           p("(a) 3 × 10 000 = <strong>30 000 cm²</strong>. &nbsp;(b) 4500 ÷ 100 = <strong>45 cm²</strong>.") +
           p("(c) 80 × 50 = <strong>4000 m²</strong>; 4000 ÷ 1 000 000 = <strong>0.004 km²</strong>.") +
           p("Check (a): a 1 m × 3 m rectangle is 100 cm × 300 cm = 30 000 cm² ✓.", "color:#4A5568;")) +
    note("Take care", "1 m² is <strong>not</strong> 100 cm². Square the length factor: 100 × 100 = 10 000."))

s3 = card(h2("3. Units of Volume") +
    p("For volume the length factor is <strong>cubed</strong>.") +
    table(["Length", "Volume"],
          [["1 cm = 10 mm", "1 cm³ = 10³ = 1000 mm³"],
           ["1 m = 100 cm", "1 m³ = 100³ = 1 000 000 cm³"]]) +
    worked(3, p("(a) Convert 5000 cm³ to m³. (b) Convert 2.4 cm³ to mm³. (c) A cube has sides of 5 cm. Find its volume in cm³ and in mm³."),
           p("(a) 5000 ÷ 1 000 000 = <strong>0.005 m³</strong>. &nbsp;(b) 2.4 × 1000 = <strong>2400 mm³</strong>.") +
           p("(c) 5 × 5 × 5 = <strong>125 cm³</strong> = 125 × 1000 = <strong>125 000 mm³</strong>.") +
           p("Check (c): sides 50 mm give 50³ = 125 000 mm³ ✓.", "color:#4A5568;")) +
    note("Take care", "If you are unsure, convert the <strong>lengths</strong> first and then work out the area or volume in the new unit."))

s4 = card(h2("4. Volume and Capacity") +
    p("Capacity is the amount a container holds. The link between the two systems is:") +
    formula("1 cm³ = 1 ml &nbsp;&nbsp;&nbsp; 1000 cm³ = 1 litre &nbsp;&nbsp;&nbsp; 1 m³ = 1000 litres") +
    worked(4, p("(a) A container has a volume of 0.2 m³. Find its capacity in litres. (b) A water tank holds 500 litres. Find its volume in m³."),
           p("(a) 0.2 m³ = 0.2 × 1 000 000 = 200 000 cm³ = 200 000 ml = <strong>200 litres</strong>.") +
           p("(b) 500 ÷ 1000 = <strong>0.5 m³</strong>.") +
           p("Check: 1 m³ = 1000 litres, so 0.2 m³ = 200 litres ✓.", "color:#4A5568;")) +
    worked(5, p("A fish tank is a cuboid 60 cm long, 30 cm wide and 40 cm high. How many litres of water does it hold when full?"),
           p("Volume = 60 × 30 × 40 = 72 000 cm³.") +
           p("Capacity = 72 000 ml = 72 000 ÷ 1000 = <strong>72 litres</strong>.") +
           p("Check: 0.6 m × 0.3 m × 0.4 m = 0.072 m³ = 72 litres ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;1 m² = 100 cm², because 1 m = 100 cm.&rdquo;",
     "A square metre is 100 cm by 100 cm, so 1 m² = <strong>10 000 cm²</strong>. Square the factor for area and cube it for volume."),
    ("&ldquo;To change to a smaller unit, divide.&rdquo;",
     "There are <strong>more</strong> of a small unit, so you <strong>multiply</strong>: 3 kg = 3000 g.")])

apps = applications([
    ("Building", "Concrete and sand are ordered in m³, while plans are drawn in mm; builders convert between them all the time."),
    ("Medicine", "Doses are measured in ml and mg; a mistake by a factor of 1000 can be dangerous."),
    ("Farming and land", "Land area is given in m², hectares (10 000 m²) or km²."),
    ("Cooking and shopping", "Recipes and labels use g, kg, ml and l; comparing value often needs a unit conversion.")])

summ = summary([
    "Length: 1 cm = 10 mm, 1 m = 100 cm, 1 km = 1000 m. Mass: 1 kg = 1000 g. Capacity: 1 l = 1000 ml.",
    "Big unit → small unit: multiply. Small unit → big unit: divide.",
    "Area: square the length factor (1 m² = 10 000 cm²). Volume: cube it (1 m³ = 1 000 000 cm³).",
    "1 cm³ = 1 ml; 1000 cm³ = 1 litre; 1 m³ = 1000 litres.",
    "Change everything to the same unit before calculating."])

prac = practice([
    (p("A rectangular field is 80 m long and 50 m wide. Find its area in square metres and in square centimetres."),
     "<strong>4000 m²</strong> = 4000 × 10 000 = <strong>40 000 000 cm²</strong> (4 × 10⁷ cm²)"),
    (p("A water tank has a capacity of 500 litres. Find its volume in cubic metres."),
     "500 ÷ 1000 = <strong>0.5 m³</strong>"),
    (p("A box of chocolates weighs 250 g. Find the mass of 6 boxes in kilograms."),
     "6 × 250 = 1500 g = <strong>1.5 kg</strong>"),
    (p("A cube has sides of length 5 cm. Find its volume in cubic centimetres and its capacity in litres."),
     "<strong>125 cm³</strong> = 125 ml = <strong>0.125 litres</strong>"),
    (p("Convert (a) 0.35 m² to cm², (b) 7200 mm³ to cm³, (c) 1.8 m³ to litres."),
     "(a) <strong>3500 cm²</strong> &nbsp;(b) <strong>7.2 cm³</strong> &nbsp;(c) <strong>1800 litres</strong>")])

book = bookrefs([{'section': 'Chapter 3 <em>Mensuration</em> (opening page; units are used throughout Sections 3.1&ndash;3.5)', 'pages': '103', 'examples': '', 'exercise': 'Section 3.5 <em>Volume</em>, Exercise 7 (page 118) for practice with cm³, m³ and litres'}])
res = resources(book, "C5.1 / E5.1", "25 (Core) and 49 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 47: Area and Perimeter",
                     "You will calculate the perimeter and area of rectangles, triangles, parallelograms and trapeziums, and work backwards from an area to a missing length.")]
HTML = lesson(N, "Units of Measure", "Topic 5: Mensuration &middot; Lesson 46", parts)
