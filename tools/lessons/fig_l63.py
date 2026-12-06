"""Figures for Lesson 63 (Probability of Combined Events). Run: python3 fig_l63.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(63))
os.makedirs(OUT, exist_ok=True)

def tree(f, x0, y0, H, labs, p1, p2, results, head1="First", head2="Second", cols=(RED, BLUE)):
    """Two-stage tree. labs = (A, B) outcome names; p1 = (pA, pB); p2 = ((pAA, pAB), (pBA, pBB)); results = 4 strings."""
    xa, xb, xc = x0, x0 + 200, x0 + 420
    f.text(xa + 120, y0 - 18, head1, 16, GREY, "middle"); f.text(xb + 130, y0 - 18, head2, 16, GREY, "middle")
    ym = [y0 + H * 0.25, y0 + H * 0.75]
    for i in range(2):
        f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.5"/>' % (xa, y0 + H / 2, xb - 30, ym[i], NAVY))
        f.text(xb - 14, ym[i] + 7, labs[i], 20, cols[i], "start")
        f.text((xa + xb - 30) / 2 - 8, (y0 + H / 2 + ym[i]) / 2 + (-10 if i == 0 else 24), p1[i], 18, NAVY, "end")
        for j in range(2):
            ye = ym[i] + (j - 0.5) * H * 0.25
            f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.5"/>' % (xb + 20, ym[i], xc - 30, ye, NAVY))
            f.text(xc - 14, ye + 7, labs[j], 20, cols[j], "start")
            f.text((xb + xc) / 2 - 2, (ym[i] + ye) / 2 + (-8 if j == 0 else 22), p2[i][j], 17, NAVY, "end")
            f.text(xc + 50, ye + 7, results[2 * i + j], 17, GREY, "start")

# 63.1 sample space for two dice
f = Fig(940, 470)
x0, y0, c = 250, 60, 52
f.text(x0 + 3.5 * c, y0 - 28, "Second dice", 17, NAVY, "middle")
f.text(x0 - 60, y0 + 3.5 * c + 30, "First dice", 17, NAVY, "middle")
for i in range(1, 7):
    f.text(x0 + (i - 0.5) * c + c * 0, y0 + c * 0.0 - 0, "", 1)
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="#EDF2F7"/>' % (x0, y0, 7 * c, c))
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="#EDF2F7"/>' % (x0, y0, c, 7 * c))
f.text(x0 + c / 2, y0 + c / 2 + 7, "+", 20, NAVY, "middle")
for i in range(1, 7):
    f.text(x0 + (i + 0.5) * c, y0 + c / 2 + 7, str(i), 19, NAVY, "middle")
    f.text(x0 + c / 2, y0 + (i + 0.5) * c + 7, str(i), 19, NAVY, "middle")
    for j in range(1, 7):
        s = i + j
        if s == 7:
            f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" fill-opacity="0.25"/>' % (x0 + j * c, y0 + i * c, c, c, ORANGE))
        f.text(x0 + (j + 0.5) * c, y0 + (i + 0.5) * c + 7, str(s), 18, ORANGE if s == 7 else NAVY, "middle", s == 7)
for k in range(8):
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.5"/>' % (x0, y0 + k * c, x0 + 7 * c, y0 + k * c, GREY))
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.5"/>' % (x0 + k * c, y0, x0 + k * c, y0 + 7 * c, GREY))
f.text(x0 + 7 * c + 30, y0 + 3 * c, "Total of 7:", 17, ORANGE, "start")
f.text(x0 + 7 * c + 30, y0 + 3 * c + 30, "6 of the 36 cells", 17, ORANGE, "start")
f.save(os.path.join(OUT, "fig63-1-sample-space.png"))

# 63.2 and 63.3 trees: with and without replacement
for name, p2, res, title in [("fig63-2-tree-with-replacement.png", (("3/5", "2/5"), ("3/5", "2/5")), ["RR: 3/5 × 3/5 = 9/25", "RB: 3/5 × 2/5 = 6/25", "BR: 2/5 × 3/5 = 6/25", "BB: 2/5 × 2/5 = 4/25"], "With replacement"),
                             ("fig63-3-tree-without-replacement.png", (("2/4", "2/4"), ("3/4", "1/4")), ["RR: 3/5 × 2/4 = 6/20", "RB: 3/5 × 2/4 = 6/20", "BR: 2/5 × 3/4 = 6/20", "BB: 2/5 × 1/4 = 2/20"], "Without replacement")]:
    f = Fig(860, 400)
    tree(f, 40, 50, 320, ("R", "B"), ("3/5", "2/5"), p2, res, "First ball", "Second ball")
    f.text(430, 392, title, 17, NAVY, "middle")
    f.save(os.path.join(OUT, name))
print("ok")
