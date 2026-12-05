import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 4
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 4.%d" % k, cap, alt, width)
D = "̇"  # combining dot above: recurring-decimal dot

obj = objectives([dict(
    code="1.4", name="Fractions, decimals and percentages", page="13 (Core) and 33 (Extended)",
    core=[("Use the language and notation of the following in appropriate contexts: proper fractions; improper fractions; mixed numbers; decimals; percentages.", ""),
          ("Recognise equivalence and convert between these forms.",
           "Candidates are expected to be able to write fractions in their simplest form. (Core: candidates are not expected to use recurring decimal notation or to convert between recurring decimals and fractions.)")],
    ext=[("Recognise equivalence and convert between these forms (Extended notes).",
          "Recurring decimal notation is required, e.g. 0.3" + D + " = 0.333&hellip;. Includes converting between recurring decimals and fractions and vice versa, e.g. write 0.17" + D + " as a fraction.")],
    extra_note="E1.4 has the same two statements as C1.4; the Extended notes add recurring decimals (Section 4 of this lesson).")],
    p("You need Lesson 1 (factors, HCF) and Lesson 3. You should also be able to:") +
    ul(["multiply and divide by 10, 100 and 1000",
        "do short division, e.g. 3 ÷ 8 = 0.375"]))

intro = card(h2("Introduction") +
    p("Fractions, decimals and percentages are three ways of writing the same thing: a part of a whole. Half a pizza, 0.5 of a pizza and 50% of a pizza are the same amount of pizza.") +
    p("Each form suits a different job. Fractions are exact (1/3 cannot be written exactly as an ordinary decimal), decimals are easy to compare and type into a calculator, and percentages are used for discounts, interest rates and exam marks. You must be able to move between them quickly and accurately.") +
    p("In this lesson you will meet the language of fractions, use place value for decimals, convert between all three forms, and (Extended) write recurring decimals with dot notation and convert them to fractions."))

s1 = card(h2("1. Types of Fraction") +
    p("A <strong>fraction</strong> describes equal-sized parts of 1. In 2/5 the <strong>denominator</strong> 5 says how many equal steps fit between 0 and 1, and the <strong>numerator</strong> 2 says how many of those steps to take from 0 (Figure 4.1).") +
    fig("fig4-1-number-line.png", 1, "2/5 is two steps of one fifth from 0. The improper fraction 7/5 is seven steps, which passes 1: 7/5 = 1 2/5.",
        "A number line from 0 to 2 divided into fifths. Two arcs show two steps of one fifth from 0 to the point 2/5. A second point at 7/5 is labelled 7/5 = 1 and 2/5.", 700) +
    table(["Name", "Meaning", "Examples"], [
        ["Proper fraction", "numerator smaller than denominator; value less than 1", "1/2, 3/4, 5/8"],
        ["Improper fraction", "numerator greater than or equal to denominator; value 1 or more", "7/4, 9/5, 11/11"],
        ["Mixed number", "a whole number and a proper fraction", "2 1/2, 3 3/4, 4 5/6"]]) +
    p("<strong>Equivalent fractions</strong> have the same value: multiply or divide the numerator and denominator by the same number. A fraction is in its <strong>simplest form</strong> when the numerator and denominator have no common factor except 1; divide both by their HCF.") +
    worked(1, p("(a) Write 36/48 in its simplest form. &nbsp;(b) Write 23/6 as a mixed number. &nbsp;(c) Write 4 2/7 as an improper fraction. &nbsp;(d) Find the missing number: 3/5 = ?/40."),
           p("(a) HCF(36, 48) = 12, so 36/48 = <strong>3/4</strong>.") +
           p("(b) 23 ÷ 6 = 3 remainder 5, so 23/6 = <strong>3 5/6</strong>.") +
           p("(c) 4 × 7 + 2 = 30, so 4 2/7 = <strong>30/7</strong>.") +
           p("(d) 5 × 8 = 40, so multiply the top by 8 too: 3 × 8 = <strong>24</strong>.") +
           p("Check (c): 30 ÷ 7 = 4 remainder 2 ✓.", "color:#4A5568;")))

s2 = card(h2("2. Decimals and Place Value") +
    p("Digits to the right of the decimal point are <strong>decimal fractions</strong>: tenths, hundredths, thousandths and so on. In 6.325 the 3 is worth 3 tenths, the 2 is 2 hundredths and the 5 is 5 thousandths.") +
    table(["Decimal", "Meaning"], [
        ["0.3", "three tenths"],
        ["0.30", "three tenths and no hundredths (or 30 hundredths): the same value as 0.3"],
        ["0.300", "three tenths, no hundredths and no thousandths (or 300 thousandths): the same value again"]]) +
    worked(2, p("Work out the number that is (a) 2 thousandths greater than 4.7143, &nbsp;(b) 4 hundredths greater than 0.486, &nbsp;(c) 8 tenths less than 3.259, &nbsp;(d) 1 hundredth greater than 0.999."),
           p("(a) The thousandths digit 1 becomes 3: <strong>4.7163</strong>.") +
           p("(b) 0.486 + 0.04: the hundredths digit 8 becomes 12, so carry 1 tenth: <strong>0.526</strong>.") +
           p("(c) 3.259 − 0.8: the tenths digit 2 is less than 8, so exchange 1 unit for 10 tenths: <strong>2.459</strong>.") +
           p("(d) 0.999 + 0.01 = <strong>1.009</strong>.") +
           p("Check: line the decimal points up in a column and add or subtract digit by digit.", "color:#4A5568;")))

s3 = card(h2("3. Converting Between Fractions, Decimals and Percentages") +
    p("<strong>Per cent</strong> means &ldquo;out of 100&rdquo;: 35% = 35/100 = 0.35. Figure 4.2 shows every conversion.") +
    fig("fig4-2-conversions.png", 2, "Moving between fractions, decimals and percentages, with 3/8 = 0.375 = 37.5% as the example.",
        "Three boxes: Fraction 3/8 at the top, Decimal 0.375 bottom left, Percentage 37.5% bottom right, with arrows both ways. Fraction to decimal: divide top by bottom. Decimal to fraction: write over 10, 100 or 1000, then simplify. Decimal to percentage: times 100. Percentage to decimal: divide by 100. Fraction to percentage: times 100%. Percentage to fraction: write over 100, then simplify.", 720) +
    worked(3, p("Copy and complete the table."),
           table(["Fraction", "Decimal", "Percentage", "Working"], [
               ["3/4", "<strong>0.75</strong>", "<strong>75%</strong>", "3 ÷ 4 = 0.75"],
               ["7/10", "<strong>0.7</strong>", "<strong>70%</strong>", "7 tenths"],
               ["5/8", "<strong>0.625</strong>", "<strong>62.5%</strong>", "5 ÷ 8 = 0.625"],
               ["<strong>7/20</strong>", "0.35", "<strong>35%</strong>", "35/100 = 7/20 (÷ 5)"],
               ["<strong>5/4 = 1 1/4</strong>", "1.25", "<strong>125%</strong>", "125/100 = 5/4 (÷ 25)"],
               ["<strong>17/20</strong>", "<strong>0.85</strong>", "85%", "85/100 = 17/20 (÷ 5)"],
               ["<strong>6/5 = 1 1/5</strong>", "<strong>1.2</strong>", "120%", "120/100 = 6/5 (÷ 20)"]]) +
           p("Check: a percentage over 100% is a number greater than 1, so it becomes an improper fraction or mixed number.", "color:#4A5568;")) +
    p("Learn the common equivalents: 1/2 = 0.5 = 50%, 1/4 = 0.25 = 25%, 3/4 = 0.75 = 75%, 1/5 = 0.2 = 20%, 1/8 = 0.125 = 12.5%, 1/10 = 0.1 = 10%, 1/100 = 0.01 = 1%.") +
    note("Take care", "To change a decimal to a percentage, multiply by 100: 0.05 = 5%, <strong>not</strong> 50%. Count the decimal places carefully: 0.5 = 50% but 0.05 = 5% and 0.005 = 0.5%."))

s4 = card(h2("4. Recurring Decimals (Extended)") +
    p("When you divide the numerator by the denominator, the division either stops (a <strong>terminating</strong> decimal, such as 3/8 = 0.375) or a block of digits repeats for ever (a <strong>recurring</strong> decimal). A fraction in its simplest form terminates only when its denominator has no prime factors other than 2 and 5.") +
    p("Dots show the repeating block: a dot over one digit means that digit repeats; dots over the first and last digits of a block mean the whole block repeats.") +
    table(["Fraction", "Decimal", "Dot notation"], [
        ["2/3", "0.666 666&hellip;", "0.6" + D],
        ["1/6", "0.166 666&hellip;", "0.16" + D],
        ["5/11", "0.454 545&hellip;", "0.4" + D + "5" + D],
        ["3/7", "0.428 571 428 571&hellip;", "0.4" + D + "2857" + "1" + D]]) +
    h3("Converting a recurring decimal to a fraction") +
    p("Call the decimal x. Multiply by 10, 100, 1000, &hellip; so that the repeating parts line up, then subtract to remove them.") +
    worked(4, p("Write each recurring decimal as a fraction in its simplest form: (a) 0.7" + D + ", &nbsp;(b) 0.4" + D + "5" + D + ", &nbsp;(c) 0.17" + D + "."),
           p("(a) x = 0.777&hellip;, so 10x = 7.777&hellip;. Subtract: 9x = 7, so <strong>x = 7/9</strong>.") +
           p("(b) x = 0.4545&hellip;; the block has 2 digits, so use 100x = 45.4545&hellip;. Subtract: 99x = 45, so x = 45/99 = <strong>5/11</strong>.") +
           p("(c) x = 0.1777&hellip;. 10x = 1.777&hellip; and 100x = 17.777&hellip;. Subtract: 90x = 16, so x = 16/90 = <strong>8/45</strong>.") +
           p("Check (c): 8 ÷ 45 = 0.1777&hellip; ✓. In (c) only the 7 repeats, so you need two multiples of x whose decimal parts match.", "color:#4A5568;")) +
    worked(5, p("(a) Write 7/12 as a recurring decimal. &nbsp;(b) Show that 2.03" + D + "6" + D + " = 112/55."),
           p("(a) 7 ÷ 12 = 0.58333&hellip; = <strong>0.583" + D + "</strong>.") +
           p("(b) x = 2.03636&hellip;. 10x = 20.3636&hellip; and 1000x = 2036.3636&hellip;. Subtract: 990x = 2016, so x = 2016/990. Divide by 18: x = <strong>112/55</strong> ✓.") +
           p("Check: 112/55 = 2 2/55, and 2 ÷ 55 = 0.03636&hellip; ✓.", "color:#4A5568;")) +
    note("Take care", "0.4" + D + "5" + D + " means 0.454545&hellip;, but 0.45" + D + " means 0.4555&hellip;: they are different numbers (5/11 and 41/90). Read where the dots are before you start."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;0.3 is smaller than 0.25, because 3 is smaller than 25.&rdquo;",
     "Compare place by place: 0.3 = 0.30 has 3 tenths and 0.25 has only 2 tenths, so <strong>0.3 &gt; 0.25</strong>."),
    ("&ldquo;0.5" + D + " = 5/10 = 1/2.&rdquo;",
     "0.5" + D + " = 0.555&hellip; is a recurring decimal. With x = 0.555&hellip;, 10x − x = 5, so 0.5" + D + " = <strong>5/9</strong>, which is more than 1/2.")])

apps = applications([
    ("Shopping", "A label saying &ldquo;1/4 off&rdquo; is a 25% discount; a price multiplied by 0.75 gives the sale price."),
    ("Sport statistics", "A basketball player who scores 17 of 20 free throws has a success rate of 17/20 = 0.85 = 85%."),
    ("Cooking", "Recipes use fractions (3/4 cup), while kitchen scales show decimals (0.75 kg); a cook converts between them."),
    ("Exam results", "A mark of 54 out of 72 is 54/72 = 3/4 = 75%, which lets you compare papers with different totals.")])

summ = summary([
    "Proper fractions are less than 1; improper fractions are 1 or more; mixed numbers combine a whole number and a proper fraction.",
    "Simplify a fraction by dividing the numerator and denominator by their HCF.",
    "Fraction → decimal: divide the numerator by the denominator. Decimal → fraction: write over 10, 100, 1000 and simplify.",
    "Decimal → percentage: × 100. Percentage → decimal: ÷ 100. Percentage → fraction: write over 100 and simplify.",
    "Extended: dots mark repeating digits (0.4" + D + "5" + D + " = 0.4545&hellip;).",
    "Extended: to convert a recurring decimal, let x = the decimal, multiply by a power of 10 to line up the repeats, subtract and solve."])

prac = practice([
    (p("(a) Write 45/60 in its simplest form. &nbsp;(b) Write 4 3/8 as an improper fraction. &nbsp;(c) Write 29/4 as a mixed number."),
     "(a) 3/4 &nbsp;(b) 35/8 &nbsp;(c) 7 1/4"),
    (p("Copy and complete the table.") +
     table(["Fraction", "Decimal", "Percentage"], [["3/8", "", ""], ["", "0.64", ""], ["", "", "4%"], ["1 3/5", "", ""]]),
     "3/8 = 0.375 = 37.5%; &nbsp;16/25 = 0.64 = 64%; &nbsp;1/25 = 0.04 = 4%; &nbsp;1 3/5 = 1.6 = 160%"),
    (p("(a) Write down the number that is 3 hundredths less than 5.02.") +
     p("(b) Write 0.045 as a fraction in its simplest form.") +
     p("(c) Write 7/40 as a percentage."),
     "(a) 4.99 &nbsp;(b) 45/1000 = 9/200 &nbsp;(c) 7 ÷ 40 = 0.175 = 17.5%"),
    (p("(a) Write 7/12 as a decimal, using recurring decimal notation.") +
     p("(b) Write 0.3" + D + "6" + D + " as a fraction in its simplest form."),
     "(a) 0.583" + D + " &nbsp;(b) 100x − x = 36, so x = 36/99 = 4/11"),
    (p("(a) Show that 0.24" + D + " = 11/45.") +
     p("(b) Hence write 0.24" + D + " + 0.7" + D + " as a mixed number."),
     "(a) x = 0.2444&hellip;; 100x − 10x = 24.444&hellip; − 2.444&hellip; = 22, so 90x = 22 and x = 22/90 = 11/45. &nbsp;(b) 0.7" + D + " = 7/9 = 35/45, so 11/45 + 35/45 = 46/45 = <strong>1 1/45</strong>")])

book = bookrefs([{'section': 'Section 1.1 <em>Arithmetic</em>: fractions, and fractions and decimals (including recurring decimals)', 'pages': '4&ndash;6', 'examples': 'Examples 1 and 2 on pages 5&ndash;6', 'exercise': 'Exercise 3 (page 4) and Exercise 4 (page 6)'}, {'section': 'Section 1.6 <em>Percentages</em>', 'pages': '28', 'examples': 'Example on page 28', 'exercise': 'Exercise 22 (page 28)'}])
res = resources(book, "C1.4 / E1.4", "13 (Core) and 33 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 5: Ordering",
                     "You will order fractions, decimals, percentages and negative numbers by size, and use the symbols =, ≠, &gt;, &lt;, ≥ and ≤.")]
HTML = lesson(N, "Fractions, Decimals and Percentages", "Topic 1: Number &middot; Lesson 4", parts)

# Recurring-decimal dots: combining dots render unevenly, so draw each dot above its digit with an inline-block.
import re as _re
HTML = _re.sub(r"(\d)&#775;", r'<span style="display:inline-block;text-align:center;line-height:1;vertical-align:baseline;">'
               r'<span style="display:block;font-size:0.9em;line-height:0.45;font-weight:bold;">&middot;</span>\1</span>', HTML)
