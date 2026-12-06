import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 70
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 70.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="9.7", name="Histograms", page="56 (Extended)",
    core=[],
    ext=[("Draw and interpret histograms.", "On histograms, the vertical axis is labelled &lsquo;Frequency density&rsquo;."),
         ("Calculate with frequency density.", "Frequency density is defined as frequency density = frequency ÷ class width.")],
    extra_note="C9.7 is Extended content only.")],
    p("You need Lesson 67 (bar charts and frequency distributions) and Lesson 66 (modal class). You should also know:") +
    ul(["how to find the width of a class such as 20 &lt; t ≤ 40 (40 − 20 = 20)", "that the area of a rectangle is width × height"]))

intro = card(h2("Introduction") +
    p("A <strong>histogram</strong> looks like a bar chart, but it is used for <strong>continuous</strong> grouped data, the bars touch, and the classes can have <strong>different widths</strong>.") +
    p("If you drew a wide class with its frequency as the height, it would look far too important. So in a histogram the <strong>area</strong> of each bar shows the frequency, and the height is the <strong>frequency density</strong>."))

s1 = card(h2("1. Frequency Density") +
    formula("frequency density = frequency ÷ class width", "So frequency = frequency density × class width = the area of the bar.") +
    worked(1, p("The table shows how long 62 students spent on homework. Calculate the frequency densities."),
           table(["Time t (minutes)", "Frequency", "Class width", "Frequency density"],
                 [["0 &lt; t ≤ 10", "8", "10", "0.8"], ["10 &lt; t ≤ 20", "14", "10", "1.4"], ["20 &lt; t ≤ 40", "22", "20", "1.1"], ["40 &lt; t ≤ 60", "12", "20", "0.6"], ["60 &lt; t ≤ 90", "6", "30", "0.2"]]) +
           p("Check: 0.8 × 10 + 1.4 × 10 + 1.1 × 20 + 0.6 × 20 + 0.2 × 30 = 8 + 14 + 22 + 12 + 6 = 62 ✓.", "color:#4A5568;")))

s2 = card(h2("2. Drawing a Histogram") +
    ul(["Horizontal axis: a continuous scale for the data, with the class boundaries.",
        "Vertical axis: labelled <strong>Frequency density</strong>.",
        "Draw each bar from one class boundary to the next, with height equal to the frequency density. No gaps."]) +
    fig("fig70-1-histogram.png", 1, "A histogram of the homework times. The class 20 &lt; t ≤ 40 has the largest frequency (22), but the class 10 &lt; t ≤ 20 is the tallest bar.",
        "A histogram with touching bars: 0 to 10 at height 0.8 (f = 8), 10 to 20 at 1.4 (f = 14), 20 to 40 at 1.1 (f = 22), 40 to 60 at 0.6 (f = 12), and 60 to 90 at 0.2 (f = 6). The vertical axis is labelled frequency density.", 760) +
    worked(2, p("Which is the modal class of the homework times?"),
           p("The modal class has the highest <strong>frequency density</strong>: <strong>10 &lt; t ≤ 20</strong>.") +
           p("Check: 20 &lt; t ≤ 40 has more students (22), but they are spread over twice the width; per minute, 10 &lt; t ≤ 20 is the most crowded ✓.", "color:#4A5568;")) +
    note("Take care", "With unequal widths, the tallest bar is not always the class with the most data. Compare areas for frequencies, heights for density."))

s3 = card(h2("3. Reading Frequencies From a Histogram") +
    fig("fig70-2-reading-histogram.png", 2, "A histogram of the masses of some apples. The red dashed box marks the masses from 25 g to 40 g.",
        "A histogram with bars 0 to 20 at frequency density 0.5, 20 to 30 at 2.4, 30 to 35 at 3.6, 35 to 50 at 1.2 and 50 to 80 at 0.3. A red dashed rectangle covers the masses from 25 to 40 grams.", 760) +
    worked(3, p("Use Figure 70.2 to find the frequency of each class and the total number of apples."),
           p("0–20: 0.5 × 20 = 10. 20–30: 2.4 × 10 = 24. 30–35: 3.6 × 5 = 18. 35–50: 1.2 × 15 = 18. 50–80: 0.3 × 30 = 9.") +
           p("Total = <strong>79 apples</strong>.") +
           p("Check: each frequency is a whole number, as it must be ✓.", "color:#4A5568;")) +
    worked(4, p("Estimate how many apples have a mass between 25 g and 40 g."),
           p("25–30: 2.4 × 5 = 12. 30–35: 18. 35–40: 1.2 × 5 = 6.") +
           p("Estimate = 12 + 18 + 6 = <strong>36 apples</strong>.") +
           p("Check: it is an estimate, because we assume the apples are spread evenly within each class ✓.", "color:#4A5568;")))

s4 = card(h2("4. Shape and Equal Widths") +
    p("When all the classes have the same width, the frequency densities are in the same ratio as the frequencies, so the shape is the same as a frequency diagram. The vertical axis must still say frequency density.") +
    worked(5, p("Heights (cm) of 20 students: 155, 160, 162, 165, 168, 170, 172, 175, 175, 178, 180, 180, 182, 185, 185, 188, 190, 192, 195, 200. Using classes 150 ≤ h &lt; 160, 160 ≤ h &lt; 170, ..., 190 ≤ h ≤ 200, find the frequency densities."),
           table(["Height h (cm)", "150–160", "160–170", "170–180", "180–190", "190–200"], [["Frequency", "1", "4", "5", "6", "4"], ["Frequency density", "0.1", "0.4", "0.5", "0.6", "0.4"]]) +
           p("Check: 1 + 4 + 5 + 6 + 4 = 20; 160 belongs to 160 ≤ h &lt; 170, and 200 to the last class ✓.", "color:#4A5568;")) +
    p("The <strong>shape</strong> of a histogram describes the distribution: <strong>symmetrical</strong> (balanced about the middle) or <strong>skewed</strong> (a long tail to one side). The homework times in Figure 70.1 have a long tail to the right."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The height of a histogram bar is the frequency.&rdquo;",
     "The height is the <strong>frequency density</strong>. The <strong>area</strong> of the bar (density × width) is the frequency."),
    ("&ldquo;The tallest bar is the class with the most data.&rdquo;",
     "With unequal widths, a short wide bar can hold more data. The tallest bar is the <strong>modal class</strong> (most data per unit).")])

apps = applications([
    ("Population studies", "Age groups such as 0–4, 5–14 and 15–64 have different widths, so histograms show population fairly."),
    ("Transport", "Journey times or waiting times are grouped in unequal classes and shown as histograms."),
    ("Manufacturing", "The masses or sizes of products are checked with histograms to spot faulty batches."),
    ("Finance", "Income distributions use wide classes for high incomes, so frequency density is needed.")])

summ = summary([
    "Histograms show continuous grouped data, with no gaps between bars.",
    "Frequency density = frequency ÷ class width; label the vertical axis &lsquo;Frequency density&rsquo;.",
    "Area of a bar = frequency.",
    "The modal class has the highest frequency density.",
    "To estimate a frequency over part of a class, use density × the part of the width."])

terms = key_terms(9, [
    ["Discrete / continuous data", "Counted values / measured values that can take any value in a range"],
    ["Two-way table", "A table that sorts data by two categories"],
    ["Mean, median, mode", "Total ÷ number; middle value in order; most common value"],
    ["Range", "Largest value − smallest value"],
    ["Quartiles / IQR", "Values a quarter and three quarters through the data; IQR = Q₃ − Q₁"],
    ["Modal class", "The class with the highest frequency (or frequency density)"],
    ["Stem-and-leaf diagram", "An ordered display of data with a key, e.g. 7 | 2 means 72"],
    ["Correlation", "A relationship between two variables: positive, negative or zero"],
    ["Line of best fit", "A ruled line by eye that follows the trend of a scatter diagram"],
    ["Cumulative frequency", "A running total of frequencies"],
    ["Percentile", "The value below which a given percentage of the data lies"],
    ["Frequency density", "Frequency ÷ class width; the height of a histogram bar"]])

prac = practice([
    (p("The class 20 &lt; x ≤ 50 has frequency 45. Find its frequency density."), "45 ÷ 30 = <strong>1.5</strong>"),
    (p("A histogram bar for 5 ≤ x &lt; 15 has frequency density 3.2. Find the frequency."), "3.2 × 10 = <strong>32</strong>"),
    (p("Why does a histogram with unequal class widths use frequency density instead of frequency?"), "So that the <strong>area</strong> of each bar shows its frequency and wide classes do not look too large"),
    (p("Use Figure 70.2. How many apples have a mass of more than 50 g?"), "0.3 × 30 = <strong>9</strong>"),
    (p("Use Figure 70.1. Estimate how many students spent between 30 and 50 minutes on homework."), "1.1 × 10 + 0.6 × 10 = 11 + 6 = <strong>17</strong>")])

book = bookrefs([{'section': 'Section 9.1 <em>Data display</em> (histograms)', 'pages': '340&ndash;343', 'examples': 'Worked example on page 340', 'exercise': 'Section 9.1, Exercise 4 (page 341)'}])
res = resources(book, "E9.7", "56 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Topic 9 Quiz",
                     "This lesson ends Topic 9: Statistics and the course. The Topic 9 quiz follows. Well done for reaching the end of all 70 lessons.")]
HTML = lesson(N, "Histograms", "Topic 9: Statistics &middot; Lesson 70", parts)
