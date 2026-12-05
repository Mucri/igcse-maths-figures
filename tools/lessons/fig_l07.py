"""Figures for Lesson 7 (Indices I). Run: python3 fig_l07.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, rich, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(7))

# Figure 7.1: powers of 2, dividing by 2 each step
f = Fig(900, 330)
vals = [(4, "16"), (3, "8"), (2, "4"), (1, "2"), (0, "1"), (-1, "1/2"), (-2, "1/4"), (-3, "1/8")]
w = 105
for k, (n, v) in enumerate(vals):
    x = 30 + k * w
    col = BLUE if n > 0 else (ORANGE if n == 0 else RED)
    f.add('<rect x="%d" y="80" width="%d" height="120" rx="10" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (x, w - 15, col))
    rich(f, x + (w - 15) / 2, 125, [("2", False), (("%d" % n).replace("-", "−"), True)], 30, col, "middle")
    f.text(x + (w - 15) / 2, 180, v, 28, NAVY)
    if k < len(vals) - 1:
        f.add('<path d="M%d,%d Q%d,%d %d,%d" fill="none" stroke="%s" stroke-width="2.5"/>' % (x + 45, 210, x + 45 + w / 2, 255, x + 45 + w, 210, GREY))
        f.add('<path d="M%d,%d l-4,-13 l11,6 z" fill="%s"/>' % (x + 45 + w, 210, GREY))
        f.text(x + 45 + w / 2, 275, "÷ 2", 18, GREY, bold=False)
f.text(450, 45, "Each step to the right lowers the index by 1 and divides the value by 2", 21, NAVY)
rich(f, 450, 318, [("So 2", False), ("0", True), ("\u2002= 1 and 2", False), ("−n", True), ("\u2002= 1/2", False), ("n", True)], 24, ORANGE, "middle")
f.save(os.path.join(OUT, "fig7-1-powers-of-two.png"))

# Figure 7.2: unpacking a fractional negative index
f = Fig(900, 250)
steps = [([("8", False), ("−2/3", True)], "start"),
         ([("1 ÷ 8", False), ("2/3", True)], "negative: reciprocal"),
         ([("1 ÷ (∛8)", False), ("2", True)], "denominator 3: cube root"),
         ([("1 ÷ 2", False), ("2", True), ("\u2002= 1/4", False)], "numerator 2: square")]
xs = [90, 300, 530, 770]
for (parts, lab), x in zip(steps, xs):
    rich(f, x, 150, parts, 30, NAVY, "middle")
    f.text(x, 215, lab, 18, ORANGE if lab != "start" else GREY, bold=False)
for a, b in zip(xs[:-1], xs[1:]):
    m1, m2 = a + 75, b - 85
    f.add('<line x1="%d" y1="140" x2="%d" y2="140" stroke="%s" stroke-width="3"/>' % (m1, m2, BLUE))
    f.add('<path d="M%d,140 l-12,-6 l0,12 z" fill="%s"/>' % (m2 + 4, BLUE))
f.text(450, 60, "Read a fractional index in three parts", 22, NAVY)
f.save(os.path.join(OUT, "fig7-2-fractional-index.png"))
print("figures written to", OUT)
