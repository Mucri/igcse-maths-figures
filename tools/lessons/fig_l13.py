"""Figures for Lesson 13 (Percentages). Run: python3 fig_l13.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, legend, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(13))

# Figure 13.1: multipliers for percentage change, forwards and in reverse
f = Fig(900, 400)
def box(x, y, top, sub, col):
    f.add('<rect x="%d" y="%d" width="230" height="86" rx="10" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="3"/>' % (x, y, col, col))
    f.text(x + 115, y + 38, top, 22, NAVY)
    f.text(x + 115, y + 66, sub, 18, col, bold=False)
def arrow(x1, x2, y, col, lab, up=True):
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x1, y, x2, y, col))
    d = 1 if x2 > x1 else -1
    f.add('<path d="M%d,%d l%d,-8 l0,16 z" fill="%s"/>' % (x2, y, -14 * d, col))
    f.text((x1 + x2) / 2, y + (-12 if up else 28), lab, 21, col)
box(60, 40, "Original 340", "100%", NAVY)
box(610, 40, "New price 391", "115% (increase 15%)", GREEN)
arrow(300, 600, 70, GREEN, "× 1.15")
arrow(600, 300, 110, ORANGE, "÷ 1.15 (reverse)", up=False)
box(60, 230, "Original 62", "100%", NAVY)
box(610, 230, "Sale price 52.70", "85% (decrease 15%)", RED)
arrow(300, 600, 260, RED, "× 0.85")
arrow(600, 300, 300, ORANGE, "÷ 0.85 (reverse)", up=False)
f.text(450, 375, "Multiplier = (100 ± percentage change) ÷ 100", 21, NAVY)
f.save(os.path.join(OUT, "fig13-1-multipliers.png"))

# Figure 13.2: 1000 dollars at 8% per year, simple and compound interest
f = Fig(900, 500)
ax = Axes(f, (110, 110, 620, 320), (0, 5.4), (900, 1520))
ax.grid(range(0, 6), range(900, 1501, 100))
ax.axes(range(0, 6), range(1000, 1501, 100), "years", "value ($)", origin=False)
ys = list(range(6))
simple = [1000 + 80 * y for y in ys]; comp = [1000 * 1.08 ** y for y in ys]
ax.curve(ys, simple, BLUE); ax.curve(ys, comp, ORANGE)
for y in ys:
    ax.dot(y, simple[y], BLUE, 6); ax.dot(y, comp[y], ORANGE, 6)
ax.label(5, comp[5], "1469.33", dx=14, dy=6, color=ORANGE, anchor="start")
ax.label(5, simple[5], "1400", dx=14, dy=6, color=BLUE, anchor="start")
legend(f, 330, 34, [(BLUE, "simple interest: +80 each year", None), (ORANGE, "compound interest: × 1.08 each year", None)], size=18, maxw=520)
f.save(os.path.join(OUT, "fig13-2-simple-compound.png"))
print("figures written to", OUT)
