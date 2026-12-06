"""Figures for Lesson 21 (Indices II). Run: python3 fig_l21.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, rich, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(21))

def boxes(f, x, y, n, col, w=38, gap=6, cross=0):
    """n letter boxes containing x, starting at (x, y); the first `cross` boxes are crossed out. Returns end x."""
    for k in range(n):
        bx = x + k * (w + gap)
        f.add('<rect x="%.1f" y="%.1f" width="%d" height="44" rx="6" fill="#FFFFFF" stroke="%s" stroke-width="2.5"/>' % (bx, y, w, col))
        f.text(bx + w / 2, y + 31, "x", 24, col, italic=True)
        if k < cross:
            f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3"/>' % (bx + 3, y + 41, bx + w - 3, y + 3, RED))
    return x + n * (w + gap) - gap

# Figure 21.1: why the rules work, by counting factors of x
f = Fig(730, 400)
rows = [(70, "Multiply: add the indices"), (195, "Divide: subtract the indices"), (320, "Power of a power: multiply the indices")]
for y, t in rows:
    f.text(30, y - 18, t, 19, GREY, "start", bold=False)
# x^3 * x^2
y = 70
rich(f, 30, y + 31, [("x", False), ("3", True), (" × x", False), ("2", True), (" =", False)], 26, NAVY)
e = boxes(f, 170, y, 3, BLUE)
f.text(e + 18, y + 31, "×", 26, NAVY)
e = boxes(f, e + 36, y, 2, ORANGE)
f.text(e + 22, y + 31, "=", 26, NAVY)
rich(f, e + 44, y + 31, [("x", False), ("3+2", True), (" = x", False), ("5", True)], 26, GREEN)
# x^5 / x^2
y = 195
rich(f, 30, y + 31, [("x", False), ("5", True), (" ÷ x", False), ("2", True), (" =", False)], 26, NAVY)
e = boxes(f, 170, y, 5, BLUE, cross=2)
f.text(e + 18, y + 31, "÷", 26, NAVY)
e = boxes(f, e + 36, y, 2, ORANGE, cross=2)
f.text(e + 22, y + 31, "=", 26, NAVY)
rich(f, e + 44, y + 31, [("x", False), ("5−2", True), (" = x", False), ("3", True)], 26, GREEN)
# (x^2)^3
y = 320
rich(f, 30, y + 31, [("(x", False), ("2", True), ("\u2002)", False), ("3", True), (" =", False)], 26, NAVY)
x0 = 170
for k in range(3):
    f.text(x0, y + 33, "(", 32, NAVY, bold=False)
    e = boxes(f, x0 + 14, y, 2, [BLUE, ORANGE, GREEN][k])
    f.text(e + 12, y + 33, ")", 32, NAVY, bold=False)
    x0 = e + 40
f.text(x0, y + 31, "=", 26, NAVY)
rich(f, x0 + 22, y + 31, [("x", False), ("2×3", True), (" = x", False), ("6", True)], 26, GREEN)
f.save(os.path.join(OUT, "fig21-1-why-rules-work.png"))

# Figure 21.2: graph of y = 2^x; each output value comes from exactly one x
f = Fig(900, 580)
ax = Axes(f, (120, 100, 640, 400), (-3, 5.8), (0, 36))
ax.grid(range(-3, 6), range(0, 37, 4))
ax.axes(range(-3, 6), range(0, 37, 4), "x", "y", origin=False)
ax.func(lambda x: 2 ** x, BLUE, xr=(-3, 5.15))
for xv in [-1, 0, 1, 2, 3, 4, 5]:
    ax.dot(xv, 2 ** xv, BLUE, 5)
ax.line(0, 32, 5, 32, ORANGE, 2.5, "8 6"); ax.line(5, 0, 5, 32, ORANGE, 2.5, "8 6")
ax.dot(5, 32, ORANGE, 8)
ax.label(5, 32, "2⁵ = 32", dx=-14, dy=-14, color=ORANGE, anchor="end")
ax.line(3, 0, 3, 8, GREEN, 2.5, "8 6"); ax.line(0, 8, 3, 8, GREEN, 2.5, "8 6")
ax.dot(3, 8, GREEN, 8)
ax.label(3, 8, "2³ = 8", dx=-14, dy=-14, color=GREEN, anchor="end")
rich(f, 450, 34, [("y = 2", False), ("x", True), (": to solve 2", False), ("x", True), (" = 32, read across from 32 and down to x = 5", False)], 20, NAVY, "middle")
f.save(os.path.join(OUT, "fig21-2-graph-2-to-x.png"))
print("figures written to", OUT)
