"""Figures for Lesson 28 (Sketching Curves). Run: python3 fig_l28.py
Sketch style: no grid or scale, only the key points labelled."""
import sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, legend, rich, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(28))

def panel(f, box, xr, yr, title=None, tparts=None, size=20):
    ax = Axes(f, box, xr, yr)
    ax.axes((), (), size=size)
    x0, y0, w, h = box
    if tparts:
        rich(f, x0 + w / 2, y0 - 40, tparts, size + 1, NAVY, "middle")
    elif title:
        f.text(x0 + w / 2, y0 - 40, title, size + 1, NAVY)
    return ax

# Figure 28.1: the shapes to recognise
f = Fig(900, 700)
W, H = 220, 170
cols = [40, 330, 620]; rows = [90, 420]
specs = [
    ("linear  y = 2x + 1", lambda x: 2 * x + 1, (-3, 3), (-4, 5), None),
    ("quadratic  y = x² − 2", lambda x: x * x - 2, (-3, 3), (-3, 6), None),
    ("quadratic  y = 4 − x²", lambda x: 4 - x * x, (-3, 3), (-4, 5.5), None),
    ("cubic  y = x³ − 3x", lambda x: x ** 3 - 3 * x, (-2.6, 2.6), (-5, 5), None),
    ("reciprocal  y = 2/x", lambda x: 2 / x, (-4, 4), (-5, 5), "recip"),
    (None, lambda x: 2 ** x, (-3, 3), (-1.5, 8.5), "exp"),
]
for k, (t, fn, xr, yr, kind) in enumerate(specs):
    box = (cols[k % 3] + 20, rows[k // 3] + 40, W - 30, H)
    if kind == "exp":
        ax = panel(f, box, xr, yr, tparts=[("exponential  y = 2", False), ("x", True)], size=18)
    else:
        ax = panel(f, box, xr, yr, t, size=18)
    col = [BLUE, BLUE, ORANGE, GREEN, RED, NAVY][k]
    if kind == "recip":
        ax.func(fn, col, xr=(-4, -0.4)); ax.func(fn, col, xr=(0.4, 4))
    else:
        ax.func(fn, col, xr=(xr[0] + 0.05, xr[1] - 0.05))
f.save(os.path.join(OUT, "fig28-1-shapes.png"))

# Figure 28.2: quadratic sketches
f = Fig(900, 500)
ax = panel(f, (60, 120, 360, 320), (-2.6, 4.6), (-5.2, 4.5), "y = x² − 2x − 3 = (x − 1)² − 4")
ax.line(1, -5.2, 1, 4.5, GREY, 2, "6 5")
ax.func(lambda x: x * x - 2 * x - 3, BLUE, xr=(-2.3, 4.3))
for (px, py) in [(-1, 0), (3, 0), (0, -3), (1, -4)]: ax.dot(px, py, RED, 6)
ax.label(-1, 0, "(−1, 0)", dx=-8, dy=-12, anchor="end", size=18)
ax.label(3, 0, "(3, 0)", dx=10, dy=-12, anchor="start", size=18)
ax.label(0, -3, "(0, −3)", dx=-10, dy=6, anchor="end", size=18)
ax.label(1, -4, "min (1, −4)", dx=10, dy=22, anchor="start", size=18, color=RED)
ax.label(1, 4.5, "x = 1", dx=8, dy=16, anchor="start", size=17, color=GREY)
ax = panel(f, (500, 120, 360, 320), (-1.6, 5.6), (-5.2, 3), "y = −x² + 4x − 3 = −(x − 2)² + 1")
ax.line(2, -5.2, 2, 3, GREY, 2, "6 5")
ax.func(lambda x: -x * x + 4 * x - 3, ORANGE, xr=(-0.4, 4.4))
for (px, py) in [(1, 0), (3, 0), (0, -3), (2, 1)]: ax.dot(px, py, RED, 6)
ax.label(1, 0, "(1, 0)", dx=-10, dy=-10, anchor="end", size=18)
ax.label(3, 0, "(3, 0)", dx=10, dy=-10, anchor="start", size=18)
ax.label(0, -3, "(0, −3)", dx=-10, dy=6, anchor="end", size=18)
ax.label(2, 1, "max (2, 1)", dy=-14, size=18, color=RED)
ax.label(2, -5.2, "x = 2", dx=8, dy=-6, anchor="start", size=17, color=GREY)
f.save(os.path.join(OUT, "fig28-2-quadratic-sketches.png"))

# Figure 28.3: cubic sketches
f = Fig(900, 500)
ax = panel(f, (60, 120, 360, 320), (-3, 4), (-11, 11), "y = x³ − x² − 6x = x(x − 3)(x + 2)")
ax.func(lambda x: x ** 3 - x * x - 6 * x, BLUE, xr=(-2.5, 3.55))
for px in (-2, 0, 3): ax.dot(px, 0, RED, 6)
ax.label(-2, 0, "−2", dx=-10, dy=-12, anchor="end", size=18)
ax.label(3, 0, "3", dx=-10, dy=-12, anchor="end", size=18)
ax = panel(f, (500, 120, 360, 320), (-2.6, 3.6), (-21, 16), "y = 2x³ − 16")
ax.func(lambda x: 2 * x ** 3 - 16, ORANGE, xr=(-1.4, 2.75))
ax.dot(2, 0, RED, 6); ax.dot(0, -16, RED, 6)
ax.label(2, 0, "(2, 0)", dx=-12, dy=-12, anchor="end", size=18)
ax.label(0, -16, "(0, −16)", dx=12, dy=8, anchor="start", size=18)
f.save(os.path.join(OUT, "fig28-3-cubic-sketches.png"))

# Figure 28.4: reciprocal and exponential sketches with asymptotes
f = Fig(900, 500)
ax = panel(f, (60, 120, 360, 320), (-6, 9), (-9, 6), "y = 6/x − 2")
ax.line(-6, -2, 9, -2, GREY, 2.5, "8 6")
ax.func(lambda x: 6 / x - 2, BLUE, xr=(-6, -0.8)); ax.func(lambda x: 6 / x - 2, BLUE, xr=(0.75, 9))
ax.dot(3, 0, RED, 6)
ax.label(3, 0, "(3, 0)", dx=6, dy=-12, anchor="start", size=18)
ax.label(9, -2, "y = −2", dx=-4, dy=24, anchor="end", size=17, color=GREY)
ax.label(0, 6, "x = 0", dx=-12, dy=18, anchor="end", size=17, color=GREY)
ax = panel(f, (500, 120, 360, 320), (-1.8, 5.5), (-2.2, 8), None,
           tparts=[("y = 5 × 0.5", False), ("\u2009x", True), (" − 1", False)])
ax.line(-1.8, -1, 5.5, -1, GREY, 2.5, "8 6")
ax.func(lambda x: 5 * 0.5 ** x - 1, ORANGE, xr=(-0.75, 5.5))
ax.dot(0, 4, RED, 6); ax.dot(np.log2(5), 0, RED, 6)
ax.label(0, 4, "(0, 4)", dx=12, dy=-6, anchor="start", size=18)
ax.label(np.log2(5), 0, "(2.32, 0)", dx=6, dy=-14, anchor="start", size=18)
ax.label(5.5, -1, "y = −1", dx=-4, dy=24, anchor="end", size=17, color=GREY)
f.save(os.path.join(OUT, "fig28-4-asymptotes.png"))
print("figures written to", OUT)
