import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 54
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 54.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="6.4", name="Trigonometric functions", page="51 (Extended)",
    core=[],
    ext=[("Recognise, sketch and interpret the following graphs for 0° ⩽ x ⩽ 360°: y = sin x; y = cos x; y = tan x.", ""),
         ("Solve trigonometric equations involving sin x, cos x or tan x, for 0° ⩽ x ⩽ 360°.",
          "e.g. solve: sin x = √3/2 for 0° ⩽ x ⩽ 360°; 2 cos x + 1 = 0 for 0° ⩽ x ⩽ 360°.")],
    extra_note="E6.4 is Extended content only. Solutions are only needed in the interval 0° ⩽ x ⩽ 360°.")],
    p("You need Lesson 53 (exact values), Lesson 52 (sin⁻¹, cos⁻¹, tan⁻¹ on a calculator) and Lesson 27 (drawing and reading graphs). You should also know:") +
    ul(["how to rearrange a linear equation such as 2c + 1 = 0", "that a full turn is 360°"]))

intro = card(h2("Introduction") +
    p("In Lessons 52 and 53, sin, cos and tan were ratios in right-angled triangles, so angles stopped at 90°. Defining them on a circle (Lesson 53, Figure 53.2) lets the angle keep turning, all the way to 360° and beyond. The values then repeat in waves.") +
    p("In this lesson you will sketch the graphs of y = sin x, y = cos x and y = tan x for 0° ⩽ x ⩽ 360°, and use their symmetry to find <strong>every</strong> solution of a trigonometric equation in that interval, not just the one your calculator gives."))

s1 = card(h2("1. The Graphs of y = sin x and y = cos x") +
    fig("fig54-1-sin-cos.png", 1, "The graphs of y = sin x and y = cos x for 0° ⩽ x ⩽ 360°.",
        "Two graphs for x from 0 to 360 degrees. Left: y equals sin x starts at 0, rises to 1 at 90 degrees, crosses 0 at 180, falls to minus 1 at 270 and returns to 0 at 360. Right: y equals cos x starts at 1, crosses 0 at 90, reaches minus 1 at 180, crosses 0 at 270 and returns to 1 at 360.", 760) +
    table(["Feature", "y = sin x", "y = cos x"],
          [["Value at 0°", "0", "1"], ["Maximum", "1 at 90°", "1 at 0° and 360°"], ["Minimum", "−1 at 270°", "−1 at 180°"],
           ["Zeros", "0°, 180°, 360°", "90°, 270°"], ["Symmetry used for equations", "sin(180° − x) = sin x", "cos(360° − x) = cos x"]]) +
    p("Both graphs repeat every 360° and stay between −1 and 1. So an equation like sin x = 1.5 has <strong>no solutions</strong>.") +
    worked(1, p("Use the graphs to write down (a) the values of x for which sin x = 0, (b) the maximum value of y = 3 cos x and where it occurs."),
           p("(a) x = <strong>0°, 180°, 360°</strong>.") +
           p("(b) cos x is largest (1) at 0° and 360°, so 3 cos x has a maximum of <strong>3</strong> at <strong>x = 0° and 360°</strong>.") +
           p("Check: multiplying by 3 stretches the graph vertically; it does not move the peaks sideways ✓.", "color:#4A5568;")))

s2 = card(h2("2. The Graph of y = tan x") +
    fig("fig54-2-tan.png", 2, "The graph of y = tan x for 0° ⩽ x ⩽ 360°. The dashed lines x = 90° and x = 270° are asymptotes.",
        "The graph of y equals tan x for x from 0 to 360 degrees. It passes through the origin and through the point (45 degrees, 1), rising steeply towards the dashed red vertical line x equals 90 degrees. It appears again from very negative values after 90, passes through zero at 180, rises towards the dashed line x equals 270, and repeats, reaching 0 at 360. Note: it repeats every 180 degrees.", 720) +
    ul(["tan x is not defined at 90° and 270°: the graph has <strong>asymptotes</strong> there (vertical lines it gets closer and closer to but never meets).",
        "It repeats every <strong>180°</strong>, so tan(x + 180°) = tan x.",
        "Unlike sin and cos, it can take any value, so tan x = 20 has solutions."]) +
    note("Take care", "When you sketch y = tan x, draw the asymptotes as dashed lines and do not join the branches across them."))

s3 = card(h2("3. Solving sin x = k and cos x = k") +
    p("Your calculator gives one answer (the <strong>principal value</strong>). Use the symmetry of the graph for the other answer in 0° ⩽ x ⩽ 360°, then add or subtract 360° if needed.") +
    formula("sin x = k: x = p and 180° − p &nbsp;&nbsp;&nbsp; cos x = k: x = p and 360° − p", "p is the calculator value, sin⁻¹k or cos⁻¹k.") +
    fig("fig54-3-solving.png", 3, "Left: sin x = √3/2 at 60° and 120°. Right: cos x = −1/2 at 120° and 240°.",
        "Left: the graph of y equals sin x with a dashed horizontal line at root 3 over 2; it meets the curve at x equals 60 and 120 degrees. Right: the graph of y equals cos x with a dashed horizontal line at minus one half; it meets the curve at x equals 120 and 240 degrees.", 760) +
    worked(2, p("Solve for 0° ⩽ x ⩽ 360°: (a) sin x = √3/2, (b) 2 cos x + 1 = 0."),
           p("(a) p = sin⁻¹(√3/2) = 60°. Other solution 180° − 60° = 120°. <strong>x = 60° or 120°</strong>.") +
           p("(b) cos x = −1/2, so p = cos⁻¹(−1/2) = 120°. Other solution 360° − 120° = 240°. <strong>x = 120° or 240°</strong>.") +
           p("Check: both pairs match the crossing points in Figure 54.3 ✓.", "color:#4A5568;")) +
    worked(3, p("Solve for 0° ⩽ x ⩽ 360°, giving answers to 1 d.p.: (a) sin x = 2/3, (b) sin x = −0.4."),
           p("(a) p = sin⁻¹(2/3) = 41.8°; 180° − 41.8° = 138.2°. <strong>x = 41.8° or 138.2°</strong>.") +
           p("(b) p = sin⁻¹(−0.4) = −23.6°, which is outside the interval. Add 360°: 336.4°. The other solution is 180° − (−23.6°) = 203.6°. <strong>x = 203.6° or 336.4°</strong>.") +
           p("Check (b): sin is negative between 180° and 360°, where both answers lie ✓.", "color:#4A5568;")))

s4 = card(h2("4. Solving tan x = k") +
    formula("tan x = k: x = p and p + 180°") +
    worked(4, p("Solve for 0° ⩽ x ⩽ 360°: (a) tan x = 2, to 1 d.p., (b) tan x = −√3."),
           p("(a) p = tan⁻¹2 = 63.4°; p + 180° = 243.4°. <strong>x = 63.4° or 243.4°</strong>.") +
           p("(b) p = tan⁻¹(−√3) = −60°, outside the interval. Add 180° and 360°: <strong>x = 120° or 300°</strong>.") +
           p("Check (b): tan 120° = −√3 on a calculator ✓.", "color:#4A5568;")) +
    note("Take care", "Always rearrange first so that sin x, cos x or tan x is on its own: 3 sin x − 1 = 0 gives sin x = 1/3. Then check every answer is between 0° and 360°."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The calculator answer is the only solution.&rdquo;",
     "sin x = k and cos x = k usually have <strong>two</strong> solutions in 0° to 360°; tan x = k always has two. Use the graph to find the second one."),
    ("&ldquo;For cos x = k, the second answer is 180° − p.&rdquo;",
     "That rule is for <strong>sin</strong>. The cos graph is symmetric about 180°, so the second answer is <strong>360° − p</strong>.")])

apps = applications([
    ("Waves and sound", "Sound and light travel as waves shaped like y = sin x; their height and spacing set loudness and pitch."),
    ("Tides", "The height of the tide rises and falls roughly like a sine curve during each day."),
    ("Electricity", "Mains electricity is alternating current: its voltage follows a sine wave many times a second."),
    ("Seasons and daylight", "The hours of daylight over a year follow a cosine-shaped curve.")])

summ = summary([
    "y = sin x and y = cos x repeat every 360° and lie between −1 and 1.",
    "y = tan x repeats every 180° and has asymptotes at 90° and 270°.",
    "sin x = k: x = p and 180° − p. cos x = k: x = p and 360° − p. tan x = k: x = p and p + 180°.",
    "If p is negative, add 360° (or 180° for tan) to bring it into 0° to 360°.",
    "Rearrange first; check each answer lies in the interval and fits the graph."])

prac = practice([
    (p("Sketch the graph of y = 2 sin x for 0° ⩽ x ⩽ 360°. State its maximum and minimum points."),
     "Same shape as y = sin x but from −2 to 2: maximum <strong>(90°, 2)</strong>, minimum <strong>(270°, −2)</strong>"),
    (p("Solve the equation tan x = −√3 for 0° ⩽ x ⩽ 360°."),
     "<strong>x = 120° or 300°</strong>"),
    (p("Solve cos x = 1/√2 for 0° ⩽ x ⩽ 360°."),
     "p = 45°: <strong>x = 45° or 315°</strong>"),
    (p("Solve the equation 3 sin x − 1 = 0 for 0° ⩽ x ⩽ 360°, giving answers to 1 d.p."),
     "sin x = 1/3: <strong>x = 19.5° or 160.5°</strong>"),
    (p("Solve 10 cos x = 3 for 0° ⩽ x ⩽ 360°, giving answers to 1 d.p."),
     "cos x = 0.3: <strong>x = 72.5° or 287.5°</strong>")])

book = bookrefs([{'section': 'Section 6.4 <em>Sine, cosine and tangent for any angle</em>', 'pages': '222&ndash;224', 'examples': '', 'exercise': 'Section 6.4, Exercise 8 (page 224)'}])
res = resources(book, "E6.4", "51 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 55: Non-right-angled Triangles",
                     "(Extended) You will use the sine rule, the cosine rule and area = ½ab sin C in triangles without a right angle, including obtuse angles and the ambiguous case.")]
HTML = lesson(N, "Trigonometric Functions", "Topic 6: Trigonometry &middot; Lesson 54", parts)
