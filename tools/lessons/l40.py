import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 40
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 40.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.3", name="Scale drawings", page="23 (Core) and 47 (Extended)",
    core=[("Draw and interpret scale drawings.", "A ruler must be used for all straight edges."),
          ("Use and interpret three-figure bearings.", "Bearings are measured clockwise from north (000° to 360°). e.g. find the bearing of A from B if the bearing of B from A is 025°. Includes an understanding of the terms north, east, south and west. e.g. point D is due east of point C.")],
    ext=[],
    extra_note="E4.3 has exactly the same wording as C4.3, so this lesson is the same for Core and Extended candidates.")],
    p("You need Lesson 11 (ratio), Lesson 46 or your own knowledge of metric units (1 km = 1000 m, 1 m = 100 cm) and Lesson 39 (measuring and drawing angles). You should be able to:") +
    ul(["simplify a ratio such as 2 cm : 50 m to the form 1 : n",
        "use angle facts on parallel lines: alternate and co-interior angles (Lesson 43)"]))

intro = card(h2("Introduction") +
    p("A map of Kenya fits on a single page, yet the distance from Nairobi to Mombasa is about 440 km. This works because every length on the map is the real length divided by the same number: the <strong>scale</strong>. Architects&rsquo; plans, model cars and engineering drawings all use the same idea.") +
    p("Directions need just as much care. A pilot cannot say &ldquo;fly a bit to the right&rdquo;; instead she flies on a <strong>bearing</strong>, an angle measured clockwise from north. In this lesson you will use scales to draw and read scale drawings and maps, and use three-figure bearings, including finding the bearing back the other way."))

s1 = card(h2("1. Scales and Scale Drawings") +
    p("A scale can be written in words, &ldquo;1 cm represents 5 m&rdquo;, or as a ratio, <strong>1 : 500</strong>, which has no units: 1 cm on the drawing represents 500 cm in real life.") +
    table(["To find", "Do this", "Example (scale 1 : 500)"], [
        ["Real length", "multiply the drawing length by the scale number", "3 cm × 500 = 1500 cm = 15 m"],
        ["Drawing length", "divide the real length by the scale number", "20 m = 2000 cm; 2000 ÷ 500 = 4 cm"]]) +
    worked(1, p("A rectangular field is 80 m long and 50 m wide. Make a scale drawing using a scale of 1 : 1000. What size is the drawing?"),
           p("Change to cm: 80 m = 8000 cm and 50 m = 5000 cm.") +
           p("Divide by 1000: 8000 ÷ 1000 = 8 cm and 5000 ÷ 1000 = 5 cm.") +
           p("Draw a rectangle <strong>8 cm by 5 cm</strong> with a ruler, and write the scale beside it.") +
           p("Check: 8 cm × 1000 = 8000 cm = 80 m ✓.", "color:#4A5568;")) +
    worked(2, p("A plan of a classroom uses the scale 2 cm represents 1 m. On the plan the room is 15 cm long. (a) How long is the real room? (b) Write the scale as a ratio 1 : n."),
           p("(a) 15 ÷ 2 = 7.5, so the room is <strong>7.5 m</strong> long.") +
           p("(b) 2 cm : 1 m = 2 cm : 100 cm = <strong>1 : 50</strong>.") +
           p("Check: 15 × 50 = 750 cm = 7.5 m ✓.", "color:#4A5568;")) +
    note("Take care", "Before using a ratio scale, put both lengths in the <strong>same unit</strong>. Then convert the answer to a sensible unit (m or km)."))

s2 = card(h2("2. Maps") +
    p("Map scales use big numbers, such as 1 : 50 000. Convert carefully: 100 cm = 1 m and 100 000 cm = 1 km.") +
    worked(3, p("On a map with scale 1 : 50 000, two towns are 5 cm apart. (a) Find the real distance in kilometres. (b) Two other towns are 12 km apart. How far apart are they on the map?"),
           p("(a) 5 × 50 000 = 250 000 cm = 2500 m = <strong>2.5 km</strong>.") +
           p("(b) 12 km = 1 200 000 cm. 1 200 000 ÷ 50 000 = <strong>24 cm</strong>.") +
           p("Check: on this map 1 cm represents 0.5 km, so 24 cm represents 12 km ✓.", "color:#4A5568;")) +
    note("Take care", "A quick way: on a 1 : 50 000 map, 1 cm represents 50 000 cm = 500 m = 0.5 km. Work this out once, then use it."))

s3 = card(h2("3. Three-Figure Bearings") +
    p("A <strong>bearing</strong> gives the direction of one point from another. Three rules:") +
    ul(["measure from <strong>north</strong>,", "turn <strong>clockwise</strong>,", "write <strong>three figures</strong>: 045°, not 45°."]) +
    fig("fig40-1-bearings.png", 1, "Bearings of 045°, 130° and 290°. Each is measured clockwise from the north line.",
        "Three diagrams, each with a north arrow. A blue arrow on a bearing of 045 degrees, a green arrow on 130 degrees, and a red arrow on 290 degrees, with the clockwise angle from north marked in orange.", 700) +
    table(["Direction", "N", "NE", "E", "SE", "S", "SW", "W", "NW"],
          [["Bearing", "000°", "045°", "090°", "135°", "180°", "225°", "270°", "315°"]]) +
    p("&ldquo;The bearing of B <strong>from</strong> A&rdquo; means: stand at <strong>A</strong>, face north, turn clockwise until you face B. Draw the north line at A. &ldquo;D is <strong>due east</strong> of C&rdquo; means the bearing of D from C is exactly 090°.") +
    worked(4, p("To measure the bearing of B from A, describe what you do. What bearing is (a) due south &nbsp;(b) south-west?"),
           p("Draw a north line at A. Put the protractor centre on A with 0° along the north line. Measure the angle clockwise from north to the line AB. If it is more than 180°, measure the anticlockwise angle and subtract it from 360°.") +
           p("(a) <strong>180°</strong> &nbsp;(b) <strong>225°</strong>.") +
           p("Check: SW is halfway between S (180°) and W (270°) ✓.", "color:#4A5568;")) +
    note("Take care", "&ldquo;From&rdquo; tells you where to stand. The bearing of B from A and the bearing of A from B are different."))

s4 = card(h2("4. Back Bearings and Journeys") +
    p("The north lines at A and B are parallel, so the angles at A and B are linked by alternate angles. The bearing of A from B differs from the bearing of B from A by exactly <strong>180°</strong>.") +
    formula("back bearing = bearing ± 180°", "add 180° if the bearing is less than 180°; subtract 180° if it is 180° or more") +
    fig("fig40-2-back-bearing.png", 2, "The bearing of B from A is 060°, so the bearing of A from B is 060° + 180° = 240°.",
        "Points A and B joined by a line, with a north line at each. At A the clockwise angle from north to B is 060 degrees. At B the clockwise angle from north to A is 240 degrees. A dashed south line at B shows the 60 degree alternate angle.", 620) +
    worked(5, p("(a) The bearing of B from A is 025°. Find the bearing of A from B. &nbsp;(b) A plane flies from P to Q on a bearing of 290°. What is the bearing of the return flight?"),
           p("(a) 025° + 180° = <strong>205°</strong>.") +
           p("(b) 290° − 180° = <strong>110°</strong>.") +
           p("Check: each pair differs by 180° and both answers are between 000° and 360° ✓.", "color:#4A5568;")) +
    p("For a journey with two or more legs, draw each leg to scale from a new north line, then measure the direct distance and bearing.") +
    fig("fig40-3-journey.png", 3, "A ship sails 6 km on 070° from P to R, then 4 km on 160° to Q. Measured: PQ = 7.2 cm, so 7.2 km on a bearing of 104°.",
        "Scale drawing, 1 cm to 1 km. From P a blue arrow 6 cm long on a bearing of 070 degrees reaches R. From R a green arrow 4 cm long on 160 degrees reaches Q. A dashed red line from P to Q is labelled 7.2 cm, 7.2 km, bearing 104 degrees. North lines are drawn at P, R and Q.", 640) +
    worked(6, p("A ship sails 6 km from port P on a bearing of 070° to R, then 4 km on a bearing of 160° to Q. Using a scale of 1 cm to 1 km, make a scale drawing and find the distance and bearing of Q from P."),
           p("Draw a north line at P and a line 6 cm long on 070°. At R draw a new north line and a line 4 cm long on 160°. Join P to Q.") +
           p("Measure: PQ = 7.2 cm, so the distance is about <strong>7.2 km</strong>. The angle clockwise from north at P is about <strong>104°</strong>.") +
           p("Check: 160° − 70° = 90°, so the turn at R is a right angle and PQ = √(6² + 4²) = √52 = 7.21 km ✓.", "color:#4A5568;")) +
    note("Take care", "Draw a fresh north line at every point where the direction changes. Using the old north line, or measuring from the previous leg, is the most common error."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A bearing of 45° should be written 45°, and it is measured from east.&rdquo;",
     "Bearings are measured <strong>clockwise from north</strong> and written with <strong>three figures</strong>: 045°."),
    ("&ldquo;If the bearing of B from A is 060°, the bearing of A from B is also 060°.&rdquo;",
     "Going back is the opposite direction: 060° + 180° = <strong>240°</strong>.")])

apps = applications([
    ("Maps and hiking", "Walkers use the map scale to measure distances and a compass bearing to keep direction in fog."),
    ("Aviation and shipping", "Pilots and ship captains plan each leg of a route by distance and three-figure bearing."),
    ("Architecture", "Floor plans at scales such as 1 : 50 or 1 : 100 let builders measure every wall from the drawing."),
    ("Search and rescue", "Bearings from two lookout points fix the position of a ship or a fire where the lines cross.")])

summ = summary([
    "A scale 1 : n means real length = n × drawing length; put both lengths in the same unit.",
    "Real → drawing: divide by n. Drawing → real: multiply by n. Then convert to sensible units.",
    "On a 1 : 50 000 map, 1 cm represents 0.5 km.",
    "Bearings: from north, clockwise, three figures (000° to 360°). N 000°, E 090°, S 180°, W 270°.",
    "The bearing of B from A: stand at A. Back bearing = bearing ± 180°.",
    "For journeys, draw each leg to scale from a new north line, then measure the direct distance and bearing."])

prac = practice([
    (p("A map has a scale of 1 : 25 000. Two villages are 3.6 cm apart on the map. Find the real distance in metres."),
     "3.6 × 25 000 = 90 000 cm = <strong>900 m</strong>"),
    (p("A model car is made to a scale of 1 : 40. The model is 11 cm long.") +
     p("(a) How long is the real car, in metres? &nbsp;(b) The real car is 1.6 m wide. How wide is the model?"),
     "(a) 11 × 40 = 440 cm = <strong>4.4 m</strong> &nbsp;(b) 160 ÷ 40 = <strong>4 cm</strong>"),
    (p("(a) The bearing of A from B is 025°. Find the bearing of B from A.") +
     p("(b) The bearing of C from D is 310°. Find the bearing of D from C."),
     "(a) <strong>205°</strong> &nbsp;(b) 310° − 180° = <strong>130°</strong>"),
    (p("Point D is due east of point C, and point E is south-west of C.") +
     p("(a) Write down the bearing of D from C. &nbsp;(b) Write down the bearing of C from D. &nbsp;(c) Write down the bearing of E from C."),
     "(a) <strong>090°</strong> &nbsp;(b) <strong>270°</strong> &nbsp;(c) <strong>225°</strong>"),
    (p("Town T is 8 km east and 6 km south of town S. A scale drawing uses 1 cm to represent 2 km.") +
     p("(a) How long is ST on the drawing? &nbsp;(b) Find the bearing of T from S, to the nearest degree. &nbsp;(c) Find the bearing of S from T."),
     "(a) ST = √(8² + 6²) = 10 km, so <strong>5 cm</strong> &nbsp;(b) measured about <strong>127°</strong> (the angle south of east is 37°, and 90° + 37° = 127°) &nbsp;(c) 127° + 180° = <strong>307°</strong>")])

book = bookrefs([{'section': 'Section 6.2 <em>Scale drawing</em> (including bearings)', 'pages': '219', 'exercise': 'Section 6.2, Exercise 6 (page 219)'},
                 {'section': 'Section 1.5 <em>Ratio and proportion</em> (map scales)', 'pages': '21&ndash;27'}])
res = resources(book, "C4.3 / E4.3", "23 (Core) and 47 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 41: Similarity",
                     "You will calculate lengths in similar shapes using the scale factor and, for Extended, use the links between the lengths, areas and volumes of similar shapes and solids.")]
HTML = lesson(N, "Scale Drawings", "Topic 4: Geometry &middot; Lesson 40", parts)
