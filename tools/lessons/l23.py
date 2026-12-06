import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 23
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 23.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.6", name="Inequalities", page="18 (Core) and 39 (Extended)",
    core=[("Represent and interpret inequalities, including on a number line.",
           "When representing and interpreting inequalities on a number line: open circles should be used to represent strict inequalities (&lt;, &gt;); closed circles should be used to represent inclusive inequalities (≤, ≥). e.g. −3 ≤ x &lt; 1.")],
    ext=[("Construct, solve and interpret linear inequalities.",
          "Examples include: 3x &lt; 2x + 4; −3 ≤ 3x − 2 &lt; 7."),
         ("Represent and interpret linear inequalities in two variables graphically.",
          "The following conventions should be used: broken lines should be used to represent strict inequalities (&lt;, &gt;); solid lines should be used to represent inclusive inequalities (≤, ≥); shading should be used to represent unwanted regions (unless otherwise directed in the question). e.g. x &lt; 1, y ≥ 1."),
         ("List inequalities that define a given region.",
          "Linear programming problems are not included.")],
    extra_note="Statement 1 is the same for Core and Extended; statements 2&ndash;4 are Extended only.")],
    p("You need Lesson 5 (the symbols &lt;, &gt;, ≤, ≥ and number lines) and Lesson 22 (solving linear equations). You should also know:") +
    ul(["how to plot points (x, y) on a coordinate grid",
        "that every point on the line x = 1 has x-coordinate 1, and every point on the line y = 2 has y-coordinate 2 (straight-line graphs are developed in Lessons 32 and 35)"]))

intro = card(h2("Introduction") +
    p("An equation such as 2x + 1 = 7 has one answer, x = 3. Many real conditions are not exact: a lift can carry <strong>at most</strong> 630 kg, a film is for viewers aged <strong>at least</strong> 15, a bolt must be <strong>between</strong> 9.95 mm and 10.05 mm wide. Each of these is an <strong>inequality</strong>, and its answer is a whole range of values.") +
    p("You can show a range of values on a <strong>number line</strong> for one variable, or as a <strong>region</strong> of a graph for two variables. Exam questions use exact conventions for both: open or closed circles on a number line, and broken or solid lines with the unwanted region shaded on a graph.") +
    p("In this lesson you will represent and interpret inequalities on a number line, solve linear inequalities (Extended), and draw and describe regions on a graph that satisfy several inequalities at once (Extended)."))

s1 = card(h2("1. Representing and Interpreting Inequalities") +
    p("An inequality compares two values or expressions. Read it from left to right; the wide, open end of the symbol faces the larger side.") +
    table(["Symbol", "Meaning", "Example", "On a number line"], [
        ["&gt;", "greater than", "x &gt; 3: any value greater than 3, but not 3 itself", "open circle"],
        ["&lt;", "less than", "x &lt; 5", "open circle"],
        ["≥", "greater than or equal to", "w ≥ 0: 0 or any value greater than 0", "closed (filled) circle"],
        ["≤", "less than or equal to", "y ≤ −2: −2 or any value less than −2", "closed (filled) circle"]]) +
    p("A <strong>double inequality</strong> such as −1 &lt; z &lt; 5 means z is greater than −1 <strong>and</strong> less than 5: z lies between −1 and 5, but cannot equal either. Put a circle at each end and join them. An inequality with <strong>or</strong>, such as p &lt; 2 or p &gt; 5, has two separate pieces (Figure 23.1).") +
    fig("fig23-1-number-lines.png", 1, "Five inequalities on number lines. An open circle means the end value is not included; a filled circle means it is included.",
        "Five number lines from -6 to 7. x greater than 3: open circle at 3, arrow to the right. y less than or equal to -2: filled circle at -2, arrow to the left. -1 less than z less than 5: open circles at -1 and 5 joined by a line. -3 less than or equal to x less than 1: filled circle at -3, open circle at 1, joined. p less than 2 or p greater than 5: open circle at 2 with an arrow to the left, and open circle at 5 with an arrow to the right.", 760) +
    worked(1, p("(a) Describe how to show −5 &lt; m ≤ 3 on a number line.") +
              p("(b) A number line has a filled circle at 3 and an arrow going to the left. Write down the inequality it shows, using x.") +
              p("(c) A number line has open circles at −1 and 2, joined by a line. Write down the inequality it shows, using y.") +
              p("(d) n is an integer and −2 &lt; n ≤ 3. List the possible values of n."),
           p("(a) An <strong>open</strong> circle at −5 (−5 is not included), a <strong>filled</strong> circle at 3 (3 is included), and a line joining them.") +
           p("(b) Filled circle: 3 is included; arrow to the left: smaller values. <strong>x ≤ 3</strong>.") +
           p("(c) Both ends open: <strong>−1 &lt; y &lt; 2</strong>.") +
           p("(d) −2 is not included but 3 is: <strong>−1, 0, 1, 2, 3</strong>.") +
           p("Check (d): the list starts at the integer just above −2 and ends at 3 itself, because of ≤ ✓.", "color:#4A5568;")) +
    worked(2, p("(a) Describe in words the values of p that satisfy −1 &lt; p ≤ 2.") +
              p("(b) Write each statement as an inequality. (i) The height, h metres, of a rider must be at least 1.2 m. (ii) The age, a years, of a child is under 12. (iii) The mass, m kg, in a lift must not be more than 630 kg.") +
              p("(c) State the range of values that satisfy m &lt; 5 or m ≥ 10."),
           p("(a) p is greater than −1 and less than or equal to 2: any value between −1 and 2, including 2 but not −1.") +
           p("(b) (i) &ldquo;at least&rdquo; includes 1.2: <strong>h ≥ 1.2</strong>. (ii) &ldquo;under&rdquo; excludes 12: <strong>a &lt; 12</strong>. (iii) &ldquo;not more than&rdquo; includes 630: <strong>m ≤ 630</strong>.") +
           p("(c) Any value less than 5, or any value from 10 upwards (10 included). Values from 5 up to, but not including, 10 do <strong>not</strong> satisfy it.")) +
    note("Take care", "The inequality 2 &gt; x says the same as x &lt; 2: turn it round so the letter comes first before you draw it. An &ldquo;or&rdquo; inequality such as p &lt; 2 or p &gt; 5 can never be written as a single double inequality: 5 &lt; p &lt; 2 is impossible."))

s2 = card(h2("2. Solving Linear Inequalities") +
    p("Extended candidates must solve inequalities. Solve them like equations: you may add or subtract the same amount on both sides, and multiply or divide both sides by the same <strong>positive</strong> number.") +
    formula("Multiplying or dividing both sides by a negative number reverses the inequality sign",
            "2 &lt; 5, but multiplying by −1 gives −2 &gt; −5 (on a number line −2 is to the right of −5).") +
    p("You can often avoid dividing by a negative number by collecting the letter terms on the side where they stay positive.") +
    worked(3, p("Solve these inequalities.") +
              p("(a) 3x &lt; 2x + 4 &nbsp;&nbsp; (b) 5x − 3 ≥ 2x + 9 &nbsp;&nbsp; (c) 7 − 2x &gt; 1 &nbsp;&nbsp; (d) (x + 2)/3 ≤ x − 4"),
           p("(a) Subtract 2x from both sides: <strong>x &lt; 4</strong>.") +
           p("(b) Subtract 2x: 3x − 3 ≥ 9. Add 3: 3x ≥ 12. Divide by 3: <strong>x ≥ 4</strong>.") +
           p("(c) Subtract 7: −2x &gt; −6. Divide by −2 and <strong>reverse</strong> the sign: <strong>x &lt; 3</strong>. (Or add 2x first: 7 &gt; 1 + 2x, so 6 &gt; 2x, so 3 &gt; x.)") +
           p("(d) Multiply both sides by 3: x + 2 ≤ 3x − 12. Subtract x and add 12: 14 ≤ 2x, so 7 ≤ x, that is <strong>x ≥ 7</strong>.") +
           p("Check (c): try x = 0, which is less than 3: 7 − 0 = 7 &gt; 1 ✓. Try x = 4: 7 − 8 = −1, not greater than 1 ✓.", "color:#4A5568;")) +
    worked(4, p("(a) Solve −3 ≤ 3x − 2 &lt; 7.") +
              p("(b) List the integer values of x that satisfy −3 ≤ 3x − 2 &lt; 7."),
           p("(a) Do the same to all three parts. Add 2: −1 ≤ 3x &lt; 9. Divide by 3: <strong>−1/3 ≤ x &lt; 3</strong>.") +
           p("(b) Integers from −1/3 up to, but not including, 3: <strong>0, 1, 2</strong>.") +
           p("Check: x = 2 gives 3 × 2 − 2 = 4, and −3 ≤ 4 &lt; 7 ✓; x = 3 gives 7, which is not less than 7, so 3 is excluded ✓.", "color:#4A5568;")) +
    worked(5, p("A rectangle has sides of length x cm and (x + 4) cm. The perimeter is at most 40 cm, and x is greater than 3.") +
              p("(a) Write down an inequality in x for the perimeter and solve it.") +
              p("(b) Write the possible values of x as a single inequality.") +
              p("(c) x is an integer. Find the largest possible area of the rectangle."),
           p("(a) Perimeter = 2(x + x + 4) = 4x + 8, so <strong>4x + 8 ≤ 40</strong>. Subtract 8: 4x ≤ 32, so <strong>x ≤ 8</strong>.") +
           p("(b) <strong>3 &lt; x ≤ 8</strong>.") +
           p("(c) The area x(x + 4) is largest when x is largest, x = 8: 8 × 12 = <strong>96 cm²</strong>.") +
           p("Check: x = 8 gives a perimeter of 2(8 + 12) = 40 cm, which is allowed because the perimeter is <strong>at most</strong> 40 ✓.", "color:#4A5568;")) +
    note("Take care", "The answer to an inequality is an inequality: write x &lt; 4, not x = 4. If you divide by a negative number, reverse the sign at that step; then check your answer by substituting one value inside your range and one outside it."))

s3 = card(h2("3. Inequalities and Regions on a Graph") +
    p("Extended candidates must show inequalities in two variables, x and y, on a graph. The line x = 1 divides the grid into two <strong>regions</strong>: on one side x &lt; 1 and on the other x &gt; 1. Cambridge uses three conventions:") +
    ul(["a <strong>broken</strong> (dashed) line for a strict inequality, &lt; or &gt;: points on the line are not included",
        "a <strong>solid</strong> line for an inclusive inequality, ≤ or ≥: points on the line are included",
        "<strong>shade the unwanted region</strong>, unless the question tells you otherwise, so the region you want is left clear"]) +
    fig("fig23-2-single-regions.png", 2, "x &lt; 1 uses a broken line at x = 1; y ≥ 1 uses a solid line at y = 1. In each case the unwanted region is shaded.",
        "Two coordinate grids from -3 to 4. Left: a broken vertical line x = 1; the region to the right of it is shaded and labelled unwanted; the region to the left is labelled wanted. Right: a solid horizontal line y = 1; the region below it is shaded and labelled unwanted; the region above is labelled wanted.", 760) +
    p("For a sloping line such as x + y = 6, plot two points on it (for example (0, 6) and (6, 0)) and join them. To decide which side you want, use a <strong>test point</strong> not on the line, usually the origin (0, 0): substitute it into the inequality. If the result is true, the origin's side is the wanted side; if false, shade the origin's side.") +
    worked(6, p("Show, by shading the unwanted regions, the region that satisfies all three inequalities x ≥ 1, y &gt; 2 and x + y ≤ 6. List the points with integer coordinates in the region."),
           p("Draw x = 1 <strong>solid</strong> (≥) and shade the side where x &lt; 1.") +
           p("Draw y = 2 <strong>broken</strong> (&gt;) and shade the side where y &lt; 2.") +
           p("Draw x + y = 6 <strong>solid</strong> (≤) through (0, 6) and (6, 0). Test (0, 0): 0 + 0 = 0 ≤ 6 is true, so the origin's side is wanted; shade the other side.") +
           p("The unshaded triangle is the required region (Figure 23.3). Points on x = 1 and on x + y = 6 count, but points on y = 2 do not. The integer points are <strong>(1, 3), (1, 4), (1, 5), (2, 3), (2, 4) and (3, 3)</strong>.") +
           p("Check: (3, 3) gives 3 + 3 = 6 ≤ 6 ✓; (2, 2) is not included because y = 2 is not greater than 2 ✓.", "color:#4A5568;")) +
    fig("fig23-3-region-drawn.png", 3, "The region x ≥ 1, y &gt; 2, x + y ≤ 6 is the unshaded triangle. The dots are the six points with integer coordinates in the region.",
        "Coordinate grid from 0 to 7. Solid line x = 1, broken line y = 2 and solid line x + y = 6 through (0, 6) and (6, 0). Everything outside the triangle with corners (1, 2), (4, 2) and (1, 5) is shaded. Dots mark (1, 3), (1, 4), (1, 5), (2, 3), (2, 4) and (3, 3).", 560) +
    p("To <strong>list the inequalities</strong> that define a given region, work line by line: find the equation of each boundary line, decide which side of the line the region is on (use a point inside the region), and use ≤ or ≥ for a solid line and &lt; or &gt; for a broken line.") +
    fig("fig23-4-region-find.png", 4, "Region R is the unshaded triangle. Find the three inequalities that define it.",
        "Coordinate grid from 0 to 7 with three lines: a solid horizontal line through (0, 1); a broken line through the origin, (1, 1) and (3, 3); and a solid line through (0, 6), (3, 3) and (6, 0). The unshaded triangle R has corners (1, 1), (5, 1) and (3, 3); everything else is shaded.", 560) +
    worked(7, p("Write down the three inequalities that define the region R in Figure 23.4."),
           p("<strong>Horizontal line:</strong> every point has y = 1, so the line is y = 1. R is above it and the line is solid: <strong>y ≥ 1</strong>.") +
           p("<strong>Broken line</strong> through (0, 0), (1, 1) and (3, 3): each point has y equal to x, so it is y = x. Test the point (3, 2), which is inside R: 2 &lt; 3, so y is less than x. Broken line: <strong>y &lt; x</strong>.") +
           p("<strong>Sloping solid line</strong> through (0, 6) and (6, 0): the coordinates of each point add up to 6, so it is x + y = 6. For (3, 2): 3 + 2 = 5, less than 6. Solid line: <strong>x + y ≤ 6</strong>.") +
           p("Check: the corners of R are where the lines cross, (1, 1), (5, 1) and (3, 3), and the test point (3, 2) satisfies all three inequalities ✓.", "color:#4A5568;")) +
    note("Take care", "Read the question to see which region to shade: the convention is to shade what you do <strong>not</strong> want, but some questions say &ldquo;shade the region required&rdquo;. Always check whether each line should be broken or solid, and label the region R if asked."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;−2x &lt; 6, so dividing by −2 gives x &lt; −3.&rdquo;",
     "Dividing by a negative number <strong>reverses</strong> the sign: −2x &lt; 6 gives <strong>x &gt; −3</strong>. Check with x = 0: −2 × 0 = 0 &lt; 6 is true, and 0 &gt; −3 ✓."),
    ("&ldquo;On a graph you shade the region you want, and every line is drawn solid.&rdquo;",
     "Unless the question says otherwise, shade the <strong>unwanted</strong> region and leave the required region clear. Use a <strong>broken</strong> line for &lt; or &gt; and a <strong>solid</strong> line for ≤ or ≥.")])

apps = applications([
    ("Safety limits", "Lifts, bridges and rides state limits such as mass ≤ 630 kg or height ≥ 1.2 m; engineers check that every allowed value is safe."),
    ("Budgeting", "If tickets cost 7 dollars and you must keep 15 dollars from 60 dollars, then 7n + 15 ≤ 60 tells you the most tickets you can buy."),
    ("Manufacturing", "A part is accepted only if its size is within a tolerance, such as 9.95 ≤ d &lt; 10.05 mm, a double inequality."),
    ("Planning with two quantities", "A school plans x minibuses and y cars for a trip; conditions such as x + y ≤ 6 and y &lt; x describe a region of possible choices on a graph.")])

summ = summary([
    "&gt; and &lt; are strict (end value not included); ≥ and ≤ are inclusive (end value included).",
    "Number lines: <strong>open circle</strong> for &lt; or &gt;, <strong>filled circle</strong> for ≤ or ≥; join the circles for a double inequality.",
    "Solve a linear inequality like an equation, but <strong>reverse the sign</strong> when you multiply or divide by a negative number.",
    "For a double inequality such as −3 ≤ 3x − 2 &lt; 7, do the same to all three parts.",
    "On a graph: <strong>broken line</strong> for &lt; or &gt;, <strong>solid line</strong> for ≤ or ≥, and shade the <strong>unwanted</strong> region.",
    "Use a test point such as (0, 0) to decide which side of a line is wanted; to describe a region, find each boundary line and the side the region is on."])

prac = practice([
    (p("A number line has an open circle at −2 and a filled circle at 4, joined by a line.") +
     p("(a) Write down the inequality shown, using x.") +
     p("(b) List the integers that satisfy this inequality."),
     "(a) <strong>−2 &lt; x ≤ 4</strong> &nbsp;(b) <strong>−1, 0, 1, 2, 3, 4</strong>"),
    (p("Solve these inequalities.") +
     p("(a) 4x − 7 &gt; 2x + 5 &nbsp;&nbsp; (b) 5 − 3x ≤ 17"),
     "(a) 2x &gt; 12, so <strong>x &gt; 6</strong> &nbsp;(b) −3x ≤ 12; divide by −3 and reverse: <strong>x ≥ −4</strong>"),
    (p("Tickets cost 7 dollars each. Sam has 60 dollars and must keep 15 dollars for his bus fare. He buys n tickets.") +
     p("(a) Write down an inequality in n.") +
     p("(b) Solve your inequality and find the greatest number of tickets Sam can buy."),
     "(a) <strong>7n + 15 ≤ 60</strong> &nbsp;(b) 7n ≤ 45, n ≤ 6.43 (to 3 s.f.), so the greatest number is <strong>6 tickets</strong>"),
    (p("(a) Solve −5 &lt; 2x + 3 ≤ 11.") +
     p("(b) Write down the smallest integer that satisfies −5 &lt; 2x + 3 ≤ 11.") +
     p("(c) Describe how to show your answer to part (a) on a number line."),
     "(a) −8 &lt; 2x ≤ 8, so <strong>−4 &lt; x ≤ 4</strong> &nbsp;(b) <strong>−3</strong> &nbsp;(c) an open circle at −4, a filled circle at 4, and a line joining them"),
    (p("The region R satisfies the inequalities y ≥ 2, y ≤ x and x + y &lt; 10.") +
     p("(a) Write down the equations of the three boundary lines, and state which of them should be drawn as a broken line.") +
     p("(b) Find the coordinates of the three points where the boundary lines meet.") +
     p("(c) List the points with integer coordinates in R that lie on the line y = 4."),
     "(a) y = 2, y = x and x + y = 10; <strong>x + y = 10</strong> is broken (strict &lt;) &nbsp;(b) <strong>(2, 2), (8, 2) and (5, 5)</strong> (the last two are on the broken line, so they are not in R) &nbsp;(c) y = 4 needs x ≥ 4 and x + 4 &lt; 10, so x &lt; 6: <strong>(4, 4) and (5, 4)</strong>")])

book = bookrefs([{'section': 'Section 5.5 <em>Inequalities</em>: inequality symbols, number lines, solving inequalities and regions on a graph', 'pages': '193&ndash;197', 'examples': 'Examples on pages 194 and 197', 'exercise': 'Chapter 5 Exercise 15 (page 194), Exercise 16 (page 195) and Exercise 17 (page 197)'}])
res = resources(book, "C2.6 / E2.6", "18 (Core) and 39 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 24: Sequences",
                     "You will continue number patterns, use term-to-term rules, and find and use the nth term of linear, quadratic, cubic and exponential sequences.")]
HTML = lesson(N, "Inequalities", "Topic 2: Algebra and Graphs &middot; Lesson 23", parts)
