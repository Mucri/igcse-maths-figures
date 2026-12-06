"""Figures for Lesson 35 (Equations of Linear Graphs). Run: python3 fig_l35.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, legend, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(35))
def ticks(a, b): return [v for v in range(a, b + 1) if v != 0]

# 35.1 two lines to identify
f = Fig(820, 680)
ax = Axes(f, (100, 70, 620, 540), (-2.5, 7.5), (-3.5, 6.5))
ax.grid(range(-2, 8), range(-3, 7)); ax.axes(ticks(-2, 7), ticks(-3, 6))
ax.func(lambda x: 2 * x - 1, BLUE); ax.func(lambda x: -2 / 3 * x + 4, ORANGE)
ax.label(3.2, 5.6, "line L", color=BLUE, anchor="end", size=19); ax.label(-1.6, 5.6, "line K", color=ORANGE, anchor="start", size=19)
for x, y in [(0, -1), (3, 5), (0, 4), (6, 0)]:
    ax.dot(x, y, RED, 6)
f.save(os.path.join(OUT, "fig35-1-two-lines.png"))

# 35.2 line through (-2, 3) and (4, -1)
f = Fig(820, 600)
ax = Axes(f, (100, 60, 620, 470), (-3.5, 5.5), (-2.5, 4.5))
ax.grid(range(-3, 6), range(-2, 5)); ax.axes(ticks(-3, 5), ticks(-2, 4))
ax.func(lambda x: (5 - 2 * x) / 3, BLUE)
ax.line(-2, 3, 4, 3, GREEN, 3, "8 5"); ax.line(4, 3, 4, -1, GREEN, 3, "8 5")
ax.dot(-2, 3, RED, 7); ax.dot(4, -1, RED, 7)
ax.label(-2, 3, "(−2, 3)", dx=-6, dy=-14, anchor="middle", color=RED); ax.label(4, -1, "(4, −1)", dx=12, dy=20, anchor="start", color=RED)
ax.label(1, 3, "run 6", dy=-12, color=GREEN); ax.label(4, 1, "fall 4", dx=12, color=GREEN, anchor="start")
ax.dot(0, 5 / 3, ORANGE, 6); ax.label(0, 5 / 3, "(0, 5/3)", dx=10, dy=26, anchor="start", color=ORANGE, size=16)
f.save(os.path.join(OUT, "fig35-2-two-points.png"))

# 35.3 x = 3 and y = -2 through (3, -2)
f = Fig(820, 560)
ax = Axes(f, (100, 70, 620, 420), (-3.5, 5.5), (-4.5, 3.5))
ax.grid(range(-3, 6), range(-4, 4)); ax.axes(ticks(-3, 5), ticks(-4, 3))
ax.line(3, -4.4, 3, 3.4, GREEN, 4); ax.line(-3.4, -2, 5.4, -2, ORANGE, 4)
ax.dot(3, -2, RED, 8); ax.label(3, -2, "(3, −2)", dx=12, dy=24, anchor="start", color=RED)
ax.label(3, 2.8, "x = 3", dx=12, color=GREEN, anchor="start"); ax.label(-2.8, -2, "y = −2", dy=-12, color=ORANGE, anchor="start")
f.save(os.path.join(OUT, "fig35-3-horizontal-vertical.png"))
print("figures written to", OUT)
