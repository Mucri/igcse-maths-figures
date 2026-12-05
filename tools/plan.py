"""The 70-lesson map for Cambridge IGCSE Mathematics 0580 (2025-2027), Empiras Global Academy.

One lesson per Wix article (syllabus subtopic), except two merges:
  L15 = C1.15 Time + C1.16 Money, and L65 = C9.1 Classifying + C9.2 Interpreting statistical data.
Each lesson covers the Core (C) content and the Extended (E) additions of its subtopic(s).
Syllabus pages are the printed page numbers of the Extended subject content (pages 32-56).
"""

REPO = "igcse-maths-figures"
REPO_RAW = "https://raw.githubusercontent.com/Mucri/%s/main" % REPO
SYLLABUS_URL = "https://www.cambridgeinternational.org/Images/662466-2025-2027-syllabus.pdf"

TOPICS = [  # (number, name, first lesson, last lesson)
    (1, "Number", 1, 17),
    (2, "Algebra and Graphs", 18, 30),
    (3, "Coordinate Geometry", 31, 37),
    (4, "Geometry", 38, 45),
    (5, "Mensuration", 46, 50),
    (6, "Trigonometry", 51, 56),
    (7, "Transformations and Vectors", 57, 60),
    (8, "Probability", 61, 64),
    (9, "Statistics", 65, 70),
]

# n: (syllabus codes, title, slug, syllabus page)
L = {
 1: (["1.1"], "Types of Number", "types-of-number", "32"),
 2: (["1.2"], "Sets", "sets", "32"),
 3: (["1.3"], "Powers and Roots", "powers-and-roots", "32"),
 4: (["1.4"], "Fractions, Decimals and Percentages", "fractions-decimals-percentages", "33"),
 5: (["1.5"], "Ordering", "ordering", "33"),
 6: (["1.6"], "The Four Operations", "four-operations", "33"),
 7: (["1.7"], "Indices I", "indices-1", "33"),
 8: (["1.8"], "Standard Form", "standard-form", "33"),
 9: (["1.9"], "Estimation", "estimation", "34"),
 10: (["1.10"], "Limits of Accuracy", "limits-of-accuracy", "34"),
 11: (["1.11"], "Ratio and Proportion", "ratio-and-proportion", "34"),
 12: (["1.12"], "Rates", "rates", "35"),
 13: (["1.13"], "Percentages", "percentages", "35"),
 14: (["1.14"], "Using a Calculator", "using-a-calculator", "35"),
 15: (["1.15", "1.16"], "Time and Money", "time-and-money", "36"),
 16: (["1.17"], "Exponential Growth and Decay", "exponential-growth-decay", "36"),
 17: (["1.18"], "Surds", "surds", "36"),
 18: (["2.1"], "Introduction to Algebra", "introduction-to-algebra", "37"),
 19: (["2.2"], "Algebraic Manipulation", "algebraic-manipulation", "37"),
 20: (["2.3"], "Algebraic Fractions", "algebraic-fractions", "37"),
 21: (["2.4"], "Indices II", "indices-2", "38"),
 22: (["2.5"], "Equations", "equations", "38"),
 23: (["2.6"], "Inequalities", "inequalities", "39"),
 24: (["2.7"], "Sequences", "sequences", "39"),
 25: (["2.8"], "Proportion", "proportion", "40"),
 26: (["2.9"], "Graphs in Practical Situations", "graphs-practical-situations", "40"),
 27: (["2.10"], "Graphs of Functions", "graphs-of-functions", "40"),
 28: (["2.11"], "Sketching Curves", "sketching-curves", "41"),
 29: (["2.12"], "Differentiation", "differentiation", "41"),
 30: (["2.13"], "Functions", "functions", "42"),
 31: (["3.1"], "Coordinates", "coordinates", "43"),
 32: (["3.2"], "Drawing Linear Graphs", "drawing-linear-graphs", "43"),
 33: (["3.3"], "Gradient of Linear Graphs", "gradient-linear-graphs", "43"),
 34: (["3.4"], "Length and Midpoint", "length-and-midpoint", "43"),
 35: (["3.5"], "Equations of Linear Graphs", "equations-linear-graphs", "43"),
 36: (["3.6"], "Parallel Lines", "parallel-lines", "44"),
 37: (["3.7"], "Perpendicular Lines", "perpendicular-lines", "44"),
 38: (["4.1"], "Geometrical Terms", "geometrical-terms", "45&ndash;46"),
 39: (["4.2"], "Geometrical Constructions", "geometrical-constructions", "47"),
 40: (["4.3"], "Scale Drawings", "scale-drawings", "47"),
 41: (["4.4"], "Similarity", "similarity", "47"),
 42: (["4.5"], "Symmetry", "symmetry", "47"),
 43: (["4.6"], "Angles", "angles", "48"),
 44: (["4.7"], "Circle Theorems I", "circle-theorems-1", "48"),
 45: (["4.8"], "Circle Theorems II", "circle-theorems-2", "48"),
 46: (["5.1"], "Units of Measure", "units-of-measure", "49"),
 47: (["5.2"], "Area and Perimeter", "area-and-perimeter", "49"),
 48: (["5.3"], "Circles, Arcs and Sectors", "circles-arcs-sectors", "49"),
 49: (["5.4"], "Surface Area and Volume", "surface-area-volume", "50"),
 50: (["5.5"], "Compound Shapes and Parts of Shapes", "compound-shapes", "50"),
 51: (["6.1"], "Pythagoras' Theorem", "pythagoras", "51"),
 52: (["6.2"], "Right-angled Triangles", "right-angled-triangles", "51"),
 53: (["6.3"], "Exact Trigonometric Values", "exact-trig-values", "51"),
 54: (["6.4"], "Trigonometric Functions", "trig-functions", "51"),
 55: (["6.5"], "Non-right-angled Triangles", "non-right-angled-triangles", "52"),
 56: (["6.6"], "Pythagoras' Theorem and Trigonometry in 3D", "trig-3d", "52"),
 57: (["7.1"], "Transformations", "transformations", "53"),
 58: (["7.2"], "Vectors in Two Dimensions", "vectors-2d", "53"),
 59: (["7.3"], "Magnitude of a Vector", "magnitude-of-vector", "53"),
 60: (["7.4"], "Vector Geometry", "vector-geometry", "53"),
 61: (["8.1"], "Introduction to Probability", "introduction-to-probability", "54"),
 62: (["8.2"], "Relative and Expected Frequencies", "relative-expected-frequencies", "54"),
 63: (["8.3"], "Probability of Combined Events", "combined-events", "54"),
 64: (["8.4"], "Conditional Probability", "conditional-probability", "54"),
 65: (["9.1", "9.2"], "Classifying and Interpreting Statistical Data", "classifying-interpreting-data", "55"),
 66: (["9.3"], "Averages and Measures of Spread", "averages-and-spread", "55"),
 67: (["9.4"], "Statistical Charts and Diagrams", "charts-and-diagrams", "55"),
 68: (["9.5"], "Scatter Diagrams", "scatter-diagrams", "56"),
 69: (["9.6"], "Cumulative Frequency Diagrams", "cumulative-frequency", "56"),
 70: (["9.7"], "Histograms", "histograms", "56"),
}

def topic_of(n):
    for t in TOPICS:
        if t[2] <= n <= t[3]:
            return t
    raise KeyError(n)

def folder(n):
    """Figure folder in the repo, e.g. l01-types-of-number"""
    return "l%02d-%s" % (n, L[n][2])

def filename(n):
    """Canvas lesson file, e.g. t1-lesson-01-types-of-number.html"""
    return "t%d-lesson-%02d-%s.html" % (topic_of(n)[0], n, L[n][2])

LAST_OF_TOPIC = {t[3] for t in TOPICS}

if __name__ == "__main__":
    assert sorted(L) == list(range(1, 71))
    for t in TOPICS:
        print("Topic %d %s: lessons %d-%d (%d)" % (t[0], t[1], t[2], t[3], t[3] - t[2] + 1))
