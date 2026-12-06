import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 63
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 63.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="8.3", name="Probability of combined events", page="29 (Core) and 54 (Extended)",
    core=[("Calculate the probability of combined events using, where appropriate: sample space diagrams, Venn diagrams and tree diagrams.", "Combined events will only be with replacement. Venn diagrams will be limited to two sets. In tree diagrams, outcomes will be written at the end of the branches and probabilities by the side of the branches.")],
    ext=[("Combined events with or without replacement.", "The notation P(A ∩ B) and P(A ∪ B) may be used in the context of Venn diagrams.")])],
    p("You need Lesson 61 (probability of a single event), Lesson 2 (Venn diagrams) and Lesson 4 (multiplying and adding fractions). You should also know:") +
    ul(["that the probabilities of all outcomes add up to 1", "how to simplify fractions such as 6/36"]))

intro = card(h2("Introduction") +
    p("Many questions involve two things happening: two dice, two coins, or two balls taken from a bag. These are <strong>combined events</strong>.") +
    p("The trick is to list every possible outcome in an organised way, so that none is missed or counted twice. You will use three tools: <strong>sample space diagrams</strong>, <strong>Venn diagrams</strong> and <strong>tree diagrams</strong>."))

s1 = card(h2("1. Sample Space Diagrams") +
    p("A sample space diagram lists every outcome of two events in a table or a list. When the outcomes are equally likely, count the ones you want.") +
    worked(1, p("Two fair coins are tossed. Find the probability of getting at least one head."),
           p("Outcomes: HH, HT, TH, TT, which are 4 equally likely outcomes.") +
           p("At least one head: HH, HT, TH, so the probability is <strong>3/4</strong>.") +
           p("Check: the only other outcome is TT, with probability 1/4, and 3/4 + 1/4 = 1 ✓.", "color:#4A5568;")) +
    fig("fig63-1-sample-space.png", 1, "Sample space for the total of two dice. Six of the 36 equally likely cells give a total of 7.",
        "A 6 by 6 table with the first dice down the side and the second dice across the top. Each cell holds the total, from 2 to 12. The six cells with a total of 7, on the diagonal from top right to bottom left, are shaded orange.", 640) +
    worked(2, p("Two fair dice are rolled and the scores are added. Find the probability that the total is 7."),
           p("From Figure 63.1 there are 36 equally likely outcomes, and 6 of them give 7.") +
           p("Probability = 6/36 = <strong>1/6</strong>.") +
           p("Check: 7 is the most common total; every other total appears 5 times or fewer ✓.", "color:#4A5568;")) +
    worked(3, p("A spinner numbered 1 to 4 is spun and a coin is tossed. Find the probability of an even number and a head."),
           p("Outcomes: 1H, 1T, 2H, 2T, 3H, 3T, 4H, 4T, which are 8 outcomes. Even and head: 2H, 4H.") +
           p("Probability = 2/8 = <strong>1/4</strong>.") +
           p("Check: ½ (even) × ½ (head) = ¼ ✓.", "color:#4A5568;")))

s2 = card(h2("2. Venn Diagrams") +
    p("Fill in the overlap first, then the rest of each circle, then the region outside. Extended: A ∩ B means A <strong>and</strong> B (the overlap); A ∪ B means A <strong>or</strong> B or both (everything inside the circles).") +
    worked(4, p("In a class of 30 students, 18 like maths, 15 like science and 8 like both. A student is chosen at random. Find the probability that the student likes maths or science (or both)."),
           p("Both: 8. Maths only: 18 − 8 = 10. Science only: 15 − 8 = 7. Neither: 30 − 10 − 8 − 7 = 5.") +
           p("Maths or science: 10 + 8 + 7 = 25, so the probability is 25/30 = <strong>5/6</strong>.") +
           p("Extended: P(M ∪ S) = 5/6 and P(M ∩ S) = 8/30 = 4/15.") +
           p("Check: 18 + 15 = 33 counts the 8 in the overlap twice; 33 − 8 = 25 ✓.", "color:#4A5568;")) +
    note("Take care", "Do not just add 18 and 15. Students who like both would be counted twice."))

s3 = card(h2("3. Tree Diagrams With Replacement") +
    p("Write the outcomes at the ends of the branches and the probabilities beside them. The probabilities on each pair of branches add up to 1.") +
    ul(["<strong>Multiply</strong> along the branches for &ldquo;this <strong>and</strong> then that&rdquo;.",
        "<strong>Add</strong> the results of different routes for &ldquo;this route <strong>or</strong> that route&rdquo;."]) +
    fig("fig63-2-tree-with-replacement.png", 2, "Two balls are taken from a bag of 3 red and 2 blue, with the first ball put back. The second-stage probabilities do not change.",
        "A tree diagram. The first ball is R with 3/5 or B with 2/5. From each, the second ball is R with 3/5 or B with 2/5. The four results are RR 9/25, RB 6/25, BR 6/25 and BB 4/25.", 640) +
    worked(5, p("A bag holds 3 red and 2 blue balls. A ball is taken, put back, and a second ball is taken (Figure 63.2). Find (a) P(both red), (b) P(one of each colour)."),
           p("(a) 3/5 × 3/5 = <strong>9/25</strong>.") +
           p("(b) RB or BR: 6/25 + 6/25 = <strong>12/25</strong>.") +
           p("Check: 9/25 + 6/25 + 6/25 + 4/25 = 25/25 = 1 ✓.", "color:#4A5568;")))

s4 = card(h2("4. Without Replacement (Extended)") +
    p("If the first item is <strong>not</strong> put back, there is one fewer item for the second pick, and the second-stage probabilities change.") +
    fig("fig63-3-tree-without-replacement.png", 3, "The same bag, but the first ball is not put back. There are now only 4 balls for the second pick.",
        "A tree diagram. The first ball is R with 3/5 or B with 2/5. After R, the second ball is R with 2/4 or B with 2/4. After B, the second ball is R with 3/4 or B with 1/4. Results: RR 6/20, RB 6/20, BR 6/20, BB 2/20.", 640) +
    worked(6, p("A bag holds 3 red and 2 blue balls. Two balls are taken without replacement (Figure 63.3). Find (a) P(both red), (b) P(both the same colour)."),
           p("(a) 3/5 × 2/4 = 6/20 = <strong>3/10</strong>.") +
           p("(b) RR or BB: 6/20 + 2/20 = 8/20 = <strong>2/5</strong>.") +
           p("Check: 6/20 + 6/20 + 6/20 + 2/20 = 1 ✓.", "color:#4A5568;")) +
    note("Take care", "After a red is taken, the bag has 2 red out of 4. Both the top and the bottom of the fraction change."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;With two coins there are three outcomes (two heads, two tails, one of each), so P(one of each) = 1/3.&rdquo;",
     "The equally likely outcomes are HH, HT, TH and TT. One of each happens in two ways, so P = <strong>2/4 = 1/2</strong>."),
    ("&ldquo;On a tree diagram, add along the branches.&rdquo;",
     "<strong>Multiply</strong> along a route (A and then B). <strong>Add</strong> only when combining different routes (this or that).")])

apps = applications([
    ("Games", "Board games with two dice depend on the probabilities of each total; 7 is the most likely."),
    ("Genetics", "The chance of a child inheriting a trait from two parents is found with a two-stage tree or grid."),
    ("Quality control", "The probability that two items taken from a batch are both faulty is a without-replacement problem."),
    ("Surveys", "Venn diagrams show overlaps, such as people who use two different apps.")])

summ = summary([
    "List outcomes systematically: a sample space diagram for two dice, coins or spinners.",
    "In a Venn diagram, fill in the overlap first; do not count it twice.",
    "Tree diagrams: multiply along branches (and), add between routes (or).",
    "Each pair of branches adds to 1, and all final results add to 1.",
    "Extended: without replacement, the second-stage probabilities change; ∩ means and, ∪ means or."])

prac = practice([
    (p("Two fair coins are tossed. Find the probability of two tails."), "<strong>1/4</strong>"),
    (p("Two fair dice are rolled. Find the probability of a double (both dice show the same number)."), "6/36 = <strong>1/6</strong>"),
    (p("A box contains 5 red pens and 3 blue pens. A pen is taken at random and replaced, then a second pen is taken. Find the probability of a red pen and then a blue pen."), "5/8 × 3/8 = <strong>15/64</strong>"),
    (p("Of 40 people, 22 drink tea, 15 drink coffee and 6 drink both. One person is chosen at random. Find the probability that they drink neither."), "Tea or coffee: 16 + 6 + 9 = 31; neither 9, so <strong>9/40</strong>"),
    (p("(Extended) A bag holds 4 green and 6 yellow sweets. Two are taken without replacement. Find the probability that both are green."), "4/10 × 3/9 = 12/90 = <strong>2/15</strong>")])

book = bookrefs([{'section': 'Section 10.3 <em>Exclusive and independent events</em>', 'pages': '372&ndash;373', 'examples': 'Worked example on page 372', 'exercise': 'Section 10.3, Exercise 3 (page 373)'},
                 {'section': 'Section 10.4 <em>Tree diagrams</em>', 'pages': '374&ndash;377', 'examples': 'Worked example on page 374', 'exercise': 'Section 10.4, Exercise 4 (page 374)'},
                 {'section': 'Section 10.5 <em>Probability from Venn diagrams</em>', 'pages': '378&ndash;380', 'examples': 'Worked example on page 378', 'exercise': 'Section 10.5, Exercise 5 (page 379)'}])
res = resources(book, "C8.3/E8.3", "29 (Core) and 54 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 64: Conditional Probability",
                     "Next (Extended) you will find probabilities when you already know that one event has happened.")]
HTML = lesson(N, "Probability of Combined Events", "Topic 8: Probability &middot; Lesson 63", parts)
