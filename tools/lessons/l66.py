import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 66
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 66.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="9.3", name="Averages and measures of spread", page="30 (Core) and 55 (Extended)",
    core=[("Calculate the mean, median, mode and range for individual data and distinguish between the purposes for which these are used.", "Data may be in a list or frequency table, but will not be grouped (Core).")],
    ext=[("Calculate quartiles and the interquartile range for individual data.", ""),
         ("Calculate an estimate of the mean for grouped discrete or grouped continuous data.", ""),
         ("Identify the modal class from a grouped frequency distribution.", "")])],
    p("You need Lesson 65 (frequency tables) and Lesson 9 (rounding to 3 significant figures). You should also know:") +
    ul(["how to put numbers in order of size", "how to multiply and add in columns of a table"]))

intro = card(h2("Introduction") +
    p("An <strong>average</strong> is one number that represents a whole set of data. A <strong>measure of spread</strong> tells you how much the data varies. Together they summarise a data set and let you compare it with another (Lesson 65).") +
    table(["Measure", "How to find it", "Best used when"],
          [["Mean", "Add all the values, divide by how many there are", "All values matter and there are no extreme values"],
           ["Median", "The middle value when the data is in order", "There are extreme values (outliers)"],
           ["Mode", "The most common value", "The data is qualitative, or you want the most popular item"],
           ["Range", "Largest value − smallest value", "A quick measure of spread"],
           ["Interquartile range (Extended)", "Upper quartile − lower quartile", "Spread of the middle half, not affected by outliers"]]))

s1 = card(h2("1. Averages and Range From a List") +
    worked(1, p("Find the mean, median, mode and range of 2, 5, 3, 7, 5, 4, 6."),
           p("Mean = (2 + 5 + 3 + 7 + 5 + 4 + 6) ÷ 7 = 32 ÷ 7 = <strong>4.57</strong> (3 s.f.).") +
           p("In order: 2, 3, 4, 5, 5, 6, 7. Median = 4th value = <strong>5</strong>.") +
           p("Mode = <strong>5</strong> (it appears twice). Range = 7 − 2 = <strong>5</strong>.") +
           p("Check: the mean lies between the smallest and largest values ✓.", "color:#4A5568;")) +
    note("Even number of values", "With an even number of values the median is halfway between the two middle values. For 3, 4, 7, 9 the median is (4 + 7) ÷ 2 = 5.5.") +
    fig("fig66-1-outlier.png", 1, "Five salaries, one of them very large. The outlier pulls the mean up to 40, but the median stays at 23.",
        "A number line from 0 to 120 thousand dollars with dots at 20, 22, 23, 25 and 110. A red dashed line marks the median at 23 and an orange dashed line marks the mean at 40. The dot at 110 is labelled outlier.", 760) +
    worked(2, p("Five employees earn 20, 22, 23, 25 and 110 thousand dollars (Figure 66.1). Which average best represents a typical salary?"),
           p("Mean = 200 ÷ 5 = 40; median = 23.") +
           p("Four of the five earn far less than 40, so the <strong>median (23 thousand)</strong> is more typical. The mean is pulled up by the outlier.") +
           p("Check: without the 110, the mean falls from 40 to 22.5, but the median only moves from 23 to 22.5 ✓.", "color:#4A5568;")))

s2 = card(h2("2. Averages From a Frequency Table") +
    p("Add an extra column for value × frequency. The total of that column is the sum of all the data.") +
    table(["Value x", "Frequency f", "x × f"], [["1", "2", "2"], ["2", "3", "6"], ["3", "5", "15"], ["4", "2", "8"], ["5", "1", "5"], ["Total", "13", "36"]]) +
    worked(3, p("Find the mean, median, mode and range of the data in the table."),
           p("Mean = 36 ÷ 13 = <strong>2.77</strong> (3 s.f.).") +
           p("Median: there are 13 values, so it is the 7th. The running totals are 2, 5, 10, so the 7th value is <strong>3</strong>.") +
           p("Mode = <strong>3</strong> (highest frequency, 5). Range = 5 − 1 = <strong>4</strong>.") +
           p("Check: divide by the total <strong>frequency</strong> (13), not by the number of rows (5) ✓.", "color:#4A5568;")))

s3 = card(h2("3. Quartiles and Interquartile Range (Extended)") +
    p("The quartiles split ordered data into four equal parts. For n values in order:") +
    formula("lower quartile Q₁ = ¼(n + 1)th value &nbsp;&nbsp; median = ½(n + 1)th value &nbsp;&nbsp; upper quartile Q₃ = ¾(n + 1)th value") +
    fig("fig66-2-quartiles.png", 2, "For 11 ordered values, the quartiles are the 3rd and 9th values and the median is the 6th.",
        "Eleven boxes holding 3, 5, 6, 8, 9, 11, 12, 14, 15, 18, 21 in order, with positions 1 to 11 above. Box 3 (value 6) is green and labelled Q1 = 6, box 6 (value 11) is red and labelled median = 11, and box 9 (value 15) is green and labelled Q3 = 15. The interquartile range is 15 − 6 = 9.", 760) +
    worked(4, p("Find the quartiles, the interquartile range and the range of 3, 5, 6, 8, 9, 11, 12, 14, 15, 18, 21."),
           p("n = 11, so Q₁ is the 3rd value = <strong>6</strong>, the median is the 6th = <strong>11</strong>, Q₃ is the 9th = <strong>15</strong>.") +
           p("IQR = 15 − 6 = <strong>9</strong>. Range = 21 − 3 = <strong>18</strong>.") +
           p("Check: half of the data (the 3rd to 9th values) lies within the IQR ✓.", "color:#4A5568;")))

s4 = card(h2("4. Grouped Data (Extended)") +
    p("When data is grouped, you do not know the exact values. Use the <strong>midpoint</strong> of each class to <strong>estimate</strong> the mean. The <strong>modal class</strong> is the class with the highest frequency.") +
    table(["Height h (cm)", "Frequency f", "Midpoint x", "x × f"],
          [["150 ≤ h &lt; 160", "5", "155", "775"], ["160 ≤ h &lt; 170", "12", "165", "1980"], ["170 ≤ h &lt; 180", "8", "175", "1400"], ["180 ≤ h &lt; 190", "5", "185", "925"], ["Total", "30", "", "5080"]]) +
    worked(5, p("The table shows the heights of 30 students. (a) Estimate the mean height. (b) Write down the modal class."),
           p("(a) Estimated mean = 5080 ÷ 30 = <strong>169 cm</strong> (3 s.f.).") +
           p("(b) Modal class: <strong>160 ≤ h &lt; 170</strong>.") +
           p("Check: 169 lies in the range 150 to 190, close to the modal class ✓.", "color:#4A5568;")) +
    note("Take care", "Say &ldquo;estimate&rdquo;: the midpoints are not the real heights, so the answer is not exact."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The median of 7, 2, 9, 4, 5 is 9, the middle number.&rdquo;",
     "Put the data <strong>in order</strong> first: 2, 4, 5, 7, 9. The median is <strong>5</strong>."),
    ("&ldquo;For a frequency table, divide the total by the number of rows.&rdquo;",
     "Divide by the <strong>total frequency</strong>, which is how many data values there are.")])

apps = applications([
    ("Economics", "Median income is reported rather than mean income, because a few very high earners distort the mean."),
    ("Shops", "A shoe shop stocks most of the modal size."),
    ("Sport", "A batsman&rsquo;s mean score and a runner&rsquo;s range of times summarise performance and consistency."),
    ("Science", "Repeated measurements are averaged, and the spread shows how reliable they are.")])

summ = summary([
    "Mean = total ÷ number of values; median = middle value in order; mode = most common; range = largest − smallest.",
    "Use the median when there are outliers, the mode for categories, the mean when all values are typical.",
    "Frequency table: mean = Σxf ÷ Σf; find the median from running totals.",
    "Extended: Q₁ and Q₃ at ¼(n + 1) and ¾(n + 1); IQR = Q₃ − Q₁.",
    "Extended: estimate the mean of grouped data with midpoints; the modal class has the highest frequency."])

prac = practice([
    (p("Find the mean, median, mode and range of 10, 8, 12, 9, 8, 7, 15."), "Mean 69 ÷ 7 = <strong>9.86</strong>; median <strong>9</strong>; mode <strong>8</strong>; range <strong>8</strong>"),
    (p("A team scored 0 goals in 2 matches, 1 goal in 3, 2 goals in 4 and 3 goals in 1. Find the mean, median and mode."), "Mean 14 ÷ 10 = <strong>1.4</strong>; median (5th and 6th values 1 and 2) <strong>1.5</strong>; mode <strong>2</strong>"),
    (p("A shoe shop wants to know which size to order most of. Which average should it use?"), "The <strong>mode</strong>"),
    (p("(Extended) Find the interquartile range of 4, 7, 9, 10, 12, 15, 20."), "Q₁ = 2nd value 7, Q₃ = 6th value 15; IQR = <strong>8</strong>"),
    (p("(Extended) Times t (minutes): 0 ≤ t &lt; 10: 4 people; 10 ≤ t &lt; 20: 10 people; 20 ≤ t &lt; 30: 6 people. Estimate the mean time."), "(5 × 4 + 15 × 10 + 25 × 6) ÷ 20 = 320 ÷ 20 = <strong>16 minutes</strong>")])

book = bookrefs([{'section': 'Section 9.2 <em>Mean, median and mode</em>', 'pages': '344&ndash;348', 'examples': 'Worked examples on pages 344 and 348', 'exercise': 'Section 9.2, Exercises 5 and 6 (pages 345 and 348)'}])
res = resources(book, "C9.3/E9.3", "30 (Core) and 55 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 67: Statistical Charts and Diagrams",
                     "Next you will draw and read bar charts, pie charts, pictograms, stem-and-leaf diagrams and frequency polygons.")]
HTML = lesson(N, "Averages and Measures of Spread", "Topic 9: Statistics &middot; Lesson 66", parts)
