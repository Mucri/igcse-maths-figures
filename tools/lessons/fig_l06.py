"""Figures for Lesson 6 (The Four Operations). Run: python3 fig_l06.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(6))

def mn(v): return ("%d" % v).replace("-", "−")

# Figure 6.1: adding and subtracting a negative number on a number line
f = Fig(900, 400)
lo, hi, x0, x1 = 0, 18, 60, 840
X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
for y, start, end, col, lab in [(150, 10, 4, RED, "10 + (−6) = 4: adding a negative moves left"),
                                (330, 10, 16, BLUE, "10 − (−6) = 16: subtracting a negative moves right")]:
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x0 - 15, y, x1 + 15, y, NAVY))
    for v in range(lo, hi + 1):
        f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="2"/>' % (X(v), y - 8, X(v), y + 8, NAVY))
        if v % 2 == 0: f.text(X(v), y + 32, str(v), 18, NAVY, bold=False)
    xs, xe = X(start), X(end)
    f.add('<path d="M%.1f,%d Q%.1f,%d %.1f,%d" fill="none" stroke="%s" stroke-width="3.5"/>' % (xs, y - 12, (xs + xe) / 2, y - 90, xe, y - 12, col))
    d = -1 if end < start else 1
    f.add('<path d="M%.1f,%d l%d,-16 l%d,4 z" fill="%s"/>' % (xe, y - 10, -6 * d, 12 * d, col))
    f.add('<circle cx="%.1f" cy="%d" r="8" fill="%s"/>' % (xs, y, NAVY))
    f.add('<circle cx="%.1f" cy="%d" r="8" fill="%s"/>' % (xe, y, col))
    f.text(450, y - 100, lab, 21, col)
f.save(os.path.join(OUT, "fig6-1-directed-numbers.png"))

# Figure 6.2: number pyramids (addition, subtraction, multiplication)
f = Fig(1200, 350)
def pyramid(ox, base, op, title, given_top=False):
    rows = [base]
    while len(rows[-1]) > 1:
        r = rows[-1]; rows.append([op(r[i], r[i + 1]) for i in range(len(r) - 1)])
    w, h = 84, 52
    for k, r in enumerate(rows):
        y = 235 - k * (h + 6)
        xs = ox + k * w / 2
        for i, v in enumerate(r):
            x = xs + i * w
            given = (k == 0)
            f.add('<rect x="%.1f" y="%d" width="%d" height="%d" fill="%s" stroke="%s" stroke-width="2.5"/>' % (x, y, w - 4, h, "#FFFFFF" if given else "#EBF4FF", NAVY))
            f.text(x + (w - 4) / 2, y + 35, mn(v), 24, NAVY if given else BLUE)
    f.text(ox + 2 * w - 2, 330, title, 21, ORANGE)
pyramid(30, [-1, -2, -1, 2], lambda a, b: a + b, "Addition: sum of the two below")
pyramid(420, [-1, -2, -1, 3], lambda a, b: a - b, "Subtraction: left minus right")
pyramid(810, [-1, -2, -1, 2], lambda a, b: a * b, "Multiplication: product")
f.save(os.path.join(OUT, "fig6-2-pyramids.png"))
print("figures written to", OUT)
