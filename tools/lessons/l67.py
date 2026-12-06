import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 67
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 67.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="9.4", name="Statistical charts and diagrams", page="30 (Core) and 55 (Extended)",
    core=[("Draw and interpret bar charts.", "Includes composite (stacked) and dual (side-by-side) bar charts."),
          ("Draw and interpret pie charts.", ""),
          ("Draw and interpret pictograms.", ""),
          ("Draw and interpret stem-and-leaf diagrams.", "Stem-and-leaf diagrams should have ordered data with a key."),
          ("Draw and interpret simple frequency distributions.", "")],
    ext=[("Same as Core.", "")],
    extra_note="C9.4 and E9.4 have the same wording.")],
    p("You need Lesson 65 (tally tables and frequency) and Lesson 66 (median and range). You should also know:") +
    ul(["that a full turn is 360°", "how to use a protractor to draw an angle"]))

intro = card(h2("Introduction") +
    p("A good chart shows the pattern in data at a glance. In this lesson you will draw and read five kinds of display: <strong>bar charts</strong>, <strong>pie charts</strong>, <strong>pictograms</strong>, <strong>stem-and-leaf diagrams</strong> and <strong>frequency distributions</strong>.") +
    p("Every chart needs a title, labelled axes or a key, and an even scale. Use a ruler for bars and a protractor for pie charts."))

s1 = card(h2("1. Bar Charts") +
    p("Bars are the same width with gaps between them, and the height shows the frequency. A <strong>dual</strong> bar chart puts bars side by side to compare two sets of data; a <strong>composite</strong> bar chart stacks the parts of a total in one bar.") +
    fig("fig67-1-bar-charts.png", 1, "Left: a dual bar chart of the goals scored by two teams in five matches. Right: a composite bar chart of sunny, cloudy and rainy days in June and July.",
        "Left: pairs of bars for matches M1 to M5, Team A in blue (2, 1, 3, 0, 2 goals) and Team B in orange (1, 1, 2, 3, 1). Right: two stacked bars. June: sunny 12, cloudy 10, rainy 8, total 30. July: sunny 18, cloudy 8, rainy 5, total 31.", 760) +
    worked(1, p("Use Figure 67.1 (left). (a) How many goals did each team score in total? (b) How many matches did Team A win?"),
           p("(a) Team A: 2 + 1 + 3 + 0 + 2 = <strong>8</strong>. Team B: 1 + 1 + 2 + 3 + 1 = <strong>8</strong>.") +
           p("(b) A scored more in M1, M3 and M5: <strong>3 wins</strong> (M2 was a draw, B won M4).") +
           p("Check: equal totals, yet A won more matches ✓.", "color:#4A5568;")) +
    worked(2, p("Use Figure 67.1 (right). How many rainy days were there in July, and how many days in June were not sunny?"),
           p("July rainy: the top section runs from 26 to 31, so <strong>5 days</strong>.") +
           p("June not sunny: 30 − 12 = <strong>18 days</strong>.") +
           p("Check: June has 30 days and July 31, matching the bar tops ✓.", "color:#4A5568;")) +
    note("Take care", "In a composite bar, read the <strong>length</strong> of a section (top − bottom), not the value at its top."))

s2 = card(h2("2. Pie Charts") +
    p("A pie chart shows how a whole is shared. The whole circle, 360°, stands for the total frequency.") +
    formula("angle of a sector = frequency ÷ total × 360°") +
    fig("fig67-2-pie-chart.png", 2, "How 60 students travel to school. Each student is 6° of the circle.",
        "A pie chart with sectors Bus 144 degrees, Car 90 degrees, Bike 36 degrees and Walk 90 degrees. Beside it: 60 students, 1 student = 360 ÷ 60 = 6 degrees, and the four calculations 24 × 6 = 144, 15 × 6 = 90, 6 × 6 = 36, 15 × 6 = 90.", 760) +
    worked(3, p("60 students travel to school: bus 24, car 15, bike 6, walk 15. Calculate the sector angles for a pie chart."),
           p("Each student: 360° ÷ 60 = 6°.") +
           p("Bus 24 × 6 = <strong>144°</strong>; car <strong>90°</strong>; bike <strong>36°</strong>; walk <strong>90°</strong> (Figure 67.2).") +
           p("Check: 144 + 90 + 36 + 90 = 360 ✓.", "color:#4A5568;")) +
    worked(4, p("In another pie chart, a sector of 90° represents 15 people. How many people are represented altogether?"),
           p("90° is a quarter of 360°, so the total is 4 × 15 = <strong>60 people</strong>.") +
           p("Check: 15 ÷ 60 × 360 = 90° ✓.", "color:#4A5568;")))

s3 = card(h2("3. Pictograms") +
    p("A pictogram uses a symbol to stand for a number of items. It must have a <strong>key</strong>. Part of a symbol stands for part of that number.") +
    fig("fig67-3-pictogram.png", 3, "Ice creams sold each day. One cone stands for 10 ice creams, half a cone for 5.",
        "A pictogram with rows for Monday to Friday. Monday 2½ cones, Tuesday 3, Wednesday 1½, Thursday 4, Friday 3½. The key shows one cone = 10 ice creams and half a cone = 5.", 640) +
    worked(5, p("Use Figure 67.3. (a) How many ice creams were sold on Wednesday? (b) How many were sold altogether from Monday to Friday?"),
           p("(a) 1½ cones = <strong>15</strong>.") +
           p("(b) 25 + 30 + 15 + 40 + 35 = <strong>145</strong>.") +
           p("Check: 14½ cones × 10 = 145 ✓.", "color:#4A5568;")))

s4 = card(h2("4. Stem-and-Leaf Diagrams and Frequency Distributions") +
    p("A stem-and-leaf diagram keeps every data value. The <strong>stem</strong> is the tens digit and the <strong>leaf</strong> is the units digit. The leaves must be in order, and there must be a <strong>key</strong>.") +
    worked(6, p("Draw a stem-and-leaf diagram for the test scores 72, 85, 68, 91, 75, 82, 78, 88, 90, 70, and find the median and range."),
           table(["Stem", "Leaf"], [["6", "8"], ["7", "0 &nbsp;2 &nbsp;5 &nbsp;8"], ["8", "2 &nbsp;5 &nbsp;8"], ["9", "0 &nbsp;1"]]) +
           p("Key: 7 | 2 means 72.") +
           p("10 values, so the median is halfway between the 5th and 6th: (78 + 82) ÷ 2 = <strong>80</strong>. Range = 91 − 68 = <strong>23</strong>.") +
           p("Check: there are 1 + 4 + 3 + 2 = 10 leaves ✓.", "color:#4A5568;")) +
    p("A <strong>frequency distribution</strong> is a table that groups data into classes. The classes must not overlap.") +
    worked(7, p("Group these masses (kg) into classes 60–64, 65–69, 70–74 and 75–79: 60, 65, 70, 62, 68, 72, 65, 70, 68, 75."),
           table(["Mass (kg)", "60–64", "65–69", "70–74", "75–79"], [["Frequency", "2", "4", "3", "1"]]) +
           p("Check: 2 + 4 + 3 + 1 = 10 ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A pie chart sector for 15 out of 60 is 15°.&rdquo;",
     "Scale to 360°: 15 ÷ 60 × 360 = <strong>90°</strong>."),
    ("&ldquo;A stem-and-leaf diagram doesn&rsquo;t need a key; everyone can see that 7 | 2 means 72.&rdquo;",
     "It could mean 7.2 or 720. A <strong>key</strong> is required, and the leaves must be in order.")])

apps = applications([
    ("News and reports", "Pie charts show budgets and election results as shares of a whole."),
    ("Business", "Dual bar charts compare this year&rsquo;s monthly sales with last year&rsquo;s."),
    ("Science", "Stem-and-leaf diagrams keep every measurement while showing the shape of the data."),
    ("Schools", "Pictograms make simple data easy for younger children to read.")])

summ = summary([
    "Bar charts: equal widths and gaps; dual for side-by-side comparison, composite for parts of a total.",
    "Pie chart angle = frequency ÷ total × 360°; the angles add up to 360°.",
    "Pictograms need a key; parts of a symbol show parts of its value.",
    "Stem-and-leaf diagrams: ordered leaves and a key; read the median and range from them.",
    "Frequency distributions group data into classes that do not overlap."])

prac = practice([
    (p("Fruit sold: apples 40%, oranges 30%, bananas 20%, grapes 10%. Calculate the pie chart angles."), "<strong>144°, 108°, 72°, 36°</strong>"),
    (p("In a pie chart, a sector of 72° represents 18 people. How many people are there altogether?"), "18 × 360 ÷ 72 = <strong>90</strong>"),
    (p("In a pictogram one car symbol represents 4 cars. How many cars do 3½ symbols represent?"), "<strong>14</strong>"),
    (p("A stem-and-leaf diagram (key 1 | 2 = 12) has rows 1 | 2 5 7, 2 | 0 3 3 8, 3 | 1 4. Find the median, mode and range."), "Median (5th value) <strong>23</strong>; mode <strong>23</strong>; range 34 − 12 = <strong>22</strong>"),
    (p("Use Figure 67.1 (right). What fraction of the days in July were sunny?"), "<strong>18/31</strong>")])

book = bookrefs([{'section': 'Section 9.1 <em>Data display</em>', 'pages': '332&ndash;343', 'examples': 'Worked examples on pages 332 and 340', 'exercise': 'Section 9.1, Exercises 1&ndash;4 (pages 333&ndash;341)'}])
res = resources(book, "C9.4/E9.4", "30 (Core) and 55 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 68: Scatter Diagrams",
                     "Next you will plot pairs of data, describe correlation and draw a line of best fit.")]
HTML = lesson(N, "Statistical Charts and Diagrams", "Topic 9: Statistics &middot; Lesson 67", parts)
