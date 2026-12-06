import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 69
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 69.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="9.6", name="Cumulative frequency diagrams", page="56 (Extended)",
    core=[],
    ext=[("Draw and interpret cumulative frequency tables and diagrams.", "Plotted points on a cumulative frequency diagram should be clearly marked, for example as small crosses (×), and be joined with a smooth curve."),
         ("Estimate and interpret the median, percentiles, quartiles and interquartile range from cumulative frequency diagrams.", "")],
    extra_note="C9.6 is Extended content only.")],
    p("You need Lesson 66 (median, quartiles and interquartile range) and Lesson 65 (grouped frequency tables). You should also know:") +
    ul(["the meaning of a class such as 10 &lt; t ≤ 20", "how to plot points and read values from a graph"]))

intro = card(h2("Introduction") +
    p("With a large set of grouped data you cannot list every value, so you cannot count to the middle one. A <strong>cumulative frequency diagram</strong> solves this: it shows how many values are <strong>up to</strong> each point, and from it you can estimate the median, quartiles and percentiles.") +
    p("&ldquo;Cumulative&rdquo; means &ldquo;running total&rdquo;."))

s1 = card(h2("1. Cumulative Frequency Tables") +
    p("Add each frequency to the total so far. The last cumulative frequency equals the total number of values.") +
    worked(1, p("40 students did a puzzle. Complete the cumulative frequency column."),
           table(["Time t (minutes)", "Frequency", "Cumulative frequency"],
                 [["0 &lt; t ≤ 10", "5", "5"], ["10 &lt; t ≤ 20", "8", "5 + 8 = 13"], ["20 &lt; t ≤ 30", "12", "13 + 12 = 25"], ["30 &lt; t ≤ 40", "9", "25 + 9 = 34"], ["40 &lt; t ≤ 50", "6", "34 + 6 = 40"]]) +
           p("Check: the last cumulative frequency, 40, equals the number of students ✓.", "color:#4A5568;")))

s2 = card(h2("2. Drawing the Diagram") +
    ul(["Plot each cumulative frequency against the <strong>upper class boundary</strong>: (10, 5), (20, 13), (30, 25), (40, 34), (50, 40).",
        "Start at the lowest boundary with cumulative frequency 0: (0, 0).",
        "Mark points with small crosses and join them with a <strong>smooth curve</strong>."]) +
    fig("fig69-1-cumulative-frequency.png", 1, "The cumulative frequency curve for the 40 puzzle times, with the median and quartiles read off.",
        "A smooth S-shaped curve through crosses at (0, 0), (10, 5), (20, 13), (30, 25), (40, 34) and (50, 40). Dashed lines go across from cumulative frequencies 10, 20 and 30 to the curve and down to the time axis at about 17, 26 and 35 minutes.", 760) +
    note("Take care", "Plot at the <strong>end</strong> of each class (10, 20, 30, ...), not the midpoint. The value 13 means 13 students took 20 minutes or less."))

s3 = card(h2("3. Median, Quartiles and IQR") +
    p("For n values on a cumulative frequency diagram, go across from these heights to the curve, then down:") +
    formula("median at ½n &nbsp;&nbsp; lower quartile at ¼n &nbsp;&nbsp; upper quartile at ¾n") +
    worked(2, p("Use Figure 69.1 to estimate the median, the quartiles and the interquartile range of the puzzle times."),
           p("n = 40. Median: across from 20, down to <strong>26 minutes</strong>.") +
           p("Lower quartile: from 10, <strong>17 minutes</strong>. Upper quartile: from 30, <strong>35 minutes</strong>.") +
           p("IQR = 35 − 17 = <strong>18 minutes</strong>.") +
           p("Check: the median lies between the quartiles, in the class 20 &lt; t ≤ 30, which contains the 14th to 25th values ✓.", "color:#4A5568;")) +
    worked(3, p("Another group of 40 had a median of 22 minutes and an IQR of 10 minutes. Compare the two groups."),
           p("The other group was <strong>faster on average</strong> (median 22 &lt; 26).") +
           p("Its times were <strong>more consistent</strong> (IQR 10 &lt; 18).") +
           p("Check: one comment on an average and one on spread, both in context ✓.", "color:#4A5568;")))

s4 = card(h2("4. Percentiles and Reading Values") +
    fig("fig69-2-reading-values.png", 2, "Reading the number of students who took up to 35 minutes, and the 90th percentile.",
        "The same curve. An orange dashed line goes up from 35 minutes to the curve and across to a cumulative frequency of 30. A red dashed line goes across from 36 to the curve and down to about 43 minutes.", 760) +
    p("The <strong>p</strong>th percentile is the value below which p% of the data lies. Go across from p% of n.") +
    worked(4, p("How many students took more than 35 minutes?"),
           p("Up from 35 to the curve and across: about 30 students took 35 minutes or less.") +
           p("More than 35 minutes: 40 − 30 = <strong>10 students</strong>.") +
           p("Check: subtract from the total, because the curve counts values &ldquo;up to&rdquo; ✓.", "color:#4A5568;")) +
    worked(5, p("Estimate the 90th percentile and explain what it means."),
           p("90% of 40 = 36. Across from 36 and down: about <strong>43 minutes</strong>.") +
           p("<strong>90% of the students finished within about 43 minutes.</strong>") +
           p("Check: 43 lies in the last class, 40 &lt; t ≤ 50, which holds the 35th to 40th values ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Plot each cumulative frequency at the midpoint of its class.&rdquo;",
     "Plot at the <strong>upper class boundary</strong>: by the end of the class, that many values have been counted."),
    ("&ldquo;Reading up from 35 gives the number who took more than 35 minutes.&rdquo;",
     "The curve gives the number who took <strong>35 minutes or less</strong>. Subtract it from the total for &ldquo;more than&rdquo;.")])

apps = applications([
    ("Child health", "Growth charts show percentiles of height and mass for each age."),
    ("Exams", "Grade boundaries are often set using percentiles of the marks."),
    ("Business", "Companies compare the quartiles of delivery times or salaries."),
    ("Environment", "The 90th percentile of rainfall or river levels is used to plan flood defences.")])

summ = summary([
    "Cumulative frequency is a running total; the last value is n.",
    "Plot at upper class boundaries, start at zero, join with a smooth curve.",
    "Median at ½n, Q₁ at ¼n, Q₃ at ¾n; IQR = Q₃ − Q₁.",
    "The pth percentile is at p% of n.",
    "For &ldquo;more than&rdquo;, subtract the reading from the total."])

prac = practice([
    (p("Frequencies are 3, 7, 12, 6, 2. Write the cumulative frequencies."), "<strong>3, 10, 22, 28, 30</strong>"),
    (p("A cumulative frequency diagram shows 120 values. At which cumulative frequencies do you read the median, lower quartile and upper quartile?"), "<strong>60, 30 and 90</strong>"),
    (p("Use the table in Section 1. How many students took 20 minutes or less?"), "<strong>13</strong>"),
    (p("Use Figure 69.1. How many students took more than 40 minutes?"), "40 − 34 = <strong>6</strong>"),
    (p("Use Figure 69.1 to estimate the 80th percentile of the times."), "80% of 40 = 32; about <strong>37 minutes</strong>")])

book = bookrefs([{'section': 'Section 9.5 <em>Cumulative frequency</em>', 'pages': '356&ndash;359', 'examples': 'Worked example on page 356', 'exercise': 'Section 9.5, Exercise 9 (page 357)'}])
res = resources(book, "E9.6", "56 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 70: Histograms",
                     "Next (Extended) you will draw and read histograms with unequal class widths, using frequency density.")]
HTML = lesson(N, "Cumulative Frequency Diagrams", "Topic 9: Statistics &middot; Lesson 69", parts)
