import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 24
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 24.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.7", name="Sequences", page="18 (Core) and 39 (Extended)",
    core=[("Continue a given number sequence or pattern.",
           "e.g. write the next two terms in this sequence: 1, 3, 6, 10, 15, &hellip;, &hellip;"),
          ("Recognise patterns in sequences, including the term-to-term rule, and relationships between different sequences.", ""),
          ("Find and use the nth term of the following sequences: (a) linear (b) simple quadratic (c) simple cubic.",
           "e.g. find the nth term of 2, 5, 10, 17")],
    ext=[("Find and use the nth term of sequences.",
          "Subscript notation may be used, e.g. T<sub>n</sub> is the nth term of sequence T. Includes linear, quadratic, cubic and exponential sequences and simple combinations of these.")],
    extra_note="Statements 1 and 2 are the same for Core and Extended. Extended statement 3 replaces the Core list with all the sequences in its notes.")],
    p("You need Lesson 3 (square and cube numbers), Lesson 7 (indices), Lesson 18 (substituting into expressions) and Lesson 22 (solving equations, including quadratic equations for Extended). You should also know:") +
    ul(["how to find the difference between two numbers, including negative numbers, e.g. −2 − 1 = −3",
        "the square numbers 1, 4, 9, 16, 25, &hellip; and the cube numbers 1, 8, 27, 64, 125, &hellip;"]))

intro = card(h2("Introduction") +
    p("A <strong>sequence</strong> is an ordered list of numbers that follows a rule. Each number is a <strong>term</strong>: in 2, 5, 8, 11, &hellip; the first term is 2, the second term is 5, and so on. Sequences describe patterns of tiles and matchsticks, savings that grow by the same amount each week, and populations that double.") +
    p("There are two ways to describe a sequence. A <strong>term-to-term rule</strong> tells you how to get from one term to the next (&ldquo;add 3&rdquo;). An <strong>nth term</strong> is a formula in n that gives any term directly from its position: for 2, 5, 8, 11, &hellip; the nth term is 3n − 1, so the 100th term is 3 × 100 − 1 = 299 without writing out the first 99 terms.") +
    p("In this lesson you will continue sequences and patterns, find term-to-term rules and relationships between sequences, and find and use the nth term of linear, quadratic and cubic sequences and (Extended) exponential sequences and simple combinations of these."))

s1 = card(h2("1. Continuing Sequences and Term-to-Term Rules") +
    p("To continue a sequence, find the pattern. Look at the <strong>differences</strong> between terms first; if they are not constant, look for multiplying, for square or cube numbers, or for a rule that uses the two terms before.") +
    table(["Sequence", "Pattern", "Next two terms"], [
        ["2, 5, 8, 11, &hellip;", "add 3 each time", "14, 17"],
        ["7, 4, 1, −2, &hellip;", "subtract 3 each time", "−5, −8"],
        ["3, 9, 27, 81, &hellip;", "multiply by 3 each time", "243, 729"],
        ["1, 4, 9, 16, &hellip;", "square numbers: 1², 2², 3², 4², &hellip;", "25, 36"],
        ["1, 8, 27, 64, &hellip;", "cube numbers: 1³, 2³, 3³, 4³, &hellip;", "125, 216"],
        ["1, 3, 6, 10, 15, &hellip;", "triangular numbers: add 2, then 3, then 4, &hellip;", "21, 28"],
        ["1, 1, 2, 3, 5, 8, &hellip;", "Fibonacci: add the two terms before", "13, 21"]]) +
    fig("fig24-1-triangular-numbers.png", 1, "The triangular numbers 1, 3, 6, 10: each pattern adds a row with one more dot than the last.",
        "Four triangles of dots. Pattern 1 has 1 dot, pattern 2 has 3 dots, pattern 3 has 6 dots and pattern 4 has 10 dots. In each pattern the bottom row, which is new, is orange: 2 dots, then 3, then 4.", 700) +
    worked(1, p("(a) Find the next two terms in the sequence 7, 4, 1, −2, &hellip;") +
              p("(b) Write down the next two terms in the sequence 1, 3, 6, 10, 15, &hellip;") +
              p("(c) Find the missing term in the sequence 2, 4, 8, ___, 32, 64.") +
              p("(d) The sequence 1, 1, 2, 3, 5, 8, &hellip; is the Fibonacci sequence. Write down the next two terms, and find the sum of the first five terms."),
           p("(a) The term-to-term rule is subtract 3: −2 − 3 = <strong>−5</strong>, −5 − 3 = <strong>−8</strong>.") +
           p("(b) The differences are 2, 3, 4, 5, so the next differences are 6 and 7: 15 + 6 = <strong>21</strong>, 21 + 7 = <strong>28</strong>.") +
           p("(c) Multiply by 2: 8 × 2 = <strong>16</strong>. (Check: 16 × 2 = 32 ✓.)") +
           p("(d) 5 + 8 = <strong>13</strong> and 8 + 13 = <strong>21</strong>. Sum of the first five terms: 1 + 1 + 2 + 3 + 5 = <strong>12</strong>.")) +
    h3("Relationships between sequences") +
    p("Sequences are often linked. If you know one sequence, you can build another by doing the same thing to every term, and you can spot an unknown sequence by comparing it with a known one such as the square numbers.") +
    worked(2, p("(a) Write down the term-to-term rule for 3, 6, 9, 12, &hellip;. A new sequence is formed by dividing each term by 3. Write down its first four terms.") +
              p("(b) Each term of 1, 3, 5, 7, &hellip; is squared. Write down the first four terms of the new sequence.") +
              p("(c) Compare 2, 5, 10, 17, 26, &hellip; with the square numbers, and describe the relationship."),
           p("(a) Add 3. Dividing by 3: <strong>1, 2, 3, 4</strong>.") +
           p("(b) 1², 3², 5², 7²: <strong>1, 9, 25, 49</strong>.") +
           p("(c) The square numbers are 1, 4, 9, 16, 25. Each term is <strong>one more than a square number</strong>: 1 + 1, 4 + 1, 9 + 1, &hellip;. You will use this in Section 3.")) +
    note("Take care", "A sequence can look similar to another at first: 1, 2, 4, &hellip; could continue 8, 16 (doubling) or 7, 11 (add 1, 2, 3, 4). Use all the terms you are given, and check that your rule works for every one of them."))

s2 = card(h2("2. The nth Term of a Linear Sequence") +
    p("A <strong>linear</strong> sequence goes up or down by the same amount each time: the <strong>common difference</strong> d. Its nth term has the form <strong>dn + b</strong>. Substitute n = 1, 2, 3, &hellip; into the formula to generate the terms.") +
    formula("nth term = dn + (first term − d)", "For 2, 5, 8, 11, &hellip;: d = 3 and 2 − 3 = −1, so the nth term is 3n − 1. Check: n = 1 gives 2 ✓, n = 4 gives 11 ✓.") +
    worked(3, p("(a) Find the nth term of the sequence 2, 5, 8, 11, &hellip;") +
              p("(b) Find the 10th term of the sequence 2, 7, 12, 17, &hellip;") +
              p("(c) Find the nth term of the sequence 20, 17, 14, 11, &hellip;") +
              p("(d) Is 100 a term of the sequence in part (a)? Give a reason."),
           p("(a) Common difference 5 − 2 = 3, so 3n. When n = 1, 3n = 3, but the first term is 2, so subtract 1: <strong>3n − 1</strong>.") +
           p("(b) Common difference 5: nth term 5n − 3. 10th term = 5 × 10 − 3 = <strong>47</strong>.") +
           p("(c) Common difference −3, so −3n. When n = 1, −3n = −3, and the first term is 20, so add 23: <strong>23 − 3n</strong>.") +
           p("(d) Solve 3n − 1 = 100: 3n = 101, n = 33.66&hellip;. n is not a whole number, so <strong>100 is not a term</strong>.") +
           p("Check (c): n = 2 gives 23 − 6 = 17 ✓ and n = 4 gives 23 − 12 = 11 ✓.", "color:#4A5568;")) +
    fig("fig24-2-matchsticks.png", 2, "Patterns of squares made from matches: 4, 7, 10, &hellip; matches.",
        "Three patterns of matchstick squares in a row. Pattern 1 is one square of 4 matches. Pattern 2 is two squares of 7 matches; the 3 new matches are orange. Pattern 3 is three squares of 10 matches. Matches in pattern n = 3n + 1.", 700) +
    worked(4, p("Figure 24.2 shows a sequence of patterns made from matches.") +
              p("(a) Find an expression for the number of matches in pattern n.") +
              p("(b) How many matches are needed for pattern 50?") +
              p("(c) Rafael has 100 matches. Find the number of the largest pattern he can make."),
           p("(a) 4, 7, 10, &hellip;: common difference 3, and 4 − 3 = 1. Matches = <strong>3n + 1</strong>. (The first match on the left, plus 3 for each square.)") +
           p("(b) 3 × 50 + 1 = <strong>151</strong>.") +
           p("(c) 3n + 1 ≤ 100, so 3n ≤ 99 and n ≤ 33. Pattern 33 uses exactly 3 × 33 + 1 = 100 matches, so the largest is <strong>pattern 33</strong>.")) +
    note("Take care", "The term-to-term rule &ldquo;add 3&rdquo; is <strong>not</strong> the nth term n + 3. The common difference goes in front of n: 3n. Always check your nth term with n = 1 and n = 2."))

s3 = card(h2("3. Quadratic, Cubic and Exponential Sequences") +
    p("<strong>Simple quadratic</strong> and <strong>simple cubic</strong> sequences come from the square numbers n² and the cube numbers n³. Compare the sequence with n² or n³ and look at what has been added, subtracted or multiplied.") +
    table(["nth term", "Sequence", "Relationship"], [
        ["n²", "1, 4, 9, 16, 25, &hellip;", "square numbers"],
        ["n² + 1", "2, 5, 10, 17, 26, &hellip;", "one more than the square numbers"],
        ["n³", "1, 8, 27, 64, 125, &hellip;", "cube numbers"],
        ["n³ − 1", "0, 7, 26, 63, 124, &hellip;", "one less than the cube numbers"],
        ["2n³", "2, 16, 54, 128, &hellip;", "twice the cube numbers"]]) +
    p("Extended candidates must also find the nth term of any quadratic sequence. For a quadratic sequence the <strong>second differences</strong> are constant (Figure 24.3). The n² term is <strong>half the second difference</strong> times n². Subtract it from each term; what is left is a linear sequence.") +
    fig("fig24-3-difference-table.png", 3, "Differences of 3, 10, 21, 36, 55. The second differences are all 4, so the sequence is quadratic.",
        "Difference table. Terms 3, 10, 21, 36, 55 for n = 1 to 5. First differences 7, 11, 15, 19. Second differences 4, 4, 4. Note: the second difference 4 is constant, so the nth term starts with 2n squared.", 700) +
    worked(5, p("Find the nth term of each sequence.") +
              p("(a) 2, 5, 10, 17, 26, &hellip; &nbsp;&nbsp; (b) 0, 7, 26, 63, &hellip; &nbsp;&nbsp; (c) 3, 10, 21, 36, 55, &hellip; (Extended)"),
           p("(a) Each term is one more than n² (1, 4, 9, 16, 25): <strong>n² + 1</strong>.") +
           p("(b) Each term is one less than n³ (1, 8, 27, 64): <strong>n³ − 1</strong>.") +
           p("(c) Second differences are 4 (Figure 24.3), so start with (4 ÷ 2)n² = 2n². 2n² gives 2, 8, 18, 32, 50. Subtract: 3 − 2 = 1, 10 − 8 = 2, 21 − 18 = 3, 36 − 32 = 4, 55 − 50 = 5, which is n. nth term = <strong>2n² + n</strong>.") +
           p("Check (c): n = 3 gives 2 × 9 + 3 = 21 ✓ and n = 5 gives 50 + 5 = 55 ✓.", "color:#4A5568;")) +
    p("In an <strong>exponential</strong> sequence (Extended), each term is the previous term multiplied by the same number, the <strong>common ratio</strong> r. If the first term is a, the nth term is <strong>a × r<sup>n − 1</sup></strong>. For example, 2, 4, 8, 16, &hellip; has nth term 2 × 2<sup>n − 1</sup> = 2<sup>n</sup>, and 3, 6, 12, 24, &hellip; has nth term 3 × 2<sup>n − 1</sup>. Simple combinations add these parts together: 2<sup>n</sup> + 1 gives 3, 5, 9, 17, &hellip; and n³ + n gives 2, 10, 30, 68, &hellip;.") +
    p("<strong>Subscript notation</strong>: T<sub>n</sub> means the nth term of sequence T, so T<sub>1</sub> is the first term and T<sub>10</sub> is the tenth term.") +
    worked(6, p("(a) Find the nth term of the sequence 5, 10, 20, 40, &hellip;") +
              p("(b) T<sub>n</sub> = 2<sup>n</sup> + n. Write down T<sub>1</sub>, T<sub>2</sub>, T<sub>3</sub> and T<sub>4</sub>, and work out T<sub>10</sub>.") +
              p("(c) The nth term of a sequence is n² + 4n. Which term of the sequence is equal to 96?"),
           p("(a) First term 5, common ratio 10 ÷ 5 = 2: nth term = <strong>5 × 2<sup>n − 1</sup></strong>.") +
           p("(b) T<sub>1</sub> = 2 + 1 = 3, T<sub>2</sub> = 4 + 2 = 6, T<sub>3</sub> = 8 + 3 = 11, T<sub>4</sub> = 16 + 4 = 20: <strong>3, 6, 11, 20</strong>. T<sub>10</sub> = 2<sup>10</sup> + 10 = 1024 + 10 = <strong>1034</strong>.") +
           p("(c) n² + 4n = 96, so n² + 4n − 96 = 0, (n + 12)(n − 8) = 0. n is a positive whole number, so n = 8: the <strong>8th term</strong>.") +
           p("Check (a): n = 4 gives 5 × 2³ = 40 ✓. Check (c): 8² + 4 × 8 = 64 + 32 = 96 ✓.", "color:#4A5568;")) +
    note("Take care", "If the second difference is 4, the nth term starts <strong>2n²</strong>, not 4n². For an exponential sequence the power is <strong>n − 1</strong> when you multiply the first term: 3, 6, 12, &hellip; is 3 × 2<sup>n − 1</sup>, not 3 × 2<sup>n</sup>."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The sequence 5, 8, 11, 14, &hellip; goes up in 3s, so its nth term is n + 3.&rdquo;",
     "The common difference multiplies n: 3n gives 3, 6, 9, 12, so add 2. The nth term is <strong>3n + 2</strong>. (n + 3 would give 4, 5, 6, &hellip;.)"),
    ("&ldquo;The second difference of 3, 10, 21, 36, &hellip; is 4, so the nth term starts with 4n².&rdquo;",
     "The n² coefficient is <strong>half</strong> the second difference, because an² has second difference 2a. Here it is <strong>2n²</strong>, and the nth term is 2n² + n.")])

apps = applications([
    ("Saving and paying", "Saving 50 dollars and then 20 dollars a week gives a linear sequence 70, 90, 110, &hellip;; the nth term 20n + 50 gives the total after any week."),
    ("Building and design", "Rows of seats, tiles in a patio or bricks in a stepped wall form sequences, so builders can find how many are needed for any size."),
    ("Biology", "Bacteria that divide every 20 minutes form an exponential sequence 1, 2, 4, 8, &hellip;, so the number after 10 divisions is 2<sup>10</sup> = 1024."),
    ("Computing", "Programmers count how many steps an algorithm takes for n items: comparing every pair of n items takes n(n − 1)/2 steps, a quadratic sequence.")])

summ = summary([
    "A term-to-term rule gets from one term to the next; the nth term is a formula that gives any term from its position n.",
    "Linear sequences have a common difference d: nth term = dn + (first term − d).",
    "Simple quadratic and cubic sequences are compared with n² and n³, e.g. 2, 5, 10, 17 is n² + 1.",
    "Quadratic (Extended): constant second difference; the n² coefficient is half the second difference, then find the linear part.",
    "Exponential (Extended): common ratio r and first term a give nth term a × r<sup>n − 1</sup>.",
    "To test whether a number is a term, set the nth term equal to it and solve; the answer must be a positive whole number.",
    "T<sub>n</sub> means the nth term of sequence T."])

prac = practice([
    (p("(a) Write down the next two terms of the sequence 4, 9, 14, 19, &hellip;, and the term-to-term rule.") +
     p("(b) Write down the next two terms of the sequence 1, 3, 6, 10, 15, &hellip;"),
     "(a) <strong>24, 29</strong>; add 5 &nbsp;(b) <strong>21, 28</strong> (the differences increase by 1)"),
    (p("The first four terms of a sequence are 7, 11, 15, 19.") +
     p("(a) Find an expression for the nth term.") +
     p("(b) Work out the 50th term.") +
     p("(c) Show that 99 is a term of the sequence, and state which term it is."),
     "(a) <strong>4n + 3</strong> &nbsp;(b) 4 × 50 + 3 = <strong>203</strong> &nbsp;(c) 4n + 3 = 99 gives 4n = 96, n = 24, a whole number, so 99 is the <strong>24th term</strong>"),
    (p("Pattern 1 uses 6 tiles, pattern 2 uses 11 tiles and pattern 3 uses 16 tiles. The patterns continue in the same way.") +
     p("(a) Find an expression for the number of tiles in pattern n.") +
     p("(b) Which pattern uses 126 tiles?") +
     p("(c) Lena has 200 tiles. What is the number of the largest pattern she can make?"),
     "(a) <strong>5n + 1</strong> &nbsp;(b) 5n + 1 = 126, n = <strong>25</strong> &nbsp;(c) 5n + 1 ≤ 200, n ≤ 39.8, so <strong>pattern 39</strong>"),
    (p("Find the nth term of each sequence.") +
     p("(a) 4, 7, 12, 19, 28, &hellip; &nbsp;&nbsp; (b) 2, 16, 54, 128, &hellip; &nbsp;&nbsp; (c) 96, 48, 24, 12, &hellip;"),
     "(a) <strong>n² + 3</strong> &nbsp;(b) <strong>2n³</strong> &nbsp;(c) common ratio 1/2: <strong>96 × (1/2)<sup>n − 1</sup></strong> (equivalently 3 × 2<sup>6 − n</sup>)"),
    (p("The first five terms of a sequence T are 5, 12, 23, 38, 57.") +
     p("(a) Find an expression for T<sub>n</sub>, the nth term.") +
     p("(b) Which term of the sequence is equal to 212?"),
     "(a) Second differences are 4, so 2n²; 5 − 2, 12 − 8, 23 − 18, &hellip; = 3, 4, 5, &hellip; = n + 2. <strong>T<sub>n</sub> = 2n² + n + 2</strong> &nbsp;(b) 2n² + n − 210 = 0, (2n + 21)(n − 10) = 0, so the <strong>10th term</strong> (check: 200 + 10 + 2 = 212)")])

book = bookrefs([{'section': 'Section 1.2 <em>Number facts and sequences</em>: sequences, term-to-term rules and the nth term', 'pages': '11&ndash;13', 'examples': 'Example on page 13', 'exercise': 'Exercise 7 (page 11), Exercise 8 (page 11), Exercise 9 (page 12) and Exercise 10 (page 13)'}])
res = resources(book, "C2.7 / E2.7", "18 (Core) and 39 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 25: Proportion",
                     "You will write direct and inverse proportion as equations using the symbol ∝ and a constant k, including square, cube and root proportion, and use them to find unknown quantities.")]
HTML = lesson(N, "Sequences", "Topic 2: Algebra and Graphs &middot; Lesson 24", parts)
