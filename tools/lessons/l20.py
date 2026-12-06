import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 20
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 20.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.3", name="Algebraic fractions", page="37 (Extended)",
    core=[],
    ext=[("Manipulate algebraic fractions.",
          "Examples include: x/3 + (x − 4)/2; &nbsp;2x/3 − 3(x − 5)/2; &nbsp;3a/4 × 9a/10; &nbsp;3a/4 ÷ 9a/10; &nbsp;1/(x − 2) + (x + 1)/(x − 3)."),
         ("Factorise and simplify rational expressions.",
          "e.g. (x<sup>2</sup> − 2x)/(x<sup>2</sup> − 5x + 6).")],
    extra_note="C2.3 is Extended content only. Equations with algebraic fractions are solved in Lesson 22.")],
    p("You need Lesson 4 (fractions) and Lesson 19 (expanding brackets and factorising). You should be able to:") +
    ul(["add, subtract, multiply and divide number fractions, e.g. 2/3 + 1/4 = 11/12 and 2/3 ÷ 4/9 = 3/2",
        "factorise expressions such as x<sup>2</sup> − 2x, x<sup>2</sup> − 5x + 6, x<sup>2</sup> − 9 and 2x<sup>2</sup> + 5x − 3",
        "use the rules of indices for letters, e.g. a<sup>4</sup> ÷ a = a<sup>3</sup>"]))

intro = card(h2("Introduction") +
    p("An <strong>algebraic fraction</strong> is a fraction with letters in the numerator, the denominator or both, such as (x + 1)/(x − 3) or 3a/4. A fraction whose top and bottom are polynomials is also called a <strong>rational expression</strong>.") +
    p("The good news is that algebraic fractions obey exactly the same rules as number fractions. You simplify 6/8 by cancelling the common factor 2; you simplify (x<sup>2</sup> − 2x)/(x<sup>2</sup> − 5x + 6) by cancelling the common factor (x − 2). You add 1/2 + 1/3 over the common denominator 6; you add 1/(x − 2) + 1/(x − 3) over the common denominator (x − 2)(x − 3).") +
    p("In this lesson you will simplify algebraic fractions by factorising, multiply and divide them, and add and subtract them. These skills are needed to solve equations with fractions in Lesson 22."))

s1 = card(h2("1. Simplifying Algebraic Fractions") +
    p("To simplify an algebraic fraction:") +
    ul(["<strong>factorise</strong> the numerator and the denominator completely;",
        "<strong>cancel</strong> any factor that appears in both (divide top and bottom by it);",
        "leave the answer in factorised form unless asked to expand it."]) +
    p("You may only cancel a <strong>factor</strong>, something that multiplies the whole numerator and the whole denominator. You may never cancel a <strong>term</strong> that is added or subtracted (Figure 20.1).") +
    fig("fig20-1-cancel-factors.png", 1, "Cancel common factors after factorising. Crossing out a term that is added is wrong.",
        "Left panel, right method: (x squared minus 2x) over (x squared minus 5x plus 6) equals x(x minus 2) over (x minus 2)(x minus 3), with both (x minus 2) brackets crossed out, equals x over (x minus 3). Check with x = 5: 15/6 = 2.5 and 5/2 = 2.5. Right panel, wrong method: (x plus 3) over x with both x crossed out does not equal 3; with x = 1 the fraction is 4, not 3.", 760) +
    worked(1, p("Simplify fully") +
              p("(a) 12x<sup>3</sup>y/(18xy<sup>2</sup>) &nbsp;&nbsp; (b) (x<sup>2</sup> − 2x)/(x<sup>2</sup> − 5x + 6) &nbsp;&nbsp; (c) (x<sup>2</sup> − 9)/(2x<sup>2</sup> + 5x − 3)"),
           p("(a) Cancel the numbers and each letter separately: 12/18 = 2/3, x<sup>3</sup>/x = x<sup>2</sup>, y/y<sup>2</sup> = 1/y. Answer <strong>2x<sup>2</sup>/(3y)</strong>.") +
           p("(b) x<sup>2</sup> − 2x = x(x − 2) and x<sup>2</sup> − 5x + 6 = (x − 2)(x − 3). Cancel (x − 2): <strong>x/(x − 3)</strong>.") +
           p("(c) x<sup>2</sup> − 9 = (x − 3)(x + 3) (difference of two squares) and 2x<sup>2</sup> + 5x − 3 = (2x − 1)(x + 3). Cancel (x + 3): <strong>(x − 3)/(2x − 1)</strong>.") +
           p("Check (b) with x = 5: (25 − 10)/(25 − 25 + 6) = 15/6 = 2.5 and 5/(5 − 3) = 2.5 ✓.", "color:#4A5568;")) +
    note("Take care", "In (x + 3)/x you cannot cancel the x: it is a term of the numerator, not a factor. Test any cancelling by putting a number in for x; if the two values differ, the cancelling was wrong."))

s2 = card(h2("2. Multiplying and Dividing Algebraic Fractions") +
    p("<strong>Multiply</strong>: multiply the numerators together and the denominators together, then cancel. It is usually easier to factorise and cancel <strong>before</strong> multiplying out.") +
    p("<strong>Divide</strong>: turn the second fraction upside down (take its reciprocal) and multiply (Figure 20.2).") +
    fig("fig20-2-dividing.png", 2, "Dividing by a fraction is the same as multiplying by its reciprocal.",
        "3a over 4 divided by 9a over 10 equals 3a over 4 times 10 over 9a (flip the second fraction), equals 30a over 36a (multiply across), equals 5 over 6 (cancel the factor 6a).", 760) +
    worked(2, p("Simplify (a) 3a/4 × 9a/10 &nbsp;&nbsp; (b) 3a/4 ÷ 9a/10"),
           p("(a) (3a × 9a)/(4 × 10) = <strong>27a<sup>2</sup>/40</strong>. There is no common factor of 27 and 40, so this is the simplest form.") +
           p("(b) 3a/4 × 10/(9a) = 30a/(36a). Cancel the common factor 6a: <strong>5/6</strong>.") +
           p("Check (b) with a = 2: (6/4) ÷ (18/10) = 1.5 ÷ 1.8 = 0.8333&hellip; = 5/6 ✓.", "color:#4A5568;")) +
    worked(3, p("Simplify fully") +
              p("(a) (x<sup>2</sup> − 4)/(x<sup>2</sup> − x − 6) × (x − 3)/(x + 2) &nbsp;&nbsp; (b) (x<sup>2</sup> + 3x)/(x<sup>2</sup> − 9) ÷ (x + 3)/(x − 2)"),
           p("(a) Factorise everything first: (x − 2)(x + 2)/[(x − 3)(x + 2)] × (x − 3)/(x + 2). Cancel (x + 2) and (x − 3) once each: <strong>(x − 2)/(x + 2)</strong>.") +
           p("(b) Flip the second fraction and factorise: x(x + 3)/[(x − 3)(x + 3)] × (x − 2)/(x + 3). Cancel one (x + 3): <strong>x(x − 2)/[(x − 3)(x + 3)]</strong>.") +
           p("Check (a) with x = 4: (12/6) × (1/6) = 1/3 and (4 − 2)/(4 + 2) = 2/6 = 1/3 ✓.", "color:#4A5568;")) +
    note("Take care", "When you divide, flip only the <strong>second</strong> fraction, and do it before you cancel anything. Cancel across a × sign only, never across + or −."))

s3 = card(h2("3. Adding and Subtracting Algebraic Fractions") +
    p("Fractions can only be added or subtracted when they have the same denominator. The method is the same as for numbers:") +
    ul(["find the <strong>lowest common denominator</strong> (the LCM of the denominators);",
        "rewrite each fraction over it, multiplying top and bottom by the same thing;",
        "add or subtract the numerators, keeping brackets round every numerator;",
        "simplify the numerator, then factorise and cancel if possible."]) +
    h3("Numerical denominators") +
    worked(4, p("Write as a single fraction in its simplest form (a) x/3 + (x − 4)/2 &nbsp;&nbsp; (b) 2x/3 − 3(x − 5)/2"),
           p("(a) The common denominator is 6: 2x/6 + 3(x − 4)/6 = (2x + 3x − 12)/6 = <strong>(5x − 12)/6</strong>.") +
           p("(b) Over 6: [2(2x) − 3 × 3(x − 5)]/6 = (4x − 9x + 45)/6 = <strong>(45 − 5x)/6</strong>, which can also be written 5(9 − x)/6.") +
           p("Check (b) with x = 3: 2 − 3(−2)/2 = 2 + 3 = 5 and (45 − 15)/6 = 5 ✓.", "color:#4A5568;")) +
    note("Take care", "In (b) the minus sign applies to the <strong>whole</strong> numerator 9(x − 5) = 9x − 45, so −9(x − 5) = −9x <strong>+</strong> 45. Keep brackets round each numerator until you expand."))

s3b = card(h3("Algebraic denominators") +
    p("When the denominators are different brackets, such as (x − 2) and (x − 3), the common denominator is their product. If the denominators share a factor, use the LCM instead: for (x − 3) and x<sup>2</sup> − 9 = (x − 3)(x + 3), the common denominator is just (x − 3)(x + 3).") +
    fig("fig20-3-adding.png", 3, "Adding 1/(x − 2) and (x + 1)/(x − 3) over the common denominator (x − 2)(x − 3).",
        "1 over (x minus 2) plus (x plus 1) over (x minus 3) equals (x minus 3) over (x minus 2)(x minus 3) plus (x plus 1)(x minus 2) over (x minus 3)(x minus 2). This equals [(x minus 3) plus (x plus 1)(x minus 2)] over (x minus 2)(x minus 3), which is (x minus 3 plus x squared minus x minus 2) over (x minus 2)(x minus 3), which is (x squared minus 5) over (x minus 2)(x minus 3). x squared minus 5 has no factor (x minus 2) or (x minus 3), so this is the simplest form.", 760) +
    worked(5, p("Write as a single fraction in its simplest form") +
              p("(a) 1/(x − 2) + (x + 1)/(x − 3) &nbsp;&nbsp; (b) 3x/(x + 2) − 2x/(x − 1)"),
           p("(a) Common denominator (x − 2)(x − 3). Numerator: 1(x − 3) + (x + 1)(x − 2) = x − 3 + x<sup>2</sup> − x − 2 = x<sup>2</sup> − 5. Answer <strong>(x<sup>2</sup> − 5)/[(x − 2)(x − 3)]</strong>.") +
           p("(b) Common denominator (x + 2)(x − 1). Numerator: 3x(x − 1) − 2x(x + 2) = 3x<sup>2</sup> − 3x − 2x<sup>2</sup> − 4x = x<sup>2</sup> − 7x = x(x − 7). Answer <strong>x(x − 7)/[(x + 2)(x − 1)]</strong>.") +
           p("Check (a) with x = 4: 1/2 + 5/1 = 5.5 and (16 − 5)/(2 × 1) = 11/2 = 5.5 ✓.", "color:#4A5568;")) +
    worked(6, p("Show that 2/(x − 3) − 12/(x<sup>2</sup> − 9) simplifies to 2/(x + 3)."),
           p("Factorise: x<sup>2</sup> − 9 = (x − 3)(x + 3), so the common denominator is (x − 3)(x + 3).") +
           p("2/(x − 3) − 12/[(x − 3)(x + 3)] = [2(x + 3) − 12]/[(x − 3)(x + 3)] = (2x − 6)/[(x − 3)(x + 3)].") +
           p("The numerator factorises: 2x − 6 = 2(x − 3). Cancel (x − 3): <strong>2/(x + 3)</strong>, as required.") +
           p("Check with x = 5: 2/2 − 12/16 = 1 − 0.75 = 0.25 and 2/8 = 0.25 ✓.", "color:#4A5568;")) +
    note("Take care", "Always look at your final numerator to see if it factorises: a common factor with the denominator may appear only at the end, as in Worked Example 6. In a &ldquo;show that&rdquo; question, write every step."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;(x + 6)/(x + 2) simplifies to 3, because 6 ÷ 2 = 3 and the x cancels.&rdquo;",
     "Only common <strong>factors</strong> cancel. x + 6 and x + 2 have no common factor, so (x + 6)/(x + 2) does not simplify. With x = 2 it equals 8/4 = 2, not 3."),
    ("&ldquo;1/x + 1/y = 2/(x + y): add the tops and add the bottoms.&rdquo;",
     "Fractions need a common denominator before you add: 1/x + 1/y = y/(xy) + x/(xy) = <strong>(x + y)/(xy)</strong>. With x = y = 1 the sum is 2, but 2/(1 + 1) = 1.")])

apps = applications([
    ("Electric circuits", "Two resistors R and S connected in parallel have a total resistance given by 1/R + 1/S = (R + S)/(RS), an algebraic fraction."),
    ("Average speed", "Travelling d km at u km/h and back at v km/h takes d/u + d/v hours; adding these fractions gives the average speed 2uv/(u + v)."),
    ("Lenses and optics", "The lens formula 1/u + 1/v = 1/f is rearranged by combining algebraic fractions to find where an image forms."),
    ("Rates of work", "If one pipe fills a tank in x hours and another in x + 2 hours, together they fill 1/x + 1/(x + 2) of the tank each hour.")])

summ = summary([
    "Algebraic fractions follow the same rules as number fractions.",
    "To simplify: factorise the numerator and denominator fully, then cancel common <strong>factors</strong> (never terms).",
    "To multiply: multiply numerators and denominators; factorise and cancel first to keep the working short.",
    "To divide: multiply by the reciprocal of the second fraction.",
    "To add or subtract: write each fraction over the lowest common denominator, combine the numerators (with brackets), then simplify and check whether the result factorises.",
    "Check any simplification by substituting a number for the letter."])

prac = practice([
    (p("Simplify fully") +
     p("(a) 15a<sup>2</sup>b/(25ab<sup>3</sup>) &nbsp;&nbsp; (b) (4x + 8)/(x<sup>2</sup> + 2x)"),
     "(a) <strong>3a/(5b<sup>2</sup>)</strong> &nbsp;(b) 4(x + 2)/[x(x + 2)] = <strong>4/x</strong>"),
    (p("Simplify (a) 2a/5 × 15/(4a<sup>2</sup>) &nbsp;&nbsp; (b) 4x/9 ÷ 2x<sup>2</sup>/3"),
     "(a) 30a/(20a<sup>2</sup>) = <strong>3/(2a)</strong> &nbsp;(b) 4x/9 × 3/(2x<sup>2</sup>) = 12x/(18x<sup>2</sup>) = <strong>2/(3x)</strong>"),
    (p("Write (x + 1)/4 − (x − 3)/6 as a single fraction in its simplest form."),
     "Over 12: [3(x + 1) − 2(x − 3)]/12 = (3x + 3 − 2x + 6)/12 = <strong>(x + 9)/12</strong>"),
    (p("(a) Factorise x<sup>2</sup> + x − 12.") +
     p("(b) Simplify (x<sup>2</sup> − 16)/(x<sup>2</sup> + x − 12).") +
     p("(c) Simplify (x<sup>2</sup> + 3x)/(x<sup>2</sup> − 9) ÷ (x + 3)/(x − 2)."),
     "(a) <strong>(x + 4)(x − 3)</strong> &nbsp;(b) (x − 4)(x + 4)/[(x + 4)(x − 3)] = <strong>(x − 4)/(x − 3)</strong> &nbsp;(c) x(x + 3)/[(x − 3)(x + 3)] × (x − 2)/(x + 3) = <strong>x(x − 2)/[(x − 3)(x + 3)]</strong>"),
    (p("(a) Write 1/(x + 1) + 2/(x − 1) as a single fraction.") +
     p("(b) Show that 3/(x − 1) − 6/(x<sup>2</sup> − 1) simplifies to 3/(x + 1)."),
     "(a) [(x − 1) + 2(x + 1)]/[(x + 1)(x − 1)] = <strong>(3x + 1)/[(x + 1)(x − 1)]</strong> &nbsp;(b) x<sup>2</sup> − 1 = (x − 1)(x + 1), so [3(x + 1) − 6]/[(x − 1)(x + 1)] = (3x − 3)/[(x − 1)(x + 1)] = 3(x − 1)/[(x − 1)(x + 1)] = <strong>3/(x + 1)</strong>")])

book = bookrefs([dict(section="Section 5.1 <em>Algebraic fractions</em>: simplifying, multiplying, dividing, adding and subtracting", pages="173&ndash;175",
                      examples="Examples on pages 173, 174 and 175", exercise="Chapter 5 Exercise 1 (page 174), Exercise 2 (page 174) and Exercise 3 (page 175)")])
res = resources(book, "E2.3", "37 (Extended)")

parts = [obj, intro, s1, s2, s3, s3b, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 21: Indices II",
                     "You will use the rules of indices with letters, including zero, negative and fractional indices, and solve equations such as 2<sup>x</sup> = 32 and 5<sup>x + 1</sup> = 25<sup>x</sup>.")]
def keep_brackets(h):
    """Non-breaking spaces inside short bracketed algebra such as (x &minus; 2), so it never wraps at 375 px."""
    def fix(m):
        g = m.group(0)
        short = len(re.sub(r"<[^>]+>|&[a-z]+;", "x", g)) <= 18
        return g.replace(" ", "&nbsp;") if short and re.search(r"&minus;|\+|&times;", g) else g
    return re.sub(r"\((?:[A-Za-z0-9 +]|&minus;|&times;|<sup>[^<]{1,6}</sup>)+\)", fix, h)

HTML = keep_brackets(lesson(N, "Algebraic Fractions", "Topic 2: Algebra and Graphs &middot; Lesson 20", parts))
