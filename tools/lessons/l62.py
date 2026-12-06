import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 62
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 62.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="8.2", name="Relative and expected frequencies", page="29 (Core) and 54 (Extended)",
    core=[("Understand relative frequency as an estimate of probability.", "e.g. use results of experiments with a spinner to estimate the probability of a given outcome."),
          ("Calculate expected frequencies.", "e.g. use probability to estimate an expected value from a population. Includes understanding what is meant by fair, bias and random.")],
    ext=[("Same as Core.", "")],
    extra_note="C8.2 and E8.2 have the same wording.")],
    p("You need Lesson 61 (probability of a single event) and Lesson 13 (percentages). You should also know:") +
    ul(["how to divide to get a decimal, e.g. 12 ÷ 50 = 0.24", "how to multiply a number by a fraction, e.g. ⅙ × 60 = 10"]))

intro = card(h2("Introduction") +
    p("For a fair coin we can work out that the probability of heads is ½. But what is the probability that a drawing pin lands point up, or that a biased dice shows a 6? There is no way to count equally likely outcomes, so we do an <strong>experiment</strong> and use the results.") +
    p("In this lesson you will estimate probabilities from experiments, and go the other way: use a probability to predict how many times something should happen."))

s1 = card(h2("1. Relative Frequency") +
    formula("relative frequency = number of times the event happens ÷ total number of trials") +
    p("Relative frequency is an <strong>estimate</strong> of probability. The more trials, the more reliable the estimate.") +
    fig("fig62-1-relative-frequency.png", 1, "The relative frequency of heads for a fair coin, recorded after every toss. It varies a lot at first, then settles close to 0.5.",
        "A line graph of the relative frequency of heads against the number of tosses from 0 to 500. The line jumps between about 0.6 and 1 in the first 20 tosses, then settles and stays close to a red dashed line at 0.5, ending at 0.52 after 500 tosses.", 760) +
    worked(1, p("A coin is tossed 100 times and lands on heads 52 times. Find the relative frequency of heads."),
           p("52 ÷ 100 = <strong>0.52</strong>. This is the estimate of the probability of heads.") +
           p("Check: 0.52 is close to ½, so the coin may well be fair ✓.", "color:#4A5568;")))

s2 = card(h2("2. Fair, Biased and Random") +
    ul(["<strong>Fair</strong>: every outcome is equally likely (a fair dice, a fair spinner).",
        "<strong>Biased</strong>: some outcomes are more likely than others.",
        "<strong>Random</strong>: chosen with no pattern, so every item has the same chance of being chosen."]) +
    fig("fig62-2-spinner.png", 2, "Results of spinning a four-colour spinner 50 times. A fair spinner would give about 12.5 of each colour.",
        "A bar chart of 50 spins: red 12, blue 15, green 18 and yellow 5. A dashed line at 12.5 shows the number expected for each colour if the spinner were fair.", 640) +
    worked(2, p("A spinner with four equal sections is spun 50 times: red 12, blue 15, green 18, yellow 5 (Figure 62.2). (a) Find the relative frequency of each colour. (b) Do you think the spinner is fair?"),
           p("(a) Red 12/50 = <strong>0.24</strong>; blue 15/50 = <strong>0.3</strong>; green 18/50 = <strong>0.36</strong>; yellow 5/50 = <strong>0.1</strong>.") +
           p("(b) A fair spinner gives 0.25 for each colour. Yellow (0.1) and green (0.36) are far from 0.25, so the spinner <strong>may be biased</strong>. To be more sure, spin it many more times.") +
           p("Check: 0.24 + 0.3 + 0.36 + 0.1 = 1 ✓.", "color:#4A5568;")) +
    note("Take care", "A small experiment cannot prove that something is biased. Say &ldquo;it may be biased&rdquo; and suggest more trials."))

s3 = card(h2("3. Expected Frequency") +
    formula("expected frequency = probability × number of trials") +
    worked(3, p("A fair dice is rolled 60 times. How many sixes would you expect?"),
           p("⅙ × 60 = <strong>10</strong>.") +
           p("Check: each of the six numbers is expected 10 times, and 6 × 10 = 60 ✓.", "color:#4A5568;")) +
    worked(4, p("A bag contains 5 red marbles and 3 blue marbles. A marble is taken at random and replaced. This is done 40 times. How many times would you expect a red marble?"),
           p("Probability of red = 5/8. Expected number = 5/8 × 40 = <strong>25</strong>.") +
           p("Check: expected blue = 3/8 × 40 = 15, and 25 + 15 = 40 ✓.", "color:#4A5568;")) +
    note("Take care", "The expected frequency is what you would get &ldquo;on average&rdquo;. In a real experiment you will usually get a number close to it, not exactly it."))

s4 = card(h2("4. Estimating from Experiments and Populations") +
    worked(5, p("A biased coin is tossed 100 times and lands on heads 60 times. (a) Estimate the probability of heads. (b) The coin is tossed 500 times. How many heads would you expect?"),
           p("(a) 60/100 = <strong>0.6</strong>.") +
           p("(b) 0.6 × 500 = <strong>300</strong>.") +
           p("Check: 300 out of 500 is the same proportion as 60 out of 100 ✓.", "color:#4A5568;")) +
    worked(6, p("The probability that a student in a city is left-handed is 0.12. A school in the city has 850 students. Estimate how many are left-handed."),
           p("0.12 × 850 = <strong>102</strong> students.") +
           p("Check: 10% of 850 is 85, so 12% should be a little more than 85 ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A fair dice rolled 60 times will give exactly 10 sixes.&rdquo;",
     "10 is the <strong>expected</strong> number. The actual number varies, for example 7 or 13, but it is usually close to 10."),
    ("&ldquo;The relative frequency after 10 trials is as good as after 1000.&rdquo;",
     "<strong>More trials</strong> give a more reliable estimate. With 10 trials the relative frequency can be far from the true probability (Figure 62.1).")])

apps = applications([
    ("Quality control", "A factory tests a sample of products; the relative frequency of faults estimates the fault rate."),
    ("Medicine", "The probability of a side effect is estimated from the results of clinical trials."),
    ("Insurance and planning", "Expected numbers of claims or patients are found from probability × population."),
    ("Sport", "A player&rsquo;s success rate (e.g. 45 penalties scored out of 50) is a relative frequency.")])

summ = summary([
    "Relative frequency = times the event happens ÷ number of trials; it estimates probability.",
    "More trials give a more reliable estimate.",
    "Fair: equally likely outcomes. Biased: not equally likely. Random: no pattern, equal chance of being chosen.",
    "Expected frequency = probability × number of trials (or population size).",
    "Expected frequency is an average prediction, not an exact result."])

prac = practice([
    (p("A dice is rolled 200 times and shows a 6 on 41 of them. Find the relative frequency of a 6."), "41/200 = <strong>0.205</strong>"),
    (p("The probability that a spinner lands on red is 0.35. It is spun 80 times. How many times would you expect red?"), "0.35 × 80 = <strong>28</strong>"),
    (p("A fair dice is rolled 300 times. How many times would you expect a number greater than 4?"), "2/6 × 300 = <strong>100</strong>"),
    (p("Ali tosses a coin 20 times and Bea tosses the same coin 500 times. Whose relative frequency of heads is the better estimate of the probability? Why?"), "<strong>Bea&rsquo;s</strong>, because she did more trials"),
    (p("A drawing pin lands point up 132 times in 400 throws. (a) Estimate the probability that it lands point up. (b) How many times would you expect it to land point up in 1000 throws?"), "(a) 132/400 = <strong>0.33</strong>; (b) 0.33 × 1000 = <strong>330</strong>")])

book = bookrefs([{'section': 'Section 10.2 <em>Relative frequency</em>', 'pages': '370&ndash;371', 'examples': '', 'exercise': 'Section 10.2, Exercise 2 (page 371)'}])
res = resources(book, "C8.2/E8.2", "29 (Core) and 54 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 63: Probability of Combined Events",
                     "Next you will find probabilities for two events, using sample spaces, Venn diagrams and tree diagrams.")]
HTML = lesson(N, "Relative and Expected Frequencies", "Topic 8: Probability &middot; Lesson 62", parts)
