"""Figures for Lesson 36 (Parallel Lines). Run: python3 fig_l36.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, legend, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(36))
def ticks(a, b): return [v for v in range(a, b + 1) if v != 0]

# 36.1 family y = 2x + c
f = Fig(820, 700)
ax = Axes(f, (100, 100, 620, 540), (-4.5, 4.5), (-5.5, 6.5))
ax.grid(range(-4, 5), range(-5, 7)); ax.axes(ticks(-4, 4), ticks(-5, 6))
for c, col in [(2, BLUE), (0, GREEN), (-3, ORANGE)]:
    ax.func(lambda x, c=c: 2 * x + c, col); ax.dot(0, c, col, 6)
legend(f, 110, 40, [(BLUE, "y = 2x + 2", None), (GREEN, "y = 2x", None), (ORANGE, "y = 2x − 3", None)])
f.save(os.path.join(OUT, "fig36-1-family.png"))

# 36.2 y = 4x - 1 and the parallel line through (1, -3)
f = Fig(820, 700)
ax = Axes(f, (100, 100, 620, 540), (-2.5, 3.5), (-8.5, 6.5))
ax.grid(range(-2, 4), range(-8, 7)); ax.axes(ticks(-2, 3), [v for v in range(-8, 7, 2) if v])
ax.func(lambda x: 4 * x - 1, BLUE); ax.func(lambda x: 4 * x - 7, ORANGE)
ax.dot(1, -3, RED, 8); ax.label(1, -3, "(1, −3)", dx=14, dy=8, anchor="start", color=RED)
ax.dot(0, -7, ORANGE, 6); ax.label(0, -7, "(0, −7)", dx=-12, dy=6, anchor="end", color=ORANGE)
legend(f, 110, 40, [(BLUE, "y = 4x − 1", None), (ORANGE, "y = 4x − 7", None)])
f.save(os.path.join(OUT, "fig36-2-parallel-through-point.png"))

# 36.3 parallelogram ABCD
f = Fig(820, 620)
ax = Axes(f, (100, 60, 620, 480), (-1.5, 6.5), (-0.5, 7))
ax.grid(range(-1, 7), range(0, 8)); ax.axes(ticks(-1, 6), range(1, 8))
pts = [(0, 1), (4, 3), (5, 6), (1, 4)]
s = " ".join("%.1f,%.1f" % (ax.X(x), ax.Y(y)) for x, y in pts)
f.add('<polygon points="%s" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="3"/>' % (s, BLUE, BLUE))
for (x, y, t, dx, dy, an, c) in [(0, 1, "A(0, 1)", -12, 16, "end", NAVY), (4, 3, "B(4, 3)", 12, 10, "start", NAVY),
                                  (5, 6, "C(5, 6)", 12, -4, "start", NAVY), (1, 4, "D", -12, -6, "end", RED)]:
    ax.dot(x, y, c, 7); ax.label(x, y, t, dx=dx, dy=dy, anchor=an, color=c)
ax.label(2, 2, "gradient ½", dx=6, dy=26, color=GREEN, size=16, anchor="start")
ax.label(4.5, 4.5, "gradient 3", dx=14, color=GREEN, size=16, anchor="start")
f.save(os.path.join(OUT, "fig36-3-parallelogram.png"))
print("figures written to", OUT)
