import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 68
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 68.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="9.5", name="Scatter diagrams", page="31 (Core) and 56 (Extended)",
    core=[("Draw and interpret scatter diagrams.", "Plotted points should be clearly marked, for example as small crosses (×)."),
          ("Understand what is meant by positive, negative and zero correlation.", ""),
          ("Draw by eye, interpret and use a straight line of best fit.", "A line of best fit should be a single ruled line drawn by inspection; should extend across the full data set; does not need to coincide exactly with any of the points, but there should be a roughly even distribution of points either side of the line over its entire length.")],
    ext=[("Same as Core.", "")],
    extra_note="C9.5 and E9.5 have the same wording.")],
    p("You need Lesson 31 (plotting coordinates) and Lesson 33 (gradient of a straight line). You should also know:") +
    ul(["how to choose a sensible scale for an axis", "how to read a value from a graph using a ruler"]))

intro = card(h2("Introduction") +
    p("Do students who revise for longer score higher marks? Does a car lose value as it gets older? A <strong>scatter diagram</strong> answers questions like these. Each person or object gives a <strong>pair</strong> of values, plotted as one point.") +
    p("In this lesson you will describe the pattern (the <strong>correlation</strong>), draw a <strong>line of best fit</strong>, and use it to make estimates."))

s1 = card(h2("1. Drawing a Scatter Diagram") +
    ul(["Put one variable on each axis, with a label and units.",
        "Choose even scales that use most of the grid. An axis need not start at 0.",
        "Plot each pair as a small cross (×)."]) +
    table(["Hours of revision", "1", "2", "3", "3.5", "4", "5", "5.5", "6", "7", "8", "9"],
          [["Test score", "32", "40", "41", "50", "52", "55", "62", "60", "70", "74", "79"]]) +
    p("Figure 68.2 below shows this data plotted with a line of best fit."))

s2 = card(h2("2. Correlation") +
    fig("fig68-1-correlation.png", 1, "The three types of correlation.",
        "Three scatter diagrams of crosses. Positive correlation: the crosses rise from bottom left to top right. Negative correlation: they fall from top left to bottom right. Zero correlation: they are scattered with no pattern.", 760) +
    table(["Correlation", "Pattern", "Meaning", "Example"],
          [["Positive", "Points go up from left to right", "As one variable increases, the other tends to increase", "Height and arm span"],
           ["Negative", "Points go down from left to right", "As one variable increases, the other tends to decrease", "Age of a car and its value"],
           ["Zero", "No pattern", "No relationship", "Shoe size and test score"]]) +
    worked(1, p("Describe the correlation in the revision data, and explain what it means."),
           p("The points rise from left to right: <strong>positive correlation</strong>.") +
           p("<strong>Students who revised for longer tended to get higher scores.</strong>") +
           p("Check: say &ldquo;tended to&rdquo;; the student with 6 hours scored less than the one with 5.5 hours ✓.", "color:#4A5568;")) +
    note("Take care", "Correlation does not prove that one thing <strong>causes</strong> the other (Lesson 65). Write the meaning in the context of the question."))

s3 = card(h2("3. The Line of Best Fit") +
    fig("fig68-2-line-of-best-fit.png", 2, "Test score against hours of revision, with a line of best fit. The red dashed lines read off an estimate for 6.5 hours.",
        "A scatter diagram of 11 crosses rising from (1, 32) to (9, 79). An orange ruled line of best fit runs across all the data, with crosses on both sides. A green dot marks the mean point at about (4.9, 56). Red dashed lines go up from 6.5 hours to the line and across to a score of 65.", 760) +
    ul(["Use a ruler and draw <strong>one straight line</strong> by eye.",
        "It should run across the <strong>whole</strong> data set.",
        "Have roughly the same number of points above and below it, all along its length.",
        "It does not have to pass through any point, or through the origin.",
        "Tip: the line can pass through the <strong>mean point</strong> (mean of x, mean of y), here about (4.9, 56)."]) +
    worked(2, p("Use the line of best fit in Figure 68.2 to estimate the score of a student who revised for 6.5 hours."),
           p("Go up from 6.5 on the x-axis to the line, then across to the y-axis.") +
           p("Estimated score ≈ <strong>65</strong>.") +
           p("Check: 65 lies between the scores for 6 hours (60) and 7 hours (70) ✓.", "color:#4A5568;")) +
    worked(3, p("Estimate how many hours a student revised if they scored 45."),
           p("Go across from 45 to the line, then down to the x-axis.") +
           p("Estimate ≈ <strong>3 hours</strong>.") +
           p("Check: the student with 3 hours scored 41 and the one with 3.5 hours scored 50 ✓.", "color:#4A5568;")))

s4 = card(h2("4. How Reliable Is an Estimate?") +
    ul(["An estimate <strong>inside</strong> the range of the data (interpolation) is usually reliable, especially if the correlation is strong.",
        "An estimate <strong>outside</strong> the range (extrapolation) is unreliable: the pattern may not continue.",
        "With weak or zero correlation, a line of best fit is not useful."]) +
    worked(4, p("Use the line of best fit to &ldquo;predict&rdquo; the score of a student who revises for 20 hours. Comment on your answer."),
           p("Extending the line gives about 5.9 × 20 + 27 ≈ 145.") +
           p("The test is out of 100, so this is <strong>impossible</strong>. 20 hours is far outside the data (1 to 9 hours), so the line should not be used there.") +
           p("Check: the largest score in the data is 79 ✓.", "color:#4A5568;")) +
    worked(5, p("State the type of correlation you would expect between (a) outside temperature and ice-cream sales, (b) the age of a car and its value, (c) a person&rsquo;s shoe size and their test score."),
           p("(a) <strong>Positive</strong>. (b) <strong>Negative</strong>. (c) <strong>Zero</strong>.") +
           p("Check: each answer describes how the second variable changes as the first increases ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The line of best fit should join the first point to the last point.&rdquo;",
     "It is a ruled line that follows the <strong>trend of all the points</strong>, with points on both sides. It need not pass through any point."),
    ("&ldquo;A strong correlation proves that one thing causes the other.&rdquo;",
     "Correlation shows a <strong>relationship</strong>, not a cause. Both variables may depend on something else, such as the weather.")])

apps = applications([
    ("Medicine", "Researchers look for correlation between lifestyle factors and health measures."),
    ("Economics", "Price and demand usually show negative correlation; a line of best fit helps forecast sales."),
    ("Sport science", "Training time and performance are compared on scatter diagrams."),
    ("Environment", "Temperature and carbon dioxide levels over time are studied with scatter diagrams.")])

summ = summary([
    "A scatter diagram plots pairs of values as crosses.",
    "Positive correlation: both increase together; negative: one increases as the other decreases; zero: no pattern.",
    "Describe correlation in the context of the question; it does not prove cause.",
    "Line of best fit: one ruled line, across all the data, points evenly on both sides.",
    "Estimates inside the data range are reliable; outside the range they are not."])

prac = practice([
    (p("What type of correlation would you expect between people&rsquo;s height and their arm span?"), "<strong>Positive</strong>"),
    (p("What type of correlation would you expect between outside temperature and the cost of heating a home?"), "<strong>Negative</strong>"),
    (p("Use Figure 68.2 to estimate the score of a student who revised for 2.5 hours."), "About <strong>42</strong> (accept 40 to 44)"),
    (p("Why should Figure 68.2 not be used to estimate the score of a student who revised for 15 hours?"), "15 hours is <strong>outside the range of the data</strong> (1 to 9 hours)"),
    (p("Mia says a line of best fit must go through the origin. Is she right?"), "<strong>No</strong>: it follows the trend of the points and need not pass through (0, 0)")])

book = bookrefs([{'section': 'Section 9.3 <em>Scatter graphs</em>', 'pages': '349&ndash;353', 'examples': '', 'exercise': 'Section 9.3, Exercise 7 (page 352)'}])
res = resources(book, "C9.5/E9.5", "31 (Core) and 56 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 69: Cumulative Frequency Diagrams",
                     "Next (Extended) you will draw cumulative frequency curves and box-and-whisker plots, and read off the median and quartiles.")]
HTML = lesson(N, "Scatter Diagrams", "Topic 9: Statistics &middot; Lesson 68", parts)
