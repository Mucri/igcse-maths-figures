import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 22
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 22.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.5", name="Equations", page="17 (Core) and 38 (Extended)",
    core=[("Construct simple expressions, equations and formulas.",
           "e.g. write an expression for a number that is 2 more than n. Includes constructing linear simultaneous equations."),
          ("Solve linear equations in one unknown.", "Examples include: 3x + 4 = 10; &nbsp;5 − 2x = 3(x + 7)."),
          ("Solve simultaneous linear equations in two unknowns.", ""),
          ("Change the subject of simple formulas.",
           "e.g. change the subject of formulas where: the subject only appears once; there is not a power or root of the subject.")],
    ext=[("Construct expressions, equations and formulas.",
          "e.g. write an expression for the product of two consecutive even numbers. Includes constructing simultaneous equations."),
         ("Solve fractional equations with numerical and linear algebraic denominators.",
          "Examples include: (2x + 1)/x = 4; &nbsp;(x + 2)/2 + (2x − 1)/3 = 1; &nbsp;x/(x + 2) = 3/(x − 6)."),
         ("Solve simultaneous equations, involving one linear and one non-linear.", "With powers no higher than two."),
         ("Solve quadratic equations by factorisation, completing the square and by use of the quadratic formula.",
          "Includes writing a quadratic expression in completed square form. Candidates may be expected to give solutions in surd form. The quadratic formula is given in the List of formulas."),
         ("Change the subject of formulas.",
          "e.g. change the subject of a formula where: the subject appears twice; there is a power or root of the subject.")],
    extra_note="Solving linear equations and simultaneous linear equations have the same wording for Core and Extended. Inequalities follow in Lesson 23, and graphical solutions in Lesson 27.")],
    p("You need Lesson 18 (substitution), Lesson 19 (expanding, factorising and completing the square), Lesson 20 (algebraic fractions) and Lesson 17 (surds). You should be able to:") +
    ul(["expand brackets such as −3(x − 2) and (x + 1)(x − 2)",
        "factorise quadratics such as x<sup>2</sup> + 2x − 3 and 2x<sup>2</sup> − 5x − 3",
        "write x<sup>2</sup> + 6x + 2 in the form (x + a)<sup>2</sup> + b"]))

intro = card(h2("Introduction") +
    p("Algebra lets you turn a problem in words into a statement with letters, and then find the unknown. Three words are used for these statements:") +
    table(["Word", "Meaning", "Examples"], [
        ["Expression", "Numbers, letters and operations, with <strong>no equals sign</strong>", "3x + 2y, &nbsp;5a − b, &nbsp;2(x + 4)"],
        ["Equation", "Two expressions that are <strong>equal</strong>; it is true only for certain values of the unknown", "3x + 5 = 14, &nbsp;2y − 7 = 3, &nbsp;x<sup>2</sup> + 2x − 3 = 0"],
        ["Formula", "A rule connecting two or more quantities", "A = lw (area of a rectangle), &nbsp;s = d/t (speed)"]]) +
    p("In this lesson you will construct and solve linear equations, solve pairs of simultaneous equations, solve quadratic equations in three ways (Extended) and rearrange formulas. This is one of the most important lessons in the course: equations appear in almost every exam paper."))

s1 = card(h2("1. Constructing and Solving Linear Equations") +
    p("To <strong>construct</strong> an expression, equation or formula, choose a letter for the unknown and translate the words one phrase at a time: &ldquo;more than&rdquo; means add, &ldquo;decreased by&rdquo; means subtract, &ldquo;twice&rdquo; means × 2, &ldquo;is&rdquo; means =.") +
    worked(1, p("(a) Write an expression for a number that is 2 more than n.") +
              p("(b) Write an expression for the sum of 5 and twice a number x.") +
              p("(c) (Extended) Write an expression for the product of two consecutive even numbers.") +
              p("(d) Write a formula for the perimeter P of a square of side s.") +
              p("(e) Three times a number decreased by 7 is equal to 11. Form an equation and solve it to find the number."),
           p("(a) <strong>n + 2</strong> &nbsp;&nbsp; (b) <strong>5 + 2x</strong>") +
           p("(c) Every even number can be written as 2n, where n is an integer, and the next even number is 2n + 2. Product: <strong>2n(2n + 2)</strong>, which expands to 4n<sup>2</sup> + 4n.") +
           p("(d) Four equal sides: <strong>P = 4s</strong>.") +
           p("(e) Let the number be x. Then 3x − 7 = 11, so 3x = 18 and <strong>x = 6</strong>.") +
           p("Check (e): 3 × 6 − 7 = 11 ✓.", "color:#4A5568;")) +
    p("A <strong>linear equation</strong> has the unknown to the power 1 only. To solve it, isolate the unknown using <strong>inverse operations</strong>, doing the same to both sides so the equation stays balanced (Figure 22.1). If the unknown appears on both sides, collect the unknown terms on the side where there are more of them.") +
    fig("fig22-1-balance.png", 1, "Solving 3x + 5 = 14: subtract 5 from both sides, then divide both sides by 3.",
        "Three level balances. First: 3x + 5 on the left pan and 14 on the right. Arrow labelled minus 5 from both sides. Second: 3x and 9. Arrow labelled divide by 3 on both sides. Third: x and 3, so x = 3.", 760) +
    worked(2, p("Solve (a) 3x + 4 = 10 &nbsp;&nbsp; (b) 5 − 2x = 3(x + 7) &nbsp;&nbsp; (c) 8 − 3(x − 2) = 5"),
           p("(a) 3x = 6, so <strong>x = 2</strong>.") +
           p("(b) Expand: 5 − 2x = 3x + 21. Add 2x to both sides: 5 = 5x + 21. Subtract 21: −16 = 5x, so <strong>x = −3.2</strong> (or −16/5).") +
           p("(c) Expand carefully: −3 × −2 = +6, so 8 − 3x + 6 = 5, giving 14 − 3x = 5. Then 9 = 3x and <strong>x = 3</strong>.") +
           p("Check (b): left side 5 − 2(−3.2) = 11.4; right side 3(−3.2 + 7) = 3 × 3.8 = 11.4 ✓.", "color:#4A5568;")) +
    h3("Fractional equations (Extended)") +
    p("To solve an equation with fractions, <strong>multiply every term</strong> by the lowest common denominator to clear the fractions, then solve as before. If the denominator contains x, multiply by that bracket or term.") +
    worked(3, p("Solve (a) (2x + 1)/x = 4 &nbsp;&nbsp; (b) (x + 2)/2 + (2x − 1)/3 = 1"),
           p("(a) Multiply both sides by x: 2x + 1 = 4x. Then 1 = 2x and <strong>x = 1/2</strong>.") +
           p("(b) Multiply every term by 6: 3(x + 2) + 2(2x − 1) = 6. Expand: 3x + 6 + 4x − 2 = 6, so 7x + 4 = 6, 7x = 2 and <strong>x = 2/7</strong>.") +
           p("Check (a): (2 × 0.5 + 1)/0.5 = 2/0.5 = 4 ✓.", "color:#4A5568;")) +
    note("Take care", "When you multiply out a bracket with a negative number in front, change every sign inside: −3(x − 2) = −3x <strong>+ 6</strong>. When you clear fractions, multiply <strong>every</strong> term, including the number on the right-hand side (the 1 in Worked Example 3(b) becomes 6)."))

s2 = card(h2("2. Simultaneous Equations") +
    p("<strong>Simultaneous equations</strong> are two equations with two unknowns that are true at the same time. The solution is the pair of values that fits both; on a graph it is the point where the two lines cross (Figure 22.2).") +
    fig("fig22-2-simultaneous-lines.png", 2, "The lines 2x + y = 7 and x − y = 2 cross at (3, 1), so x = 3, y = 1 is the solution.",
        "Graph with two straight lines. The blue line 2x + y = 7 slopes down through (0, 7) and (3.5, 0). The orange line x − y = 2 slopes up through (0, -2) and (2, 0). They cross at the marked point (3, 1).", 640) +
    p("There are two algebraic methods:") +
    ul(["<strong>Elimination</strong>: make the coefficients of one letter the same size in both equations (multiply if necessary), then add the equations if the signs are different or subtract if the signs are the same. Solve for the remaining letter, then substitute back.",
        "<strong>Substitution</strong>: rearrange one equation to make one letter the subject, substitute this into the other equation, solve, then substitute back. Use this when one equation already gives y = &hellip; or x = &hellip;."]) +
    worked(4, p("Solve the simultaneous equations") +
              p("(a) 2x + y = 7 and x − y = 2 &nbsp;&nbsp; (b) 3x + 4y = 10 and 5x − 3y = 7"),
           p("(a) The y terms have opposite signs, so add: 3x = 9, x = 3. Substitute into 2x + y = 7: 6 + y = 7, so <strong>x = 3, y = 1</strong>.") +
           p("(b) Make the y coefficients 12: multiply the first equation by 3 and the second by 4: 9x + 12y = 30 and 20x − 12y = 28. Add: 29x = 58, so x = 2. Then 6 + 4y = 10 gives <strong>x = 2, y = 1</strong>.") +
           p("Check (b) in the second equation: 5(2) − 3(1) = 7 ✓.", "color:#4A5568;")) +
    worked(5, p("At a cinema, 2 adult tickets and 3 child tickets cost 39 dollars. 1 adult ticket and 4 child tickets cost 32 dollars. Find the cost of an adult ticket and the cost of a child ticket."),
           p("Let an adult ticket cost a dollars and a child ticket c dollars. Then 2a + 3c = 39 and a + 4c = 32.") +
           p("The second equation gives a = 32 − 4c. Substitute: 2(32 − 4c) + 3c = 39, so 64 − 8c + 3c = 39, 25 = 5c and c = 5. Then a = 32 − 20 = 12.") +
           p("An adult ticket costs <strong>12 dollars</strong> and a child ticket <strong>5 dollars</strong>.") +
           p("Check: 2 × 12 + 3 × 5 = 39 ✓ and 12 + 4 × 5 = 32 ✓.", "color:#4A5568;")) +
    h3("One linear and one non-linear equation (Extended)") +
    p("When one equation is a curve (it contains x<sup>2</sup>, y<sup>2</sup> or xy), always use <strong>substitution</strong>: rearrange the linear equation and substitute it into the non-linear one. This gives a quadratic, usually with two solutions, so there are two pairs of values (Figure 22.3).") +
    fig("fig22-3-line-and-curve.png", 3, "The line y = x + 1 meets the curve y = x<sup>2</sup> − 2x − 3 at two points, (−1, 0) and (4, 5).",
        "Graph of the U-shaped curve y = x squared minus 2x minus 3, with lowest point (1, -4), and the straight line y = x + 1. They cross at the two marked points (-1, 0) and (4, 5).", 640) +
    worked(6, p("Solve the simultaneous equations") +
              p("(a) y = x<sup>2</sup> − 2x − 3 and y = x + 1 &nbsp;&nbsp; (b) x + y = 7 and x<sup>2</sup> + y<sup>2</sup> = 25"),
           p("(a) Both equal y, so x<sup>2</sup> − 2x − 3 = x + 1, which gives x<sup>2</sup> − 3x − 4 = 0, (x − 4)(x + 1) = 0, so x = 4 or x = −1. Use y = x + 1: <strong>x = 4, y = 5</strong> and <strong>x = −1, y = 0</strong>.") +
           p("(b) y = 7 − x. Substitute: x<sup>2</sup> + (7 − x)<sup>2</sup> = 25, so x<sup>2</sup> + 49 − 14x + x<sup>2</sup> = 25, 2x<sup>2</sup> − 14x + 24 = 0, x<sup>2</sup> − 7x + 12 = 0, (x − 3)(x − 4) = 0. Answers: <strong>x = 3, y = 4</strong> and <strong>x = 4, y = 3</strong>.") +
           p("Check (b): 3<sup>2</sup> + 4<sup>2</sup> = 9 + 16 = 25 ✓.", "color:#4A5568;")) +
    note("Take care", "Give the answers as <strong>pairs</strong> and match each x with its own y. Find the second value from the <strong>linear</strong> equation, and check both values in the equation you did not use."))

s3 = card(h2("3. Quadratic Equations (Extended)") +
    p("A <strong>quadratic equation</strong> has an x<sup>2</sup> term and no higher power. First rearrange it to the form <strong>ax<sup>2</sup> + bx + c = 0</strong>. There are three methods.") +
    h3("Method 1: factorisation") +
    p("If the product of two factors is 0, then one of the factors must be 0. So factorise, then set each bracket equal to 0.") +
    worked(7, p("Solve (a) x<sup>2</sup> + 2x − 3 = 0 &nbsp;&nbsp; (b) x<sup>2</sup> = 5x &nbsp;&nbsp; (c) 2x<sup>2</sup> − 5x − 3 = 0"),
           p("(a) (x + 3)(x − 1) = 0, so <strong>x = −3 or x = 1</strong>.") +
           p("(b) Rearrange: x<sup>2</sup> − 5x = 0, so x(x − 5) = 0 and <strong>x = 0 or x = 5</strong>.") +
           p("(c) (2x + 1)(x − 3) = 0, so 2x + 1 = 0 or x − 3 = 0: <strong>x = −1/2 or x = 3</strong>.") +
           p("Check (c) with x = 3: 2(9) − 15 − 3 = 0 ✓.", "color:#4A5568;")) +
    h3("Method 2: completing the square") +
    p("Write x<sup>2</sup> + bx + c as (x + b/2)<sup>2</sup> − (b/2)<sup>2</sup> + c, then take the square root of both sides, remembering ±. The completed square form also gives the <strong>turning point</strong> of the graph (Figure 22.4).") +
    fig("fig22-4-completed-square.png", 4, "y = x<sup>2</sup> + 6x + 2 = (x + 3)<sup>2</sup> − 7 has its turning point at (−3, −7) and crosses the x-axis at x = −3 ± √7.",
        "Graph of the U-shaped curve y = x squared + 6x + 2, symmetrical about the dashed line x = -3. Its lowest point, the turning point (-3, -7), is marked. It crosses the x-axis at about -5.65 and -0.35, which are -3 minus root 7 and -3 plus root 7.", 640) +
    worked(8, p("(a) Write x<sup>2</sup> + 6x + 2 in the form (x + a)<sup>2</sup> + b.") +
              p("(b) Hence solve x<sup>2</sup> + 6x + 2 = 0, giving your answers in surd form."),
           p("(a) Half of 6 is 3: (x + 3)<sup>2</sup> = x<sup>2</sup> + 6x + 9, which is 7 too many. So x<sup>2</sup> + 6x + 2 = <strong>(x + 3)<sup>2</sup> − 7</strong>.") +
           p("(b) (x + 3)<sup>2</sup> − 7 = 0, so (x + 3)<sup>2</sup> = 7, x + 3 = ±√7 and <strong>x = −3 + √7 or x = −3 − √7</strong>.") +
           p("Check: −3 + √7 = −0.354&hellip; and −3 − √7 = −5.645&hellip;, the points where the curve in Figure 22.4 crosses the x-axis ✓.", "color:#4A5568;")) +
    h3("Method 3: the quadratic formula") +
    formula("x = [−b ± √(b<sup>2</sup> − 4ac)] / (2a) &nbsp;&nbsp; for &nbsp; ax<sup>2</sup> + bx + c = 0",
            "This formula is given in the List of formulas. Use it when the quadratic does not factorise, or when the question asks for answers to a number of decimal places.") +
    worked(9, p("Solve 2x<sup>2</sup> − 3x − 4 = 0, giving your answers correct to 2 decimal places."),
           p("a = 2, b = −3, c = −4. Then b<sup>2</sup> − 4ac = 9 − 4(2)(−4) = 9 + 32 = 41.") +
           p("x = (3 ± √41)/4, so x = (3 + 6.403&hellip;)/4 = 2.350&hellip; or x = (3 − 6.403&hellip;)/4 = −0.850&hellip;") +
           p("<strong>x = 2.35 or x = −0.85</strong>.") +
           p("Check: with the unrounded value x = 2.3507&hellip;, 2x<sup>2</sup> − 3x − 4 = 11.0523&hellip; − 7.0523&hellip; − 4 = 0 ✓.", "color:#4A5568;")) +
    worked(10, p("(a) Solve x/(x + 2) = 3/(x − 6), giving your answers correct to 2 decimal places.") +
               p("(b) A rectangle is 3 cm longer than it is wide. Its area is 40 cm<sup>2</sup>. Find its width."),
           p("(a) Multiply both sides by (x + 2)(x − 6): x(x − 6) = 3(x + 2), so x<sup>2</sup> − 6x = 3x + 6 and x<sup>2</sup> − 9x − 6 = 0. Formula with a = 1, b = −9, c = −6: x = (9 ± √105)/2, so <strong>x = 9.62 or x = −0.62</strong>.") +
           p("(b) Let the width be w cm. Then w(w + 3) = 40, so w<sup>2</sup> + 3w − 40 = 0 and (w + 8)(w − 5) = 0, giving w = 5 or w = −8. A width cannot be negative, so the width is <strong>5 cm</strong>.") +
           p("Check (b): 5 × 8 = 40 ✓.", "color:#4A5568;")) +
    note("Take care", "Always make one side 0 before factorising. Never divide both sides by x: in x<sup>2</sup> = 5x that loses the solution x = 0. With the formula, put negative values of b and c in brackets: if b = −3 then −b = 3 and b<sup>2</sup> = 9."))

s4 = card(h2("4. Changing the Subject of a Formula") +
    p("The <strong>subject</strong> of a formula is the letter on its own on one side, such as A in A = lw. To change the subject, use the same inverse operations as for solving an equation, treating the other letters as if they were numbers.") +
    worked(11, p("Make the letter in brackets the subject. (a) V = lwh &nbsp;[w] &nbsp;&nbsp; (b) P = 2l + 2w &nbsp;[l] &nbsp;&nbsp; (c) I = V/R &nbsp;[V] &nbsp;&nbsp; (d) A = bh/2 &nbsp;[h] &nbsp;&nbsp; (e) E = mc<sup>2</sup> &nbsp;[m]"),
           p("(a) Divide both sides by lh: <strong>w = V/(lh)</strong>.") +
           p("(b) Subtract 2w, then divide by 2: <strong>l = (P − 2w)/2</strong>.") +
           p("(c) Multiply both sides by R: <strong>V = IR</strong>.") +
           p("(d) Multiply by 2, then divide by b: <strong>h = 2A/b</strong>.") +
           p("(e) Divide by c<sup>2</sup>: <strong>m = E/c<sup>2</sup></strong>.") +
           p("Check (b) with l = 5, w = 3: P = 16, and (16 − 6)/2 = 5 ✓.", "color:#4A5568;")) +
    h3("Harder formulas (Extended)") +
    ul(["If the subject is <strong>squared</strong>, isolate the square and then take the square root. If it is under a <strong>square root</strong>, isolate the root and then square both sides.",
        "If the subject appears <strong>twice</strong>, collect all the terms containing it on one side, everything else on the other side, then <strong>factorise</strong> to get the subject once."]) +
    worked(12, p("Make x, r or l the subject.") +
               p("(a) A = πr<sup>2</sup> &nbsp;[r] &nbsp;&nbsp; (b) T = 2π√(l/g) &nbsp;[l] &nbsp;&nbsp; (c) ax + b = cx + d &nbsp;[x] &nbsp;&nbsp; (d) y = (x + 2)/(x − 3) &nbsp;[x]"),
           p("(a) r<sup>2</sup> = A/π, so <strong>r = √(A/π)</strong> (r is a length, so take the positive root).") +
           p("(b) Divide by 2π: T/(2π) = √(l/g). Square: T<sup>2</sup>/(4π<sup>2</sup>) = l/g. Multiply by g: <strong>l = gT<sup>2</sup>/(4π<sup>2</sup>)</strong>.") +
           p("(c) Collect x terms: ax − cx = d − b. Factorise: x(a − c) = d − b, so <strong>x = (d − b)/(a − c)</strong>.") +
           p("(d) Multiply by (x − 3): y(x − 3) = x + 2, so xy − 3y = x + 2. Collect x terms: xy − x = 3y + 2. Factorise: x(y − 1) = 3y + 2, so <strong>x = (3y + 2)/(y − 1)</strong>.") +
           p("Check (d) with x = 4: y = 6/1 = 6, and (3 × 6 + 2)/(6 − 1) = 20/5 = 4 ✓.", "color:#4A5568;")) +
    note("Take care", "Do the operations in the reverse order to the way the formula builds up the subject. In (b), the square root comes last when building T from l, so you remove it first after dividing by 2π. A square root applies to the whole side: √(l/g), not √l/g."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;x<sup>2</sup> = 5x, so dividing both sides by x gives the answer x = 5.&rdquo;",
     "Dividing by x loses a solution. Rearrange and factorise: x<sup>2</sup> − 5x = 0, x(x − 5) = 0, so <strong>x = 0 or x = 5</strong>."),
    ("&ldquo;(x − 3)(x + 2) = 6, so x − 3 = 6 or x + 2 = 6.&rdquo;",
     "Setting each bracket equal to a number only works when the right-hand side is <strong>0</strong>. Expand and rearrange: x<sup>2</sup> − x − 12 = 0, (x − 4)(x + 3) = 0, so <strong>x = 4 or x = −3</strong>.")])

apps = applications([
    ("Shopping and budgets", "Two different baskets of the same items at known totals give simultaneous equations for the unit prices, as with the cinema tickets."),
    ("Science formulas", "Physics formulas such as v = u + at and T = 2π√(l/g) are rearranged to find the quantity you need, for example the length of a pendulum."),
    ("Design and building", "Finding the width of a garden, a frame or a field from its area leads to a quadratic equation, where a negative solution is rejected."),
    ("Business", "A company breaks even when cost equals income; setting the two expressions equal gives an equation for the number of items to sell.")])

summ = summary([
    "An expression has no equals sign; an equation is true for particular values; a formula connects quantities.",
    "Linear equations: expand brackets, collect the unknown on one side, and do the same to both sides. Clear fractions by multiplying every term by the common denominator.",
    "Simultaneous linear equations: eliminate one letter (add or subtract) or substitute, then substitute back and check in the other equation.",
    "(Extended) One linear and one non-linear equation: substitute the linear one into the other; expect two pairs of answers.",
    "(Extended) Quadratics: make one side 0, then factorise, complete the square, or use x = [−b ± √(b<sup>2</sup> − 4ac)]/(2a).",
    "Changing the subject: undo the operations in reverse order; (Extended) if the subject appears twice, collect its terms and factorise."])

prac = practice([
    (p("Solve (a) 2x − 7 = 5 &nbsp;&nbsp; (b) 4(x − 1) = 16 &nbsp;&nbsp; (c) 10x − 2 = 3x + 13"),
     "(a) <strong>x = 6</strong> &nbsp;(b) x − 1 = 4, <strong>x = 5</strong> &nbsp;(c) 7x = 15, <strong>x = 15/7</strong> (= 2 1/7)"),
    (p("4 pens and 3 rulers cost 5.10 dollars. 2 pens and 5 rulers cost 4.30 dollars.") +
     p("Write down two equations and solve them to find the cost of one pen and the cost of one ruler."),
     "In cents: 4p + 3r = 510 and 2p + 5r = 430. Double the second: 4p + 10r = 860; subtract: 7r = 350, r = 50, then 2p = 430 − 250, p = 90. A pen costs <strong>90 cents</strong> and a ruler <strong>50 cents</strong>."),
    (p("(a) Make l the subject of P = 2l + 2w.") +
     p("(b) Make r the subject of V = πr<sup>2</sup>h.") +
     p("(c) Make x the subject of ax − 3 = bx + 4."),
     "(a) <strong>l = (P − 2w)/2</strong> &nbsp;(b) <strong>r = √(V/(πh))</strong> &nbsp;(c) ax − bx = 7, x(a − b) = 7, <strong>x = 7/(a − b)</strong>"),
    (p("(a) Solve (x + 1)/3 − (x − 2)/4 = 2.") +
     p("(b) Solve 2x<sup>2</sup> + 5x − 3 = 0.") +
     p("(c) Solve x<sup>2</sup> − 4x − 7 = 0, giving your answers correct to 2 decimal places."),
     "(a) × 12: 4(x + 1) − 3(x − 2) = 24, x + 10 = 24, <strong>x = 14</strong> &nbsp;(b) (2x − 1)(x + 3) = 0, <strong>x = 1/2 or x = −3</strong> &nbsp;(c) x = (4 ± √44)/2 = 2 ± √11, <strong>x = 5.32 or x = −1.32</strong>"),
    (p("(a) Write x<sup>2</sup> − 8x + 5 in the form (x − a)<sup>2</sup> − b.") +
     p("(b) Hence solve x<sup>2</sup> − 8x + 5 = 0, giving your answers in surd form.") +
     p("(c) Solve the simultaneous equations y = x<sup>2</sup> − 8x + 5 and y = 2x − 4."),
     "(a) <strong>(x − 4)<sup>2</sup> − 11</strong> &nbsp;(b) (x − 4)<sup>2</sup> = 11, <strong>x = 4 ± √11</strong> &nbsp;(c) x<sup>2</sup> − 8x + 5 = 2x − 4, x<sup>2</sup> − 10x + 9 = 0, (x − 1)(x − 9) = 0: <strong>x = 1, y = −2</strong> and <strong>x = 9, y = 14</strong>")])

book = bookrefs([
    dict(section="Section 2.5 <em>Linear equations</em> and Section 2.6 <em>Problems solved by linear equations</em>", pages="67&ndash;76",
         examples="Examples on pages 67&ndash;71, 73 and 75", exercise="Chapter 2 Exercises 12&ndash;18 (pages 67&ndash;76)"),
    dict(section="Section 2.7 <em>Simultaneous equations</em> and Section 2.8 <em>Problems solved by simultaneous equations</em>", pages="77&ndash;83",
         examples="Examples on pages 77&ndash;81", exercise="Chapter 2 Exercises 19&ndash;22 (pages 78&ndash;82)"),
    dict(section="Section 2.10 <em>Quadratic equations</em> and Section 2.11 <em>Problems solved by quadratic equations</em>", pages="87&ndash;95",
         examples="Examples on pages 87&ndash;94", exercise="Chapter 2 Exercises 27&ndash;33 (pages 87&ndash;95)"),
    dict(section="Section 2.12 <em>Non-linear simultaneous equations</em>", pages="96&ndash;97",
         examples="Examples on pages 96 and 97", exercise="Chapter 2 Exercise 34 (page 97)"),
    dict(section="Section 5.2 <em>Changing the subject of a formula</em>", pages="176&ndash;182",
         examples="Examples on pages 176&ndash;182", exercise="Chapter 5 Exercises 4&ndash;9 (pages 177&ndash;182)")])
res = resources(book, "C2.5 / E2.5", "17 (Core) and 38 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 23: Inequalities",
                     "You will show inequalities on a number line, solve linear inequalities such as −3 ≤ 3x − 2 &lt; 7, and (Extended) describe regions on a graph with inequalities.")]

def keep_brackets(h):
    """Non-breaking spaces inside short bracketed algebra such as (x &minus; 2), so it never wraps at 375 px."""
    def fix(m):
        g = m.group(0)
        short = len(re.sub(r"<[^>]+>|&[a-z]+;", "x", g)) <= 18
        return g.replace(" ", "&nbsp;") if short and re.search(r"&minus;|\+|&times;", g) else g
    return re.sub(r"\((?:[A-Za-z0-9 +]|&minus;|&times;|<sup>[^<]{1,6}</sup>)+\)", fix, h)

HTML = keep_brackets(lesson(N, "Equations", "Topic 2: Algebra and Graphs &middot; Lesson 22", parts))
