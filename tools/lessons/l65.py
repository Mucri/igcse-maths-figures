import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 65
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 65.%d" % k, cap, alt, width)

obj = objectives([
    dict(code="9.1", name="Classifying statistical data", page="30 (Core) and 55 (Extended)",
         core=[("Classify and tabulate statistical data.", "e.g. tally tables, two-way tables.")],
         ext=[("Same as Core.", "")]),
    dict(code="9.2", name="Interpreting statistical data", page="30 (Core) and 55 (Extended)",
         core=[("Read, interpret and draw inferences from tables and statistical diagrams.", ""),
               ("Compare sets of data using tables, graphs and statistical measures.", "e.g. compare averages and ranges between two data sets."),
               ("Appreciate restrictions on drawing conclusions from given data.", "")],
         ext=[("Compare sets of data using measures of spread as well as averages.", "e.g. compare averages and measures of spread between two data sets.")])],
    p("You need Lesson 13 (percentages) and Lesson 4 (fractions). You should also know:") +
    ul(["how to read a value from a bar chart", "how to add up the rows and columns of a table"]))

intro = card(h2("Introduction") +
    p("<strong>Statistics</strong> is about collecting data, organising it and drawing sensible conclusions from it. Topic 9 starts here: what kinds of data there are, how to put data into tables, and how to read tables and charts without being misled.") +
    table(["Type of data", "Meaning", "Examples"],
          [["Qualitative (categorical)", "Described in words", "favourite colour, type of pet"],
           ["Quantitative discrete", "Numbers that can only take certain values, usually counted", "number of siblings, shoe size, goals scored"],
           ["Quantitative continuous", "Numbers that can take any value in a range, measured", "height, mass, time"]]))

s1 = card(h2("1. Tally Tables") +
    p("A tally table counts how often each value occurs (its <strong>frequency</strong>). Draw one stroke per item and cross every group of four with the fifth stroke, so the tallies are easy to count in fives.") +
    fig("fig65-1-tally-table.png", 1, "A tally table for the number of siblings of 16 students.",
        "A table with columns Siblings, Tally and Frequency. 0 siblings: 3 strokes, frequency 3. 1 sibling: a crossed group of five and one stroke, frequency 6. 2 siblings: a crossed group of five, frequency 5. 3 siblings: 2 strokes, frequency 2. Total 16.", 640) +
    worked(1, p("A teacher records the number of siblings of each student: 2, 1, 0, 3, 2, 1, 1, 0, 2, 1, 2, 3, 1, 0, 1, 2. Make a tally table and find the most common number of siblings."),
           p("Go through the list once, making one tally mark for each value. The frequencies are 0: 3, 1: 6, 2: 5, 3: 2 (Figure 65.1).") +
           p("The most common number (the <strong>mode</strong>) is <strong>1 sibling</strong>.") +
           p("Check: 3 + 6 + 5 + 2 = 16, the number of values in the list ✓.", "color:#4A5568;")))

s2 = card(h2("2. Two-Way Tables") +
    p("A two-way table sorts data by <strong>two</strong> categories at once, with a total for each row and column. Every row and every column must add up.") +
    worked(2, p("100 students chose a fruit (apple or orange) and a way to have it (juice or fruit salad): 30 apple juice, 20 apple salad, 25 orange juice, 25 orange salad. Make a two-way table."),
           table(["", "Juice", "Fruit salad", "Total"], [["Apple", "30", "20", "50"], ["Orange", "25", "25", "50"], ["Total", "55", "45", "100"]]) +
           p("Check: 50 + 50 = 100 and 55 + 45 = 100 ✓.", "color:#4A5568;")) +
    worked(3, p("In a class of 50, 25 are boys. 35 students like maths, and 20 of the boys like maths. How many girls do not like maths?"),
           p("Girls: 50 − 25 = 25. Girls who like maths: 35 − 20 = 15.") +
           p("Girls who do not like maths: 25 − 15 = <strong>10</strong>.") +
           p("Check: boys who do not like maths = 5, so 5 + 10 = 15 students do not like maths, and 35 + 15 = 50 ✓.", "color:#4A5568;")) +
    note("Tip", "Fill in the totals you know first. Then each empty cell is a subtraction."))

s3 = card(h2("3. Reading and Comparing Data") +
    table(["Hours studied", "0 to 2", "2 to 4", "4 to 6", "6 to 8", "8 to 10"], [["Number of students", "5", "10", "15", "8", "2"]]) +
    worked(4, p("The table shows how long 40 students studied for an exam. (a) Which class has the highest frequency? (b) What percentage of the students studied for 6 hours or more?"),
           p("(a) 4 to 6 hours (15 students). This is the <strong>modal class</strong>.") +
           p("(b) 8 + 2 = 10 students; 10/40 × 100 = <strong>25%</strong>.") +
           p("Check: 5 + 10 + 15 + 8 + 2 = 40 ✓.", "color:#4A5568;")) +
    p("To <strong>compare</strong> two sets of data, always make two comments: one about an <strong>average</strong> (which is higher) and one about the <strong>spread</strong> (which is more consistent), in the context of the question.") +
    worked(5, p("Class A has a mean test score of 62 and a range of 30. Class B has a mean of 58 and a range of 12. Compare the two classes."),
           p("On average, <strong>Class A did better</strong> (its mean is higher).") +
           p("Class B&rsquo;s scores were <strong>more consistent</strong> (its range is smaller).") +
           p("Check: both comments use the numbers and refer to the classes, not just to &ldquo;the data&rdquo; ✓.", "color:#4A5568;")))

s4 = card(h2("4. Limits on Conclusions") +
    p("Data can mislead. Before you draw a conclusion, ask:") +
    ul(["Is the sample big enough, and does it represent the whole population? Surveying 10 people at a gym will not tell you how much exercise the whole town does.",
        "Could the data be biased by how it was collected, or by the question asked?",
        "Is a graph drawn fairly? An axis that does not start at 0 can make a small change look huge (Figure 65.2).",
        "Correlation is not causation: two things that rise together are not always cause and effect. Ice-cream sales and drownings both rise in hot weather."]) +
    fig("fig65-2-misleading-axis.png", 2, "The same sales figures drawn twice. With the axis starting at 50, the rise looks enormous; with the axis starting at 0, it is modest.",
        "Two bar charts of sales of 52, 54 and 57 thousand for 2022 to 2024. In the left chart the vertical axis starts at 50, so the 2024 bar looks more than three times as tall as the 2022 bar. In the right chart the axis starts at 0 and the bars look almost the same height.", 760) +
    worked(6, p("A company says, using the left chart in Figure 65.2, that sales have &ldquo;more than tripled&rdquo; since 2022. Is this true?"),
           p("Sales went from 52 to 57 thousand, an increase of 5 thousand.") +
           p("5/52 × 100 = 9.6%, so sales rose by about <strong>10%, not three times</strong>. The axis starting at 50 exaggerates the rise.") +
           p("Check: three times 52 would be 156 thousand ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Shoe size is continuous because feet can be any length.&rdquo;",
     "Foot length is continuous, but <strong>shoe size</strong> only takes set values (6, 6½, 7, ...), so it is <strong>discrete</strong>."),
    ("&ldquo;To compare two data sets, just say which mean is bigger.&rdquo;",
     "A full comparison needs an <strong>average and a measure of spread</strong>, each related to the context.")])

apps = applications([
    ("Government and census", "Population data is tabulated by age, region and other categories to plan schools and hospitals."),
    ("Business", "Sales are summarised in two-way tables by product and month to spot trends."),
    ("Health", "Doctors compare averages and spreads of results for patients on two treatments."),
    ("News and advertising", "Spotting misleading graphs and small samples helps you judge claims in the media.")])

summ = summary([
    "Data is qualitative (words) or quantitative; quantitative data is discrete (counted) or continuous (measured).",
    "Tally tables count frequencies; cross every fifth tally.",
    "Two-way tables sort data by two categories; rows and columns must add to the totals.",
    "Compare data sets with an average and a measure of spread, in context.",
    "Check samples, bias, graph scales and causation before drawing conclusions."])

prac = practice([
    (p("Is &ldquo;the number of goals scored in a match&rdquo; qualitative, discrete or continuous data?"), "<strong>Quantitative discrete</strong> (it is counted)"),
    (p("Make a frequency table for: 3, 4, 4, 5, 3, 4, 6, 5, 4, 3."), "3: <strong>3</strong>; 4: <strong>4</strong>; 5: <strong>2</strong>; 6: <strong>1</strong> (total 10)"),
    (p("In a two-way table of 80 people, 45 are adults. 30 people wear glasses, 18 of them adults. How many children do not wear glasses?"), "Children 35; children with glasses 12; so <strong>23</strong>"),
    (p("Use the hours-studied table in Section 3. What percentage of the students studied for less than 2 hours?"), "5/40 × 100 = <strong>12.5%</strong>"),
    (p("A survey of 10 people at a gym finds that they all exercise every day. Give one reason why this does not show that everyone in the town exercises every day."), "The sample is <strong>too small</strong> and <strong>biased</strong>: people at a gym are more likely to exercise")])

book = bookrefs([{'section': 'Section 9.1 <em>Data display</em>', 'pages': '332&ndash;343', 'examples': 'Worked examples on pages 332 and 340', 'exercise': 'Section 9.1, Exercises 1&ndash;4 (pages 333&ndash;341)'},
                 {'section': 'Section 9.6 <em>Comparing data sets</em>', 'pages': '360&ndash;361', 'examples': '', 'exercise': 'Section 9.6, Exercise 10 (page 360)'}])
res = resources(book, "C9.1/E9.1 and C9.2/E9.2", "30 (Core) and 55 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 66: Averages and Measures of Spread",
                     "Next you will calculate the mean, median, mode, range and interquartile range, including from frequency tables.")]
HTML = lesson(N, "Classifying and Interpreting Statistical Data", "Topic 9: Statistics &middot; Lesson 65", parts)
