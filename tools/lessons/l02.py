import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 2
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 2.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.2", name="Sets", page="13 (Core) and 32 (Extended)",
    core=[("Understand and use set language, notation and Venn diagrams to describe sets.",
           "Venn diagrams are limited to two sets. Notation: n(A) number of elements in set A; A′ complement of set A; U universal set; A ∪ B union of A and B; A ∩ B intersection of A and B. Example definitions of sets: A = {x : x is a natural number}, B = {a, b, c, …}, C = {x : a ≤ x ≤ b}.")],
    ext=[("Understand and use set language, notation and Venn diagrams to describe sets <strong>and represent relationships between sets</strong>.",
          "Venn diagrams are limited to two or three sets. Extra notation: ∈ &lsquo;&hellip; is an element of &hellip;&rsquo;; ∉ &lsquo;&hellip; is not an element of &hellip;&rsquo;; ∅ the empty set; A ⊆ B A is a subset of B; A ⊈ B A is not a subset of B. Extra example: B = {(x, y) : y = mx + c}.")],
    extra_note="In the syllabus the universal set is printed as a script capital E; this lesson writes it as U.")],
    p("You need Lesson 1 (types of number), because many sets are described by words such as prime, factor, multiple and square. You should also be able to:") +
    ul(["list the factors and multiples of a number up to about 50",
        "read inequality signs such as &lt;, ≤, &gt; and ≥ (Lesson 5 revises them)"]))

intro = card(h2("Introduction") +
    p("A <strong>set</strong> is a well-defined collection of different objects, called its <strong>elements</strong> or members. &ldquo;Well-defined&rdquo; means that for any object you can say for certain whether it belongs: {prime numbers less than 20} is a set, but {large numbers} is not.") +
    p("Sets let you sort things by the properties they share and then ask how the groups overlap: which students study both French and Spanish, which numbers are both even and factors of 12. A <strong>Venn diagram</strong> shows these overlaps as a picture, and turns many counting problems into simple arithmetic.") +
    p("In this lesson you will learn the language and symbols of sets, draw and read Venn diagrams for two sets and (Extended) three sets, and use them to solve problems. These ideas come back in probability (Topic 8), where Venn diagrams are used to find probabilities."))

s1 = card(h2("1. Set Language and Notation") +
    p("Sets are written with curly brackets. A set can be given by <strong>listing</strong> its elements, by a <strong>description</strong> in words, or in <strong>set-builder notation</strong>, which gives a rule that every element obeys.") +
    table(["Way of writing", "Example", "Read as"], [
        ["List", "D = {a, e, i, o, u}", "D is the set containing a, e, i, o and u"],
        ["Description", "E = {even numbers between 1 and 9}", "E = {2, 4, 6, 8}"],
        ["Set-builder", "C = {x : 2 ≤ x ≤ 5}", "the set of all x such that x is between 2 and 5 inclusive"],
        ["Set-builder (E)", "L = {(x, y) : y = 2x + 1}", "the set of all points (x, y) on the line y = 2x + 1"]]) +
    p("The table below gives every symbol in the syllabus. Rows marked (E) are Extended only.") +
    table(["Symbol", "Meaning", "Example, with A = {2, 4, 6, 8}"], [
        ["n(A)", "the number of elements in set A", "n(A) = 4"],
        ["U", "the <strong>universal set</strong>: everything being considered in the question", "U = {1, 2, 3, &hellip;, 10}"],
        ["A′", "the <strong>complement</strong> of A: elements of U that are not in A", "A′ = {1, 3, 5, 7, 9, 10}"],
        ["A ∪ B", "the <strong>union</strong>: elements in A or B or both", "{2, 4} ∪ {4, 5} = {2, 4, 5}"],
        ["A ∩ B", "the <strong>intersection</strong>: elements in both A and B", "{2, 4} ∩ {4, 5} = {4}"],
        ["∈ (E)", "&hellip; is an element of &hellip;", "6 ∈ A"],
        ["∉ (E)", "&hellip; is not an element of &hellip;", "5 ∉ A"],
        ["∅ (E)", "the <strong>empty set</strong>, with no elements", "{odd numbers in A} = ∅"],
        ["⊆ (E)", "is a <strong>subset</strong> of: every element of the first set is in the second", "{2, 8} ⊆ A"],
        ["⊈ (E)", "is not a subset of", "{2, 3} ⊈ A, because 3 ∉ A"]]) +
    p("Memory aids help: an <strong>intersection</strong> is where two roads cross, so A ∩ B is the overlap; a <strong>union</strong> joins two groups together, so A ∪ B is everything in either; the symbol ∪ looks like a cup that holds both sets.") +
    note("Take care", "List each element <strong>once</strong>: {2, 4} ∪ {4, 5} is {2, 4, 5}, not {2, 4, 4, 5}. The empty set is ∅ or { }, never {0} (that set has one element, 0) and never {∅}. Every set is a subset of itself, and ∅ is a subset of every set.") +
    worked(1, p("A = {x : x is an integer, −2 ≤ x &lt; 3} and L = {(x, y) : y = 2x + 1}.") +
              p("(a) List the elements of A and write down n(A). &nbsp;(b) Is 3 ∈ A? &nbsp;(c) Is {0, 2} ⊆ A? &nbsp;(d) Which of the points (3, 7) and (−1, 1) are elements of L?"),
           p("(a) The integers from −2 up to, but not including, 3: <strong>A = {−2, −1, 0, 1, 2}</strong>, so <strong>n(A) = 5</strong>.") +
           p("(b) x &lt; 3, so 3 is not included: <strong>No, 3 ∉ A</strong>.") +
           p("(c) 0 and 2 are both in A, so <strong>yes, {0, 2} ⊆ A</strong>.") +
           p("(d) For (3, 7): 2 × 3 + 1 = 7 ✓, so (3, 7) ∈ L. For (−1, 1): 2 × (−1) + 1 = −1 ≠ 1, so (−1, 1) ∉ L. <strong>Only (3, 7)</strong>.") +
           p("Check: ≤ includes the end value and &lt; does not, so −2 is in A and 3 is not.", "color:#4A5568;")))

s2 = card(h2("2. Venn Diagrams for Two Sets") +
    p("A Venn diagram draws the universal set as a rectangle and each set as a circle inside it. Overlapping circles make four regions: in A only, in both, in B only, and in neither. Fill the diagram from the <strong>middle outwards</strong>: the intersection first, then each circle, then the outside.") +
    worked(2, p("U = {x : x is an integer, 1 ≤ x ≤ 12}, A = {multiples of 2} and B = {factors of 12}.") +
              p("(a) Draw a Venn diagram to show this information. &nbsp;(b) List the elements of (i) A ∩ B, (ii) A ∪ B, (iii) A′, (iv) A ∩ B′. &nbsp;(c) Find n((A ∪ B)′)."),
           p("A = {2, 4, 6, 8, 10, 12} and B = {1, 2, 3, 4, 6, 12}.") +
           p("(a) In both: 2, 4, 6, 12. A only: 8, 10. B only: 1, 3. Neither: 5, 7, 9, 11 (Figure 2.1).") +
           p("(b) (i) <strong>A ∩ B = {2, 4, 6, 12}</strong> &nbsp;(ii) <strong>A ∪ B = {1, 2, 3, 4, 6, 8, 10, 12}</strong> &nbsp;(iii) <strong>A′ = {1, 3, 5, 7, 9, 11}</strong> &nbsp;(iv) in A but not in B: <strong>A ∩ B′ = {8, 10}</strong>.") +
           p("(c) (A ∪ B)′ = {5, 7, 9, 11}, so <strong>n((A ∪ B)′) = 4</strong>.") +
           p("Check: the four regions hold 4 + 2 + 2 + 4 = 12 numbers, which is n(U).", "color:#4A5568;")) +
    fig("fig2-1-venn-example.png", 1, "The Venn diagram for Worked Example 2. Every element of U appears exactly once.",
        "A rectangle labelled U containing two overlapping circles A and B. The overlap contains 2, 4, 6 and 12. A only contains 8 and 10. B only contains 1 and 3. Outside both circles are 5, 7, 9 and 11.", 620) +
    h3("Shading regions") +
    p("Exam questions often ask you to shade a region, or to use set notation to describe a shaded region. Figure 2.2 shows the four you will meet most.") +
    fig("fig2-2-shaded-regions.png", 2, "Shaded regions: A ∩ B (the overlap), A ∪ B (both whole circles), A′ (everything outside A) and A ∩ B′ (A only).",
        "Four Venn diagrams of two sets A and B. First: only the overlap is shaded, labelled A intersection B. Second: both circles are shaded, labelled A union B. Third: everything outside circle A is shaded, including the part of B outside A, labelled A complement. Fourth: only the part of A outside B is shaded, labelled A intersection B complement.", 700) +
    h3("Describing sets in words") +
    worked(3, p("U = {students in a school}, A = {students who live in the town} and B = {students who speak Bengali}.") +
              p("Describe in words the students in (a) A ∩ B, (b) A ∪ B, (c) (A ∪ B)′."),
           p("(a) <strong>Students who live in the town and speak Bengali.</strong>") +
           p("(b) <strong>Students who live in the town or speak Bengali, or both.</strong>") +
           p("(c) <strong>Students who do not live in the town and do not speak Bengali.</strong>") +
           p("Check: ∩ translates as &ldquo;and&rdquo;, ∪ as &ldquo;or (or both)&rdquo;, and ′ as &ldquo;not&rdquo;.", "color:#4A5568;")) +
    h3("Counting problems") +
    p("When a question gives <strong>numbers of elements</strong> rather than the elements themselves, write the number in each region. If the overlap is unknown, call it x and use the total.") +
    formula("n(A ∪ B) = n(A) + n(B) − n(A ∩ B)", "Adding n(A) and n(B) counts the overlap twice, so subtract it once.") +
    worked(4, p("In a class of 30 students, 18 play football, 15 play basketball and 6 play neither sport.") +
              p("(a) Find the number of students who play both sports. &nbsp;(b) Find the number who play exactly one sport."),
           p("(a) Let x play both. Then 18 − x play football only and 15 − x play basketball only.") +
           p("(18 − x) + x + (15 − x) + 6 = 30, so 39 − x = 30 and <strong>x = 9</strong>.") +
           p("(b) Football only 18 − 9 = 9; basketball only 15 − 9 = 6; exactly one sport: 9 + 6 = <strong>15 students</strong>.") +
           p("Check: 9 + 9 + 6 + 6 = 30 ✓.", "color:#4A5568;")) +
    note("Take care", "&ldquo;18 play football&rdquo; means the <strong>whole</strong> football circle holds 18, including those who also play basketball. Do not write 18 in the football-only region."))

s3 = card(h2("3. Venn Diagrams for Three Sets (Extended)") +
    p("Three overlapping circles make eight regions. Fill them in this order: the centre (all three), then the three &ldquo;two only&rdquo; regions, then the three &ldquo;one only&rdquo; regions, then the outside.") +
    worked(5, p("Forty students were asked which drinks they like: tea (T), coffee (C) and juice (J).") +
              p("3 like all three; 8 like tea and coffee; 6 like coffee and juice; 5 like tea and juice; 20 like tea; 17 like coffee; 15 like juice.") +
              p("(a) Complete a Venn diagram. &nbsp;(b) How many students like none of the drinks? &nbsp;(c) Find n(T ∩ C ∩ J′) and n(J ∩ (T ∪ C)′)."),
           p("(a) Centre: 3. Tea and coffee only: 8 − 3 = 5. Coffee and juice only: 6 − 3 = 3. Tea and juice only: 5 − 3 = 2.") +
           p("Tea only: 20 − 3 − 5 − 2 = 10. Coffee only: 17 − 3 − 5 − 3 = 6. Juice only: 15 − 3 − 3 − 2 = 7 (Figure 2.3).") +
           p("(b) Inside the circles: 10 + 6 + 7 + 5 + 3 + 2 + 3 = 36, so <strong>40 − 36 = 4</strong> like none.") +
           p("(c) T ∩ C ∩ J′ is tea and coffee but not juice: <strong>5</strong>. J ∩ (T ∪ C)′ is juice but neither tea nor coffee: <strong>7</strong>.") +
           p("Check: the eight regions add to 36 + 4 = 40 ✓.", "color:#4A5568;")) +
    fig("fig2-3-three-set-venn.png", 3, "The completed three-set Venn diagram for Worked Example 5.",
        "Three overlapping circles T, C and J in a rectangle U. Centre region 3. T and C only 5, C and J only 3, T and J only 2. T only 10, C only 6, J only 7. Outside all circles 4.", 620) +
    note("Take care", "&ldquo;8 like tea and coffee&rdquo; includes the 3 who like all three drinks, so only 8 − 3 = 5 go in the tea-and-coffee-only region. Always subtract the centre before the outer regions."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A ∪ B means the elements that are in both A and B.&rdquo;",
     "That is the <strong>intersection</strong> A ∩ B. The <strong>union</strong> A ∪ B is everything in A or B or both, so it is always at least as big as each set."),
    ("&ldquo;If 12 students like tea and 5 like tea and coffee, I write 12 in the tea circle and 5 in the overlap.&rdquo;",
     "The 12 includes the 5 in the overlap. Write 5 in the overlap and 12 − 5 = 7 in the tea-only region.")])

apps = applications([
    ("Surveys", "Market researchers use Venn diagrams to count customers who buy one product, both products or neither, and to decide which group to target."),
    ("Databases and search", "Typing &ldquo;igcse AND maths&rdquo; into a search engine returns an intersection; &ldquo;igcse OR maths&rdquo; returns a union. Database queries are built from these set operations."),
    ("Medicine", "Doctors compare the set of patients with symptom A and the set with symptom B; the intersection helps narrow down a diagnosis."),
    ("Timetabling", "A school finds students who take both Physics and Art (the intersection) so that those two lessons are never placed at the same time.")])

summ = summary([
    "A set is a well-defined collection of different elements, written in curly brackets; n(A) is the number of elements in A.",
    "U is the universal set; A′ is everything in U that is not in A.",
    "A ∩ B (intersection) is &ldquo;in both&rdquo;; A ∪ B (union) is &ldquo;in either or both&rdquo;.",
    "Extended: ∈ is an element of, ∉ is not an element of, ∅ is the empty set, ⊆ is a subset of, ⊈ is not a subset of.",
    "Set-builder notation {x : rule} describes a set by a rule, e.g. {x : 2 ≤ x ≤ 5}.",
    "Fill Venn diagrams from the middle outwards; for unknowns use x and the total n(U).",
    "n(A ∪ B) = n(A) + n(B) − n(A ∩ B)."])

prac = practice([
    (p("U = {x : x is an integer, 1 ≤ x ≤ 15}, P = {prime numbers} and Q = {odd numbers}.") +
     p("(a) List the elements of P ∩ Q. &nbsp;(b) Find n(P ∪ Q). &nbsp;(c) List the elements of P′ ∩ Q."),
     "P = {2, 3, 5, 7, 11, 13}, Q = {1, 3, 5, 7, 9, 11, 13, 15}. &nbsp;(a) {3, 5, 7, 11, 13} &nbsp;(b) 9 &nbsp;(c) {1, 9, 15}"),
    (p("A = {x : x is a factor of 12} and B = {x : x is a factor of 18}.") +
     p("(a) List the elements of A ∩ B. &nbsp;(b) Find n(A ∪ B).") +
     p("(c) State whether each statement is true or false: (i) 4 ∈ B &nbsp;(ii) {2, 3} ⊆ A ∩ B &nbsp;(iii) A ∩ B = ∅."),
     "(a) {1, 2, 3, 6} &nbsp;(b) A ∪ B = {1, 2, 3, 4, 6, 9, 12, 18}, so 8 &nbsp;(c) (i) false (ii) true (iii) false"),
    (p("There are 32 students in a class. 20 study French (F), 14 study Spanish (S) and 5 study neither language.") +
     p("(a) Find n(F ∩ S). &nbsp;(b) Find n(F ∩ S′). &nbsp;(c) What fraction of the students study exactly one of the two languages? Give your answer in its simplest form."),
     "(a) 20 + 14 + 5 − 32 = 7 &nbsp;(b) 20 − 7 = 13 &nbsp;(c) French only 13, Spanish only 7: 20/32 = <strong>5/8</strong>"),
    (p("60 students were asked whether they play football (F), hockey (H) or tennis (T).") +
     p("4 play all three; 9 play football and hockey; 7 play hockey and tennis; 8 play football and tennis; 25 play football; 20 play hockey; 22 play tennis.") +
     p("(a) Draw a Venn diagram to show this information. &nbsp;(b) How many students play none of these sports? &nbsp;(c) Find n(F ∩ H′ ∩ T′)."),
     "(a) Centre 4; F and H only 5; H and T only 3; F and T only 4; F only 12; H only 8; T only 11. &nbsp;(b) 12 + 8 + 11 + 5 + 3 + 4 + 4 = 47, so 60 − 47 = <strong>13</strong> &nbsp;(c) 12"),
    (p("n(U) = 42. In a Venn diagram of two sets A and B, the number of elements in A only is 2x, in A ∩ B is x, in B only is x + 3, and in (A ∪ B)′ is 7.") +
     p("(a) Show that 4x + 10 = 42 and find x. &nbsp;(b) Find n(A) and n(B). &nbsp;(c) Find n(A′ ∪ B′)."),
     "(a) 2x + x + (x + 3) + 7 = 4x + 10 = 42, so x = 8. &nbsp;(b) n(A) = 3x = 24, n(B) = 2x + 3 = 19. &nbsp;(c) A′ ∪ B′ = (A ∩ B)′, so 42 − 8 = <strong>34</strong>")])

book = bookrefs([dict(section="<em>Sets</em>: set notation, Venn diagrams with two and three sets, problems using Venn diagrams", pages="280&ndash;285",
                      exercise="Exercise 1 (page 282), Exercise 2 (page 283) and Exercise 3 (page 284)")])
res = resources(book, "C1.2 / E1.2", "13 (Core) and 32 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 3: Powers and Roots",
                     "You will calculate squares, cubes, square roots, cube roots and other powers and roots, and learn which ones to know by heart.")]
HTML = lesson(N, "Sets", "Topic 1: Number &middot; Lesson 2", parts)
