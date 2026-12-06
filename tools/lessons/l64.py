import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 64
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 64.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="8.4", name="Conditional probability", page="54 (Extended)",
    core=[],
    ext=[("Calculate conditional probability using Venn diagrams, tree diagrams and tables.", "Knowledge of notation, P(A|B), and formulas relating to conditional probability is not required.")],
    extra_note="C8.4 is Extended content only.")],
    p("You need Lesson 63 (Venn diagrams and tree diagrams, with and without replacement). You should also know:") +
    ul(["how to read totals from a two-way table", "how to divide one fraction by another, or simplify a fraction such as 15/45"]))

intro = card(h2("Introduction") +
    p("Sometimes you are told something has <strong>already happened</strong>. &ldquo;A student is chosen at random. <em>Given that</em> she is a girl, what is the probability that she plays the piano?&rdquo; This is <strong>conditional probability</strong>.") +
    p("The key idea: the information you are given <strong>shrinks the list of possible outcomes</strong>. You only count inside the group you have been told about. You do not need any special notation or formula for the exam."))

s1 = card(h2("1. Conditional Probability From a Venn Diagram") +
    fig("fig64-1-venn-given.png", 1, "50 students: F is football and B is basketball. Given that a student likes basketball, only the 30 students in circle B are possible.",
        "A Venn diagram for 50 students. Football only 10, both 10, basketball only 20, neither 10. Circle B is shaded orange, and the note says that given B, only the 30 students in the shaded circle count.", 640) +
    worked(1, p("50 students were asked about sports: 20 like football, 30 like basketball and 10 like both (Figure 64.1). A student who likes basketball is chosen at random. What is the probability that this student also likes football?"),
           p("Given basketball: the new total is 30 (the shaded circle).") +
           p("Of these, 10 also like football. Probability = 10/30 = <strong>1/3</strong>.") +
           p("Check: without the condition the answer would be 20/50 = 2/5, a different number, because the group has changed ✓.", "color:#4A5568;")) +
    note("Take care", "Divide by the number in the <strong>given</strong> group (30), not by the whole total (50)."))

s2 = card(h2("2. Conditional Probability From a Table") +
    table(["", "Coffee", "Tea", "Total"], [["Male", "40", "15", "55"], ["Female", "30", "15", "45"], ["Total", "70", "30", "100"]]) +
    worked(2, p("The table shows the drink preferences of 100 people. A person is chosen at random. Given that the person is female, find the probability that she prefers tea."),
           p("Given female: use only the Female row, total 45.") +
           p("Tea in that row: 15. Probability = 15/45 = <strong>1/3</strong>.") +
           p("Check: 15/45 + 30/45 = 1, covering every female ✓.", "color:#4A5568;")) +
    worked(3, p("For the same table, given that the person prefers tea, find the probability that the person is male."),
           p("Given tea: use the Tea column, total 30. Male: 15.") +
           p("Probability = 15/30 = <strong>1/2</strong>.") +
           p("Check: this is different from Worked Example 2, because the given group is different ✓.", "color:#4A5568;")))

s3 = card(h2("3. Conditional Probability From a Tree Diagram") +
    fig("fig64-2-tree.png", 2, "Two apples are taken without replacement from 5 red and 3 green. The second-stage branches are already conditional probabilities.",
        "A tree diagram. The first apple is R with 5/8 or G with 3/8. After R, the second apple is R with 4/7 or G with 3/7. After G, the second apple is R with 5/7 or G with 2/7. Results: RR 20/56, RG 15/56, GR 15/56, GG 6/56.", 640) +
    p("On a without-replacement tree, each second-stage branch already tells you the probability <strong>given</strong> what happened first.") +
    worked(4, p("5 red and 3 green apples are in a bag. Two are taken at random without replacement (Figure 64.2). Given that the first apple is red, what is the probability that the second is green?"),
           p("After a red is taken, 7 apples are left and 3 are green. Read the branch: <strong>3/7</strong>.") +
           p("Check: 4/7 + 3/7 = 1 for the two branches after red ✓.", "color:#4A5568;")))

s4 = card(h2("4. Harder Questions: Working Backwards") +
    p("If the condition is about the <strong>second</strong> pick or about both picks together, use the tree&rsquo;s final results:") +
    ul(["find the total probability of the given condition (add the routes that fit it);",
        "find the probability of the routes that fit the condition <strong>and</strong> the event you want;",
        "divide the second by the first."]) +
    worked(5, p("For the apples in Figure 64.2, given that the second apple is green, find the probability that the first apple was red."),
           p("Second green: RG or GG = 15/56 + 6/56 = 21/56.") +
           p("First red and second green: RG = 15/56.") +
           p("Probability = 15/56 ÷ 21/56 = 15/21 = <strong>5/7</strong>.") +
           p("Check: given second green, first green has probability 6/21 = 2/7, and 5/7 + 2/7 = 1 ✓.", "color:#4A5568;")) +
    note("Tip", "Because every result on the tree has the same denominator (56), you can divide the numerators: 15 out of 21."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Given that she is female, P(tea) = 15/100.&rdquo;",
     "15/100 is the probability of <strong>female and tea</strong>. Given female, the total becomes the 45 females: 15/45 = 1/3."),
    ("&ldquo;On a tree, the conditional probability is found by multiplying along the branches.&rdquo;",
     "Multiplying gives the probability of <strong>both</strong> events. The conditional probability is either read from a second-stage branch, or found by dividing as in Section 4.")])

apps = applications([
    ("Medical testing", "Given a positive test result, what is the chance the patient really has the illness?"),
    ("Insurance", "The chance of a claim given that a driver is under 25 is used to set prices."),
    ("Spam filters", "Email software estimates the probability a message is spam given the words it contains."),
    ("Weather", "The chance of rain tomorrow given that it rained today is higher than on an average day.")])

summ = summary([
    "Conditional probability: the probability of an event <strong>given</strong> that another event has happened.",
    "The given information shrinks the total: count only inside the given group.",
    "Venn diagram: divide by the number in the given circle or region.",
    "Table: use only the given row or column and its total.",
    "Tree: second-stage branches are conditional; for harder questions, divide the probability of the wanted routes by the probability of the given condition."])

terms = key_terms(8, [
    ["Probability", "A number from 0 to 1 measuring how likely an event is"],
    ["Outcome / event", "A single result / one or more outcomes of an experiment"],
    ["P(A′)", "The probability that A does not happen, 1 − P(A)"],
    ["Relative frequency", "Number of times an event happens ÷ number of trials"],
    ["Expected frequency", "Probability × number of trials"],
    ["Fair / biased", "All outcomes equally likely / not equally likely"],
    ["Sample space", "A list or table of all possible outcomes"],
    ["Independent events", "Events where one does not affect the probability of the other"],
    ["With / without replacement", "The first item is / is not put back before the second is chosen"],
    ["A ∩ B / A ∪ B", "A and B (overlap) / A or B or both"],
    ["Tree diagram", "A diagram with outcomes at the ends of branches and probabilities beside them"],
    ["Conditional probability", "The probability of an event given that another event has happened"]])

prac = practice([
    (p("A box contains 3 red and 2 blue marbles. Two are drawn at random without replacement. Given that the first is red, find the probability that the second is blue."), "2 blue out of the 4 left: <strong>1/2</strong>"),
    (p("In a class of 30, 15 play football, 12 play basketball and 5 play both. A basketball player is chosen at random. Find the probability that this student also plays football."), "<strong>5/12</strong>"),
    (p("A school has 30 boys and 30 girls. 15 boys and 10 girls play the guitar. A guitar player is chosen at random. Find the probability that this student is a boy."), "15/25 = <strong>3/5</strong>"),
    (p("Use Figure 64.1. A student who likes football is chosen at random. Find the probability that this student also likes basketball."), "10/20 = <strong>1/2</strong>"),
    (p("Use Figure 64.2. Given that the two apples are the same colour, find the probability that both are green."), "GG ÷ (RR + GG) = 6/26 = <strong>3/13</strong>")])

book = bookrefs([{'section': 'Section 10.6 <em>Conditional probability</em>', 'pages': '381&ndash;383', 'examples': 'Worked example on page 381', 'exercise': 'Section 10.6, Exercise 6 (page 382)'}])
res = resources(book, "E8.4", "54 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Lesson 65: Classifying and Interpreting Statistical Data",
                     "This lesson ends Topic 8: Probability, and the Topic 8 quiz comes before Lesson 65. Topic 9 begins with types of data and how to read tables and charts.")]
HTML = lesson(N, "Conditional Probability", "Topic 8: Probability &middot; Lesson 64", parts)
