import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 61
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 61.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="8.1", name="Introduction to probability", page="29 (Core) and 54 (Extended)",
    core=[("Understand and use the probability scale from 0 to 1.", "Probabilities should be given as a fraction, decimal or percentage. Problems may require using information from tables, graphs or Venn diagrams (limited to two sets at Core)."),
          ("Calculate the probability of a single event.", ""),
          ("Understand that the probability of an event not occurring = 1 − the probability of the event occurring.", "e.g. The probability that a counter is blue is 0.8. What is the probability that it is not blue?")],
    ext=[("Understand and use probability notation.", "P(A) is the probability of A; P(A′) is the probability of not A. e.g. P(B) = 0.8, find P(B′). Probability notation is not required at Core.")])],
    p("You need Lesson 4 (fractions, decimals and percentages) and Lesson 2 (sets and Venn diagrams). You should also know:") +
    ul(["how to simplify a fraction", "that a fair six-sided dice has the numbers 1 to 6, each equally likely"]))

intro = card(h2("Introduction") +
    p("Will it rain tomorrow? Will this penalty be scored? <strong>Probability</strong> measures how likely something is, with a number from 0 to 1.") +
    p("An <strong>experiment</strong> (rolling a dice, picking a card) has <strong>outcomes</strong>. An <strong>event</strong> is one outcome or a group of outcomes, such as &ldquo;rolling an even number&rdquo;. In this lesson you will place events on the probability scale, calculate the probability of a single event, and use the fact that an event either happens or does not."))

s1 = card(h2("1. The Probability Scale") +
    fig("fig61-1-probability-scale.png", 1, "The probability scale runs from 0 (impossible) to 1 (certain).",
        "A horizontal scale from 0 to 1 marked at 0, a quarter, a half, three quarters and 1, with the words impossible, unlikely, even chance, likely and certain above. Examples: picking a red ball from a bag of only blue balls at 0, heads on a fair coin at one half, and a number less than 7 on a dice at 1. Under the scale, 0 percent, 0.5 equals 50 percent, and 100 percent.", 760) +
    ul(["A probability can never be less than 0 or more than 1.",
        "Write it as a fraction, a decimal or a percentage: ½ = 0.5 = 50%.",
        "Do <strong>not</strong> write it as a ratio (&ldquo;1 : 2&rdquo;) or in words (&ldquo;1 in 2&rdquo;) in an exam."]))

s2 = card(h2("2. Probability of a Single Event") +
    p("When all the outcomes are <strong>equally likely</strong>:") +
    formula("probability of an event = number of favourable outcomes ÷ total number of possible outcomes") +
    worked(1, p("A bag contains 5 red marbles and 3 blue marbles. One marble is taken at random. Find the probability that it is red."),
           p("Favourable outcomes: 5 red. Total: 5 + 3 = 8.") +
           p("Probability = <strong>5/8</strong> = 0.625 = 62.5%.") +
           p("Check: P(blue) = 3/8, and 5/8 + 3/8 = 1 ✓.", "color:#4A5568;")) +
    worked(2, p("A fair dice is rolled. Find the probability of rolling (a) a number less than 3, (b) a prime number."),
           p("(a) 1 and 2: 2 outcomes out of 6, probability = 2/6 = <strong>1/3</strong>.") +
           p("(b) 2, 3 and 5 are prime: probability = 3/6 = <strong>1/2</strong>.") +
           p("Check: 1 is not prime, so it is not counted ✓.", "color:#4A5568;")) +
    note("Take care", "&ldquo;At random&rdquo; means every item is equally likely to be chosen. The formula only works when the outcomes are equally likely."))

s3 = card(h2("3. An Event Not Happening") +
    p("An event either happens or it does not, so the two probabilities add to 1.") +
    formula("probability of not A = 1 − probability of A", "Extended notation: P(A′) = 1 − P(A).") +
    worked(3, p("The probability that a counter is blue is 0.8. What is the probability that it is not blue?"),
           p("1 − 0.8 = <strong>0.2</strong>.") +
           p("Check: 0.8 + 0.2 = 1 ✓.", "color:#4A5568;")) +
    p("When the outcomes are listed in a table, their probabilities must also add up to 1.") +
    table(["Colour", "Red", "Blue", "Green", "Yellow"], [["Probability", "0.3", "0.25", "x", "0.15"]]) +
    worked(4, p("A biased spinner lands on one of four colours with the probabilities in the table. Find x, and the probability that the spinner does not land on red."),
           p("0.3 + 0.25 + x + 0.15 = 1, so 0.7 + x = 1, <strong>x = 0.3</strong>.") +
           p("Probability not red = 1 − 0.3 = <strong>0.7</strong>.") +
           p("Check: 0.25 + 0.3 + 0.15 = 0.7, the total for blue, green and yellow ✓.", "color:#4A5568;")))

s4 = card(h2("4. Using a Venn Diagram") +
    fig("fig61-2-venn.png", 2, "A Venn diagram of the sports played by 30 students: F is football and B is basketball.",
        "A rectangle labelled U for 30 students containing two overlapping circles, F for football and B for basketball. The number in F only is 12, in both is 5, in B only is 8, and outside both circles is 5.", 640) +
    p("A Venn diagram shows how many items are in each region. Divide by the total number in the universal set.") +
    worked(5, p("One of the 30 students in Figure 61.2 is chosen at random. Find the probability that the student plays (a) both sports, (b) football, (c) neither sport. (d) (Extended) Find P(F′)."),
           p("(a) 5/30 = <strong>1/6</strong>.") +
           p("(b) 12 + 5 = 17, so <strong>17/30</strong>.") +
           p("(c) 5/30 = <strong>1/6</strong>.") +
           p("(d) P(F′) = 1 − 17/30 = <strong>13/30</strong> (the 8 + 5 students outside F).") +
           p("Check: 12 + 5 + 8 + 5 = 30 ✓.", "color:#4A5568;")) +
    note("Take care", "&ldquo;Plays football&rdquo; includes the students who play both: add every number inside the circle F."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;There are two outcomes, win or lose, so the probability of winning is ½.&rdquo;",
     "The formula only works when the outcomes are <strong>equally likely</strong>. Winning and losing usually are not."),
    ("&ldquo;A coin has landed on heads five times, so tails is more likely next.&rdquo;",
     "A fair coin has no memory. The probability of tails is still <strong>½</strong> on every throw.")])

apps = applications([
    ("Weather forecasting", "&ldquo;A 70% chance of rain&rdquo; is a probability; the chance of a dry day is 30%."),
    ("Games and lotteries", "Prize odds are found by counting winning outcomes out of all outcomes."),
    ("Medicine", "Doctors compare the probability that a treatment works with the risk of side effects."),
    ("Insurance", "Premiums are set from the probability of an accident or claim.")])

summ = summary([
    "Probabilities lie from 0 (impossible) to 1 (certain); write them as fractions, decimals or percentages.",
    "For equally likely outcomes: probability = favourable outcomes ÷ total outcomes.",
    "Probability of not A = 1 − probability of A; Extended notation P(A′) = 1 − P(A).",
    "The probabilities of all possible outcomes add up to 1.",
    "From a Venn diagram or table, divide the number in the region by the total."])

prac = practice([
    (p("A fair coin is tossed. What is the probability of getting tails?"), "<strong>½</strong>"),
    (p("A bag contains 4 green apples and 6 red apples. One apple is picked at random. What is the probability that it is green?"), "4/10 = <strong>2/5</strong>"),
    (p("A fair dice is rolled. What is the probability of rolling a number less than 3?"), "2/6 = <strong>1/3</strong>"),
    (p("The probability of winning a prize in a raffle is 0.15. What is the probability of not winning a prize?"), "1 − 0.15 = <strong>0.85</strong>"),
    (p("A fair spinner has 8 equal sections numbered 1 to 8. What is the probability of spinning an even number?"), "4/8 = <strong>½</strong>")])

book = bookrefs([{'section': 'Section 10.1 <em>Simple probability</em>', 'pages': '366&ndash;369', 'examples': 'Worked example on page 367', 'exercise': 'Section 10.1, Exercise 1 (page 368)'},
                 {'section': 'Section 10.5 <em>Probability from Venn diagrams</em>', 'pages': '378&ndash;380', 'examples': 'Worked example on page 378', 'exercise': 'Section 10.5, Exercise 5 (page 379)'}])
res = resources(book, "C8.1/E8.1", "29 (Core) and 54 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 62: Relative and Expected Frequencies",
                     "Next you will estimate probabilities from experiments and predict how often an event will happen.")]
HTML = lesson(N, "Introduction to Probability", "Topic 8: Probability &middot; Lesson 61", parts)
