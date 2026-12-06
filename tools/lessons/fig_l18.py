"""Figures for Lesson 18 (Introduction to Algebra). Run: python3 fig_l18.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(18))

def box(f, x, y, w, h, stroke, fill, r=12):
    f.add('<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s" stroke="%s" stroke-width="3"/>' % (x, y, w, h, r, fill, stroke))

def arrow(f, x1, y, x2, color=GREY):
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x1, y, x2 - 12, y, color))
    f.add('<path d="M%d,%d l-14,-7 l0,14 z" fill="%s"/>' % (x2, y, color))

# Figure 18.1: a number machine n -> x2 -> -3 -> 2n - 3, with a letter and with numbers
f = Fig(650, 360)
cols = [45, 185, 390, 585]          # centres: input, x2 machine, -3 machine, output
f.text(325, 36, "A number machine: double, then subtract 3", 22, NAVY)
rows = [(120, ["n", "2n", "2n − 3"], BLUE), (225, ["6", "12", "9"], GREEN), (315, ["−1", "−2", "−5"], ORANGE)]
for k, (y, vals, col) in enumerate(rows):
    f.text(cols[0], y + 9, vals[0], 28, col, italic=(k == 0))
    arrow(f, cols[0] + 40, y, cols[1] - 70)
    f.text((cols[1] + cols[2]) / 2, y - 14, vals[1], 22, col, italic=(k == 0))
    arrow(f, cols[1] + 70, y, cols[2] - 70)
    arrow(f, cols[2] + 70, y, cols[3] - 52)
    f.text(cols[3], y + 9, vals[2], 28, col, italic=(k == 0))
    for c, lab in ((cols[1], "× 2"), (cols[2], "− 3")):
        box(f, c - 65, y - 30, 130, 60, NAVY, "#F4F7F9")
        f.text(c, y + 10, lab, 26, NAVY)
f.text(cols[0], 175, "input", 17, GREY, bold=False)
f.text(cols[3], 175, "output", 17, GREY, bold=False)
f.save(os.path.join(OUT, "fig18-1-number-machine.png"))

# Figure 18.2: rectangle l = 7 cm, w = 4 cm drawn on a 1 cm grid
f = Fig(620, 420)
u = 62; x0, y0 = 100, 70; L, Wd = 7, 4
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="#EBF4FF" stroke="none"/>' % (x0, y0, L * u, Wd * u))
for i in range(L + 1):
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#90CDF4" stroke-width="1.5"/>' % (x0 + i * u, y0, x0 + i * u, y0 + Wd * u))
for j in range(Wd + 1):
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#90CDF4" stroke-width="1.5"/>' % (x0, y0 + j * u, x0 + L * u, y0 + j * u))
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="4"/>' % (x0, y0, L * u, Wd * u, NAVY))
f.text(x0 + L * u / 2, y0 - 18, "length l = 7 cm", 22, BLUE)
f.text(x0 - 16, y0 + Wd * u / 2 - 4, "w = 4", 22, ORANGE, "end")
f.text(x0 - 16, y0 + Wd * u / 2 + 22, "cm", 22, ORANGE, "end")
f.text(x0 + L * u / 2, y0 + Wd * u + 50, "A = lw = 7 × 4 = 28 cm²  (28 squares of 1 cm²)", 22, NAVY)
f.text(x0 + L * u / 2, y0 + Wd * u + 84, "P = 2l + 2w = 2 × 7 + 2 × 4 = 22 cm", 22, GREEN)
f.save(os.path.join(OUT, "fig18-2-rectangle-formula.png"))
print("figures written to", OUT)
