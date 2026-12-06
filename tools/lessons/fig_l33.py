"""Figures for Lesson 33 (Gradient of Linear Graphs). Run: python3 fig_l33.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, legend, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(33))
def ticks(a, b): return [v for v in range(a, b + 1) if v != 0]

# 33.1 four panels: positive, negative, zero, undefined
f = Fig(900, 830)
panels = [((60, 60), "Positive gradient", lambda x: 1.5 * x - 1, None),
          ((500, 60), "Negative gradient", lambda x: -x + 2, None),
          ((60, 470), "Zero gradient (horizontal)", lambda x: 2 + 0 * x, None),
          ((500, 470), "Undefined (vertical)", None, 1.5)]
for (px, py), title, fn, vx in panels:
    f.text(px + 170, py - 10, title, 20, NAVY)
    ax = Axes(f, (px + 20, py + 50, 300, 280), (-3, 3), (-3, 3))
    ax.grid(range(-3, 4), range(-3, 4)); ax.axes([], [], size=15)
    if fn: ax.func(fn, [BLUE, ORANGE, GREEN][panels.index(((px, py), title, fn, vx))], 4)
    else: ax.line(vx, -3, vx, 3, RED, 4)
f.save(os.path.join(OUT, "fig33-1-types-of-gradient.png"))

# 33.2 gradient triangle from a grid, different scales on the axes
f = Fig(820, 640)
ax = Axes(f, (100, 60, 620, 500), (-0.5, 10.5), (-5, 52))
ax.grid(range(0, 11), range(0, 51, 5)); ax.axes(range(1, 11), range(10, 51, 10), xlabel="x", ylabel="y")
ax.func(lambda x: 4 * x + 6, BLUE, xr=(0, 10.5))
ax.line(2, 14, 8, 14, GREEN, 3, "8 5"); ax.line(8, 14, 8, 38, GREEN, 3, "8 5")
ax.dot(2, 14, RED, 7); ax.dot(8, 38, RED, 7)
ax.label(2, 14, "(2, 14)", dx=-10, dy=-10, anchor="end", color=RED); ax.label(8, 38, "(8, 38)", dx=-10, dy=-10, anchor="end", color=RED)
ax.label(5, 14, "run = 8 − 2 = 6", dy=28, color=GREEN); ax.label(8, 26, "rise = 38 − 14 = 24", dx=12, color=GREEN, anchor="start")
f.save(os.path.join(OUT, "fig33-2-gradient-triangle.png"))

# 33.3 gradient from two points with negative gradient
f = Fig(820, 620)
ax = Axes(f, (100, 60, 620, 480), (-4.5, 5.5), (-3.5, 6.5))
ax.grid(range(-4, 6), range(-3, 7)); ax.axes(ticks(-4, 5), ticks(-3, 6))
ax.func(lambda x: -1.5 * x + 3, ORANGE)
ax.line(-2, 6, -2, -3, GREEN, 3, "8 5"); ax.line(-2, -3, 4, -3, GREEN, 3, "8 5")
ax.dot(-2, 6, RED, 7); ax.dot(4, -3, RED, 7)
ax.label(-2, 6, "A(−2, 6)", dx=12, dy=-4, anchor="start", color=RED); ax.label(4, -3, "B(4, −3)", dx=12, dy=-8, anchor="start", color=RED)
ax.label(-2, 2.2, "−3 − 6", dx=-10, color=GREEN, anchor="end", size=17); ax.label(-2, 1.4, "= −9", dx=-10, color=GREEN, anchor="end", size=17)
ax.label(1, -3, "4 − (−2) = 6", dy=26, color=GREEN, size=16)
f.save(os.path.join(OUT, "fig33-3-two-points.png"))
print("figures written to", OUT)
