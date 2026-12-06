import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 26
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 26.%d" % k, cap, alt, width)
def tm(s): return s.replace(" ", " ")  # keep clock times such as 09 00 on one line

obj = objectives([dict(
    code="2.9", name="Graphs in practical situations", page="18 (Core) and 40 (Extended)",
    core=[("Use and interpret graphs in practical situations including travel graphs and conversion graphs.",
           "e.g. interpret the gradient of a straight-line graph as a rate of change."),
          ("Draw graphs from given data.",
           "e.g. draw a distance–time graph to represent a journey.")],
    ext=[("Apply the idea of rate of change to simple kinematics involving distance–time and speed–time graphs, acceleration and deceleration.",
          "Includes estimation and interpretation of the gradient of a tangent at a point."),
         ("Calculate distance travelled as area under a speed–time graph.",
          "Areas will involve linear sections of the graph only.")],
    extra_note="Statements 1 and 2 are the same for Core and Extended; statements 3 and 4 are Extended only.")],
    p("You need Lesson 12 (rates, and speed = distance ÷ time) and Lesson 15 (time). You should also know:") +
    ul(["how to plot points from a table of values on a pair of axes",
        "how to change minutes to hours, e.g. 45 minutes = 45/60 = 0.75 hours",
        "the area of a triangle (½ × base × height), a rectangle and a trapezium"]))

intro = card(h2("Introduction") +
    p("A graph is a picture of how one quantity changes as another changes. In real life the quantities have units: kilometres and miles, dollars and minutes of phone calls, metres and seconds. Reading such a graph carefully answers practical questions quickly, without any algebra.") +
    p("The most useful single idea is the <strong>gradient</strong> of a straight line: the change up divided by the change across. On a real-life graph the gradient is a <strong>rate of change</strong>, with units such as kilometres per mile, dollars per day or metres per second.") +
    p("In this lesson you will use conversion graphs, draw graphs from data, read and draw distance&ndash;time (travel) graphs, and, for Extended, work with speed&ndash;time graphs: acceleration, deceleration, distance as the area under the graph, and the gradient of a tangent to a curve."))

s1 = card(h2("1. Conversion Graphs and Graphs from Data") +
    p("A <strong>conversion graph</strong> changes a quantity in one unit into another unit, for example miles into kilometres, or dollars into euros. It is usually a straight line through the origin, because 0 miles is 0 kilometres. Read <strong>up</strong> from one axis to the line, then <strong>across</strong> to the other axis (Figure 26.1).") +
    fig("fig26-1-conversion-graph.png", 1, "A conversion graph between miles and kilometres. Its gradient, 1.6, is the conversion factor.",
        "Straight line through the origin and the point (50, 80), with miles on the horizontal axis and kilometres on the vertical axis. An orange dashed line goes up from 25 miles to the line and across to 40 km. A green dashed line goes across from 72 km to the line and down to 45 miles.", 720) +
    p("The <strong>gradient</strong> of a straight line is (change in vertical value) ÷ (change in horizontal value). For Figure 26.1 it is 80 ÷ 50 = 1.6, so 1 mile is about 1.6 km: on a conversion graph the gradient is the <strong>conversion factor</strong>.") +
    worked(1, p("Use the conversion graph in Figure 26.1.") +
              p("(a) Convert 25 miles to kilometres. &nbsp;(b) Convert 72 km to miles. &nbsp;(c) The distance between two cities is 200 miles. Use the graph to find this distance in kilometres."),
           p("(a) Up from 25 miles to the line, then across: <strong>40 km</strong>.") +
           p("(b) Across from 72 km to the line, then down: <strong>45 miles</strong>.") +
           p("(c) 200 miles is off the graph. 200 = 4 × 50 and 50 miles = 80 km, so 200 miles = 4 × 80 = <strong>320 km</strong>.") +
           p("Check: each answer is about 1.6 times the number of miles: 25 × 1.6 = 40 ✓, 45 × 1.6 = 72 ✓.", "color:#4A5568;")) +
    h3("Drawing a graph from given data") +
    p("Data is often given in a table. To draw the graph: choose a sensible <strong>scale</strong> for each axis so that the graph uses most of the grid (for example 2 cm for 10 units); label both axes with their units; plot each point accurately with a small cross; then draw a <strong>ruled straight line</strong> if the points lie on a line, or a <strong>smooth curve</strong> if they do not (for example the height of a plant over several weeks).") +
    p("A conversion graph does not always pass through the origin. Water freezes at 0 °C = 32 °F, so the Celsius&ndash;Fahrenheit graph starts at 32 on the Fahrenheit axis. Where the line meets the vertical axis is the starting value; the gradient is the rate of change.") +
    worked(2, p("The table shows some temperatures in degrees Celsius (°C) and the same temperatures in degrees Fahrenheit (°F).") +
              table(["°C", "°F"], [[c, f] for c, f in zip(["0", "20", "40", "60", "80", "100"], ["32", "68", "104", "140", "176", "212"])]) +
              p("(a) Draw a conversion graph for 0 ≤ °C ≤ 100. &nbsp;(b) Find the gradient and explain what it means. &nbsp;(c) Use your graph to convert 30 °C to °F and 50 °F to °C."),
           p("(a) Horizontal axis °C from 0 to 100 (2 cm to 20 °C); vertical axis °F from 0 to 220 (1 cm to 20 °F). The six points lie on a straight line, so join them with a ruler. The line starts at (0, 32), not at the origin.") +
           p("(b) Gradient = (212 − 32) ÷ (100 − 0) = 180 ÷ 100 = <strong>1.8</strong>. Each rise of 1 °C is a rise of 1.8 °F.") +
           p("(c) Up from 30 °C to the line and across: <strong>86 °F</strong>. Across from 50 °F to the line and down: <strong>10 °C</strong>.") +
           p("Check: °F = 1.8 × °C + 32 gives 1.8 × 30 + 32 = 86 ✓ and 1.8 × 10 + 32 = 50 ✓.", "color:#4A5568;")) +
    note("Take care", "Read the scale before you read the graph: one small square might be 2 units or 5 units, not 1. To convert a value that is off the graph, use a value that is on the graph and multiply, but only when the line passes through the origin (this works for miles and km, but <strong>not</strong> for °C and °F)."))

s2 = card(h2("2. Distance&ndash;Time (Travel) Graphs") +
    p("A <strong>distance&ndash;time graph</strong> shows how far an object is from its starting point as time passes. Time is always on the horizontal axis.") +
    ul(["A <strong>sloping straight line</strong> means steady (constant) speed. A <strong>steeper</strong> line means a <strong>faster</strong> speed.",
        "A <strong>horizontal line</strong> means the object is not moving (at rest).",
        "A line sloping <strong>down</strong> means the object is coming <strong>back</strong> towards the start.",
        "The <strong>gradient</strong> is the speed: speed = distance ÷ time."]) +
    fig("fig26-2-distance-time.png", 2, "A car journey: out at a steady speed, a 30-minute stop, then back to the start more slowly.",
        "Distance-time graph. From 09 00 the line rises steadily to 120 km at 11 00 (labelled 60 km/h), is horizontal at 120 km until 11 30 (labelled stop 30 min), then falls steadily to 0 km at 14 30 (labelled 40 km/h back).", 720) +
    formula("average speed = total distance ÷ total time", "include the time spent stopped in the total time") +
    worked(3, p("Figure 26.2 shows a car journey. The car leaves at " + tm("09 00") + ".") +
              p("(a) Work out the speed of the car between " + tm("09 00") + " and " + tm("11 00") + ".") +
              p("(b) For how long did the car stop? &nbsp;(c) Work out the speed of the car on the return journey.") +
              p("(d) Work out the average speed for the whole journey, from " + tm("09 00") + " to " + tm("14 30") + ". Give your answer correct to 3 significant figures."),
           p("(a) 120 km in 2 hours: 120 ÷ 2 = <strong>60 km/h</strong>.") +
           p("(b) Horizontal from " + tm("11 00") + " to " + tm("11 30") + ": <strong>30 minutes</strong>.") +
           p("(c) 120 km from " + tm("11 30") + " to " + tm("14 30") + ", which is 3 hours: 120 ÷ 3 = <strong>40 km/h</strong>.") +
           p("(d) Total distance = 120 + 120 = 240 km. Total time = 5 hours 30 minutes = 5.5 hours. 240 ÷ 5.5 = 43.636&hellip; = <strong>43.6 km/h</strong>.") +
           p("Check: the return line is less steep than the outward line, so its speed should be smaller ✓. The average is not (60 + 40) ÷ 2 = 50, because the car spent longer at 40 km/h and also stopped.", "color:#4A5568;")) +
    worked(4, p("Mia leaves home at " + tm("10 00") + " and cycles 15 km to a lake at a steady speed of 20 km/h. She stays at the lake for 15 minutes. She then cycles home at a steady speed of 18 km/h.") +
              p("(a) Draw a distance&ndash;time graph to represent her journey. &nbsp;(b) At what time does she arrive home? &nbsp;(c) Work out her average speed for the whole time she was away from home, correct to 3 significant figures."),
           p("(a) Time to the lake = 15 ÷ 20 = 0.75 h = 45 minutes, so she arrives at " + tm("10 45") + ". Plot (" + tm("10 00") + ", 0) and (" + tm("10 45") + ", 15) and join them. Draw a horizontal line at 15 km from " + tm("10 45") + " to " + tm("11 00") + ".") +
           p("(b) Time home = 15 ÷ 18 = 0.8333&hellip; h = 50 minutes. She arrives home at " + tm("11 00") + " + 50 min = <strong>" + tm("11 50") + "</strong>. Join (" + tm("11 00") + ", 15) to (" + tm("11 50") + ", 0).") +
           p("(c) 30 km in 1 hour 50 minutes = 110/60 h: 30 ÷ (110/60) = 16.36&hellip; = <strong>16.4 km/h</strong>.") +
           p("Check: the line home is slightly less steep than the line out, because 18 km/h is slower than 20 km/h ✓.", "color:#4A5568;")) +
    note("Take care", "Change minutes to hours before you divide: 45 minutes is 0.75 h, <strong>not</strong> 0.45 h. On a time axis, check how many minutes one small square represents (often 5, 6 or 10 minutes)."))

s3 = card(h2("3. Speed&ndash;Time Graphs (Extended)") +
    p("A <strong>speed&ndash;time graph</strong> shows how the speed of an object changes. It looks like a distance&ndash;time graph, but the facts it gives are different:") +
    table(["Feature of a speed&ndash;time graph", "Meaning"], [
        ["Line sloping up", "Speeding up: <strong>acceleration</strong>"],
        ["Line sloping down", "Slowing down: <strong>deceleration</strong>"],
        ["Horizontal line", "<strong>Constant speed</strong> (not at rest, unless the line is on the time axis)"],
        ["Gradient", "Acceleration = change in speed ÷ time taken, in m/s²"],
        ["Area under the graph", "<strong>Distance travelled</strong>"]]) +
    fig("fig26-3-speed-time.png", 3, "A train speeds up, travels at a constant speed, then slows down. The area under the graph is the distance travelled.",
        "Speed-time graph shaped like a trapezium: from (0, 0) the line rises to 20 m/s at 40 s, stays at 20 m/s until 100 s, then falls to 0 at 120 s. The area is split into an orange triangle of area 400, a blue rectangle of area 1200 and a green triangle of area 200, total 1800 m.", 720) +
    p("A speed in m/s divided by a time in s gives an acceleration in <strong>metres per second per second</strong>, written m/s². A deceleration is a negative acceleration: a gradient of −1 m/s² is a deceleration of 1 m/s².") +
    worked(5, p("Figure 26.3 shows the speed&ndash;time graph of a train between two stations.") +
              p("(a) Work out the acceleration during the first 40 seconds. &nbsp;(b) Work out the deceleration during the last 20 seconds.") +
              p("(c) Work out the total distance between the stations. &nbsp;(d) Work out the average speed of the train."),
           p("(a) Gradient = 20 ÷ 40 = <strong>0.5 m/s²</strong>.") +
           p("(b) The speed falls by 20 m/s in 20 s: 20 ÷ 20 = <strong>1 m/s²</strong>.") +
           p("(c) Area = ½ × 40 × 20 + 60 × 20 + ½ × 20 × 20 = 400 + 1200 + 200 = <strong>1800 m</strong>. (As one trapezium: ½ × (120 + 60) × 20 = 1800.)") +
           p("(d) 1800 ÷ 120 = <strong>15 m/s</strong>.") +
           p("Check: the average speed is less than the top speed of 20 m/s, as it must be ✓.", "color:#4A5568;")) +
    worked(6, p("A car starts from rest and accelerates uniformly to 12 m/s in 8 seconds. It travels at 12 m/s for T seconds and then decelerates uniformly to rest in 6 seconds. The total distance travelled is 420 m.") +
              p("Sketch the speed&ndash;time graph and find the value of T."),
           p("The graph is a trapezium: up from (0, 0) to (8, 12), across to (8 + T, 12), down to (14 + T, 0).") +
           p("Area = ½ × 8 × 12 + 12T + ½ × 6 × 12 = 48 + 12T + 36 = 84 + 12T.") +
           p("84 + 12T = 420, so 12T = 336 and <strong>T = 28</strong>.") +
           p("Check: 48 + 12 × 28 + 36 = 48 + 336 + 36 = 420 ✓.", "color:#4A5568;")) +
    note("Take care", "Do not confuse the two graphs. On a distance&ndash;time graph a horizontal line means <strong>stopped</strong>; on a speed&ndash;time graph it means <strong>constant speed</strong>. Distance comes from the <strong>area</strong> under a speed&ndash;time graph, never from reading its vertical axis."))

s4 = card(h2("4. The Gradient of a Tangent (Extended)") +
    p("When a graph is <strong>curved</strong>, its gradient keeps changing. To estimate the gradient at one point, draw a <strong>tangent</strong>: a straight line that just touches the curve at that point, with the curve on the same side of it on both sides of the point. Then find the gradient of the tangent using two points on it that are far apart (Figure 26.4).") +
    fig("fig26-4-tangent.png", 4, "A tangent drawn at t = 6 on a curved distance&ndash;time graph. Its gradient estimates the speed at that moment.",
        "Curved distance-time graph rising more and more steeply from (0, 0) to (10, 50). A red tangent touches the curve at (6, 18) and passes through (3, 0) and (10, 42). Orange dashed lines show a run of 7 along the time axis and a rise of 42.", 720) +
    table(["Curved graph", "Gradient of the tangent at a point gives"], [
        ["Distance&ndash;time", "the <strong>speed</strong> at that moment"],
        ["Speed&ndash;time", "the <strong>acceleration</strong> at that moment"],
        ["Any graph of y against x", "the <strong>rate of change</strong> of y at that value of x"]]) +
    worked(7, p("The distance, d metres, travelled by a cyclist t seconds after starting is shown in Figure 26.4.") +
              p("(a) By drawing a tangent, estimate the speed of the cyclist when t = 6. &nbsp;(b) Is the cyclist accelerating or decelerating? Give a reason."),
           p("(a) Draw the tangent at (6, 18). It passes through (3, 0) and (10, 42). Gradient = (42 − 0) ÷ (10 − 3) = 42 ÷ 7 = <strong>6 m/s</strong>.") +
           p("(b) <strong>Accelerating</strong>: the curve gets steeper as t increases, so the speed is increasing.") +
           p("Check: a tangent drawn by eye is an estimate, so an answer close to 6 m/s (for example from 5.5 to 6.5) is accepted. Use a long tangent and points far apart to reduce the error.", "color:#4A5568;")) +
    note("Take care", "The gradient of a tangent is <strong>not</strong> the same as the average speed from the start. Here the average speed for the first 6 seconds is 18 ÷ 6 = 3 m/s, but the speed at t = 6 is about 6 m/s."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A distance&ndash;time graph is a picture of the route: when the line goes up, the car is going uphill.&rdquo;",
     "The graph shows <strong>distance from the start</strong> against time. A line going up means moving away from the start, a horizontal line means stopped, and a line going down means coming back."),
    ("&ldquo;A horizontal line on a speed&ndash;time graph means the object has stopped.&rdquo;",
     "A horizontal line means the speed is <strong>not changing</strong>: constant speed. The object is at rest only when the graph is <strong>on the time axis</strong> (speed 0).")])

apps = applications([
    ("Travel and currency", "Travellers use conversion graphs and exchange-rate charts to change prices between currencies, and pilots and drivers convert between miles, kilometres and nautical miles."),
    ("Transport timetables", "Rail and bus planners draw distance&ndash;time graphs for every train on a line; where two lines cross, the trains pass each other, so crossings must happen at stations or double track."),
    ("Road safety", "The stopping distance of a car is the area under its speed&ndash;time graph while the driver reacts and brakes, which is why speed limits near schools are low."),
    ("Sport science", "Coaches record a sprinter&rsquo;s distance every tenth of a second; the gradient of the curve shows the top speed and how quickly the athlete accelerates out of the blocks.")])

summ = summary([
    "On a real-life straight-line graph, the <strong>gradient</strong> is a rate of change (for example km per mile, dollars per day, metres per second).",
    "Conversion graphs: read up to the line and across. Through the origin, values can be scaled up; not through the origin (°C and °F), they cannot.",
    "To draw a graph from data: choose scales, label axes with units, plot accurately, then rule a straight line or draw a smooth curve.",
    "Distance&ndash;time graph: gradient = speed; horizontal = stopped; sloping down = returning. Average speed = total distance ÷ total time.",
    "Speed&ndash;time graph (Extended): gradient = acceleration (negative gradient = deceleration); horizontal = constant speed; <strong>area = distance travelled</strong>.",
    "On a curved graph (Extended), estimate the gradient at a point by drawing a tangent and finding its gradient."])

prac = practice([
    (p("The cost, C dollars, of hiring a van for d days is shown by a straight-line graph. The line passes through the points (0, 40) and (5, 190).") +
     p("(a) Write down the fixed charge. &nbsp;(b) Work out the gradient of the line and explain what it represents. &nbsp;(c) Work out the cost of hiring the van for 8 days."),
     "(a) <strong>40 dollars</strong> (the value when d = 0) &nbsp;(b) (190 − 40) ÷ 5 = <strong>30</strong>: the cost per day is 30 dollars &nbsp;(c) 40 + 30 × 8 = <strong>280 dollars</strong>"),
    (p("Ahmed leaves home at " + tm("08 00") + " and walks 3 km to the station at a steady speed of 5 km/h. He waits 12 minutes for a train. The train then travels 40 km to the city at a steady speed of 80 km/h.") +
     p("(a) At what time does he arrive at the station? &nbsp;(b) At what time does he arrive in the city?") +
     p("(c) Work out his average speed for the whole journey from home to the city. Give your answer correct to 3 significant figures."),
     "(a) 3 ÷ 5 = 0.6 h = 36 min, so <strong>" + tm("08 36") + "</strong> &nbsp;(b) train leaves " + tm("08 48") + "; 40 ÷ 80 = 0.5 h = 30 min, so <strong>" + tm("09 18") + "</strong> &nbsp;(c) 43 km in 78 min = 1.3 h: 43 ÷ 1.3 = 33.07&hellip; = <strong>33.1 km/h</strong>"),
    (p("A bus starts from rest. It accelerates uniformly to 15 m/s in 10 seconds, travels at 15 m/s for 50 seconds, then decelerates uniformly to rest in 15 seconds.") +
     p("(a) Work out the acceleration. &nbsp;(b) Work out the deceleration. &nbsp;(c) Work out the total distance travelled. &nbsp;(d) Work out the average speed for the whole journey."),
     "(a) 15 ÷ 10 = <strong>1.5 m/s²</strong> &nbsp;(b) 15 ÷ 15 = <strong>1 m/s²</strong> &nbsp;(c) ½ × 10 × 15 + 50 × 15 + ½ × 15 × 15 = 75 + 750 + 112.5 = <strong>937.5 m</strong> &nbsp;(d) 937.5 ÷ 75 = <strong>12.5 m/s</strong>"),
    (p("A car starts from rest and accelerates uniformly to V m/s in 12 seconds. It travels at V m/s for 30 seconds, then decelerates uniformly to rest in 8 seconds. The total distance travelled is 760 m.") +
     p("(a) Find the value of V. &nbsp;(b) Work out the acceleration in the first 12 seconds. Give your answer correct to 3 significant figures."),
     "(a) Area = ½ × 12 × V + 30V + ½ × 8 × V = 6V + 30V + 4V = 40V; 40V = 760, so <strong>V = 19</strong> &nbsp;(b) 19 ÷ 12 = 1.583&hellip; = <strong>1.58 m/s²</strong>"),
    (p("A ball rolls down a slope. The distance, d metres, after t seconds is given by d = 0.4t².") +
     p("(a) Complete a table of values of d for t = 0, 1, 2, 3, 4 and 5, and draw the graph of d against t for 0 ≤ t ≤ 5.") +
     p("(b) By drawing a tangent, estimate the speed of the ball when t = 3. &nbsp;(c) Work out the average speed of the ball for the first 5 seconds."),
     "(a) d = 0, 0.4, 1.6, 3.6, 6.4, 10; draw a smooth curve through the points &nbsp;(b) the tangent at (3, 3.6) has gradient about <strong>2.4 m/s</strong> (answers from 2.2 to 2.6 are reasonable) &nbsp;(c) 10 ÷ 5 = <strong>2 m/s</strong>")])

book = bookrefs([{'section': 'Section 7.5 <em>Interpreting graphs</em>', 'pages': '254', 'exercise': 'Chapter 7 Exercise 11 (page 254)'},
                 {'section': 'Section 7.7 <em>Distance-time graphs</em>', 'pages': '260&ndash;261', 'exercise': 'Chapter 7 Exercise 13 (page 260)'},
                 {'section': 'Section 7.8 <em>Speed-time graphs</em>', 'pages': '262&ndash;265', 'exercise': 'Chapter 7 Exercise 14 (page 263) and Exercise 15 (page 264)'}])
res = resources(book, "C2.9 / E2.9", "18 (Core) and 40 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 27: Graphs of Functions",
                     "You will make tables of values and draw graphs of linear, quadratic, reciprocal, cubic and exponential functions, and use them to solve equations graphically.")]
HTML = lesson(N, "Graphs in Practical Situations", "Topic 2: Algebra and Graphs &middot; Lesson 26", parts)
