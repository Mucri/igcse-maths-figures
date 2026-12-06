"""Figures for Lesson 19 (Algebraic Manipulation). Run: python3 fig_l19.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, rich, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(19))

def rect(f, x, y, w, h, fill, stroke=NAVY, dash=None, sw=3):
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="%s" stroke-width="%s"%s/>'
          % (x, y, w, h, fill, stroke, sw, (' stroke-dasharray="%s"' % dash) if dash else ""))

U = 46           # pixels per unit; x is drawn as 5 units
X = 5 * U

# Figure 19.1: area model for (x + 3)(x + 2)
f = Fig(640, 470)
x0, y0 = 110, 80
cols = [(X, "x", BLUE), (3 * U, "+3", ORANGE)]
rows = [(X, "x", BLUE), (2 * U, "+2", ORANGE)]
cells = [[("x", True, "#EBF4FF"), ("3x", False, "#FFF4E6")], [("2x", False, "#FFF4E6"), ("6", False, "#EAF7EF")]]
yy = y0
for i, (h, rl, rc) in enumerate(rows):
    xx = x0
    f.text(x0 - 24, yy + h / 2 + 9, rl, 26, rc, "end", italic=(rl == "x"))
    for j, (w, cl, cc) in enumerate(cols):
        if i == 0:
            f.text(xx + w / 2, y0 - 18, cl, 26, cc, italic=(cl == "x"))
        lab, sq, fill = cells[i][j]
        rect(f, xx, yy, w, h, fill)
        if sq:
            rich(f, xx + w / 2, yy + h / 2 + 11, [("x", False), ("2", True)], 32, NAVY, "middle")
        else:
            f.text(xx + w / 2, yy + h / 2 + 11, lab, 30, NAVY)
        xx += w
    yy += h
rich(f, 320, 440, [("(x + 3)(x + 2) = x", False), ("2", True), (" + 3x + 2x + 6 = x", False), ("2", True), (" + 5x + 6", False)], 24, NAVY, "middle")
f.save(os.path.join(OUT, "fig19-1-area-model.png"))

# Figure 19.3: completing the square for x^2 + 6x
f = Fig(560, 560)
x0, y0 = 50, 60
b = 3 * U
rect(f, x0, y0, X, X, "#EBF4FF")
rect(f, x0 + X, y0, b, X, "#FFF4E6")
rect(f, x0, y0 + X, X, b, "#FFF4E6")
rect(f, x0 + X, y0 + X, b, b, "#FDECEA", RED, "8 6", 2.5)
rich(f, x0 + X / 2, y0 + X / 2 + 11, [("x", False), ("2", True)], 32, NAVY, "middle")
f.text(x0 + X + b / 2, y0 + X / 2 + 10, "3x", 28, ORANGE)
f.text(x0 + X / 2, y0 + X + b / 2 + 10, "3x", 28, ORANGE)
f.text(x0 + X + b / 2, y0 + X + b / 2 - 2, "9", 28, RED)
f.text(x0 + X + b / 2, y0 + X + b / 2 + 24, "missing", 16, RED, bold=False)
f.text(x0 + X / 2, y0 - 16, "x", 24, BLUE, italic=True)
f.text(x0 + X + b / 2, y0 - 16, "3", 24, ORANGE)
f.text(x0 + X + b + 16, y0 + X + b / 2 + 8, "3", 24, ORANGE, "start")
f.text(x0 + X + b + 16, y0 + X / 2 + 8, "x", 24, BLUE, "start", italic=True)
rich(f, 280, 485, [("x", False), ("2", True), (" + 6x = (x + 3)", False), ("2", True), (" − 9", False)], 28, NAVY, "middle")
f.text(280, 530, "Half of 6 is 3; the missing corner is 3 × 3 = 9", 20, GREY, bold=False)
f.save(os.path.join(OUT, "fig19-3-completing-square.png"))

# Figure 19.2: factorising is the reverse of expanding
f = Fig(700, 270)
rect(f, 40, 95, 230, 80, "#F4F7F9", NAVY)
rect(f, 430, 95, 230, 80, "#F4F7F9", NAVY)
f.text(155, 147, "3x(2x + 3)", 30, NAVY)
rich(f, 545, 147, [("6x", False), ("2", True), (" + 9x", False)], 30, NAVY, "middle")
f.add('<line x1="285" y1="112" x2="400" y2="112" stroke="%s" stroke-width="4"/><path d="M415,112 l-16,-8 l0,16 z" fill="%s"/>' % (BLUE, BLUE))
f.add('<line x1="300" y1="160" x2="415" y2="160" stroke="%s" stroke-width="4"/><path d="M285,160 l16,-8 l0,16 z" fill="%s"/>' % (GREEN, GREEN))
f.text(350, 92, "expand", 22, BLUE)
f.text(350, 196, "factorise", 22, GREEN)
f.text(350, 245, "HCF of 6x² and 9x is 3x", 22, GREY, bold=False)
f.text(155, 42, "a product", 20, GREY, bold=False)
f.text(545, 42, "a sum of terms", 20, GREY, bold=False)
f.save(os.path.join(OUT, "fig19-2-expand-factorise.png"))
print("figures written to", OUT)
