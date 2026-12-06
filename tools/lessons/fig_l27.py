"""Figures for Lesson 27 (Graphs of Functions). Run: python3 fig_l27.py"""
import sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, legend, rich, rich_legend, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(27))

# Figure 27.1: y = x^2 + 2x - 2 with y = 3 and y = x + 2
f = Fig(900, 640)
ax = Axes(f, (150, 130, 600, 440), (-4.6, 2.6), (-4.5, 7.5))
ax.grid([k * 0.5 for k in range(-9, 6)], range(-4, 8))
ax.axes([-4, -3, -2, -1, 1, 2], [-4, -2, 2, 4, 6])
q = lambda x: x * x + 2 * x - 2
ax.line(-1, -4.5, -1, 7.5, GREY, 2, "6 5")
ax.func(q, BLUE, xr=(-4.15, 2.15))
for x in range(-4, 3):
    ax.dot(x, q(x), BLUE, 5)
ax.func(lambda x: 3, ORANGE, xr=(-4.6, 2.6))
ax.func(lambda x: x + 2, GREEN, xr=(-4.6, 2.6))
r1, r2 = -1 - 3 ** 0.5, -1 + 3 ** 0.5
for r in (r1, r2): ax.dot(r, 0, RED, 7)
s1, s2 = -1 - 6 ** 0.5, -1 + 6 ** 0.5
for s in (s1, s2): ax.dot(s, 3, ORANGE, 7)
t1, t2 = (-1 - 17 ** 0.5) / 2, (-1 + 17 ** 0.5) / 2
for t in (t1, t2): ax.dot(t, t + 2, GREEN, 7)
ax.label(r1, 0, "−2.7", dx=-10, dy=-12, color=RED, anchor="end", size=17)
ax.label(r2, 0, "0.7", dx=10, dy=-12, color=RED, anchor="start", size=17)
ax.label(-1, -3, "(−1, −3)", dx=12, dy=26, color=NAVY, anchor="start", size=17)
ax.label(-1, 7.5, "x = −1", dx=8, dy=14, color=GREY, anchor="start", size=17)
legend(f, 60, 40, [(BLUE, "y = x² + 2x − 2", None), (ORANGE, "y = 3", None), (GREEN, "y = x + 2", None), (GREY, "line of symmetry", "6 5")], size=18, maxw=800)
f.save(os.path.join(OUT, "fig27-1-quadratic.png"))

# Figure 27.2: y = 4/x and y = 5 - x
f = Fig(900, 640)
ax = Axes(f, (150, 110, 600, 460), (-6, 6), (-8.5, 8.5))
ax.grid(range(-6, 7), range(-8, 9, 2))
ax.func(lambda x: 4 / x, BLUE, xr=(-6, -0.47))
ax.func(lambda x: 4 / x, BLUE, xr=(0.47, 6))
ax.func(lambda x: 5 - x, ORANGE, xr=(-3.5, 6))
for x in (-4, -2, -1, -0.5, 0.5, 1, 2, 4):
    ax.dot(x, 4 / x, BLUE, 5)
ax.axes([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5], [-8, -6, -4, -2, 2, 4, 6, 8])
ax.dot(1, 4, RED, 8); ax.dot(4, 1, RED, 8)
ax.label(1, 4, "(1, 4)", dx=14, dy=-8, color=RED, anchor="start")
ax.label(4, 1, "(4, 1)", dx=4, dy=-20, color=RED, anchor="start")
legend(f, 200, 40, [(BLUE, "y = 4/x", None), (ORANGE, "y = 5 − x", None)], size=19, maxw=600)
f.save(os.path.join(OUT, "fig27-2-reciprocal.png"))

# Figure 27.3: y = x^3 - 3x + 1 with y = 2
f = Fig(900, 620)
ax = Axes(f, (150, 110, 600, 440), (-2.3, 2.3), (-2.5, 4.5))
ax.grid([k * 0.5 for k in range(-4, 5)], [k * 0.5 for k in range(-5, 10)])
c = lambda x: x ** 3 - 3 * x + 1
ax.func(c, BLUE, xr=(-2.12, 2.12))
for x in np.arange(-2, 2.01, 0.5):
    ax.dot(x, c(x), BLUE, 5)
ax.func(lambda x: 2, ORANGE, xr=(-2.3, 2.3))
for r in (-1.879, 0.347, 1.532): ax.dot(r, 0, RED, 7)
for r in (-1.532, -0.347, 1.879): ax.dot(r, 2, ORANGE, 7)
ax.axes([-2, -1.5, -1, -0.5, 0.5, 1, 1.5, 2], [-2, -1, 1, 2, 3, 4])
ax.label(-1.879, 0, "−1.9", dx=-6, dy=-14, color=RED, anchor="end", size=17)
ax.label(0.347, 0, "0.3", dx=8, dy=-14, color=RED, anchor="start", size=17)
ax.label(1.532, 0, "1.5", dx=-8, dy=-14, color=RED, anchor="end", size=17)
legend(f, 200, 40, [(BLUE, "y = x³ − 3x + 1", None), (ORANGE, "y = 2", None)], size=19, maxw=600)
f.save(os.path.join(OUT, "fig27-3-cubic.png"))

# Figure 27.4: y = 2^x with y = x + 2 and y = 5
f = Fig(900, 620)
ax = Axes(f, (150, 110, 600, 440), (-3.3, 3.3), (-1.5, 9))
ax.grid([k * 0.5 for k in range(-6, 7)], range(-1, 10))
ax.axes([-3, -2, -1, 1, 2, 3], [2, 4, 6, 8])
ax.func(lambda x: 2 ** x, BLUE, xr=(-3.3, 3.15))
for x in range(-3, 4):
    ax.dot(x, 2 ** x, BLUE, 5)
ax.func(lambda x: x + 2, GREEN, xr=(-3.3, 3.3))
ax.func(lambda x: 5, ORANGE, xr=(-3.3, 3.3))
ax.dot(-1.690, 0.310, RED, 8); ax.dot(2, 4, RED, 8)
ax.label(-1.690, 0.31, "(−1.7, 0.3)", dx=-10, dy=-16, color=RED, anchor="end", size=17)
ax.label(2, 4, "(2, 4)", dx=-14, dy=-14, color=RED, anchor="end", size=17)
ax.dot(np.log2(5), 5, ORANGE, 7)
ax.line(np.log2(5), 0, np.log2(5), 5, ORANGE, 2, "6 5")
ax.label(np.log2(5), 0, "2.3", dx=8, dy=-10, color=ORANGE, anchor="start", size=17)
rich_legend(f, 120, 40, [(BLUE, [("y = 2", False), ("x", True)], None), (GREEN, [("y = x + 2", False)], None), (ORANGE, [("y = 5", False)], None)], size=19, maxw=700)
f.save(os.path.join(OUT, "fig27-4-exponential.png"))
print("figures written to", OUT)
