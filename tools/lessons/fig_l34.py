"""Figures for Lesson 34 (Length and Midpoint). Run: python3 fig_l34.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(34))
def ticks(a, b): return [v for v in range(a, b + 1) if v != 0]

# 34.1 length of PQ, P(1, -3), Q(4, 3)
f = Fig(820, 640)
ax = Axes(f, (100, 60, 620, 500), (-2.5, 6.5), (-4.5, 4.5))
ax.grid(range(-2, 7), range(-4, 5)); ax.axes(ticks(-2, 6), ticks(-4, 4))
ax.line(1, -3, 4, -3, GREEN, 3, "8 5"); ax.line(4, -3, 4, 3, GREEN, 3, "8 5")
ax.line(1, -3, 4, 3, RED, 4)
ax.dot(1, -3, NAVY, 7); ax.dot(4, 3, NAVY, 7)
ax.label(1, -3, "P(1, −3)", dx=-12, dy=6, anchor="end"); ax.label(4, 3, "Q(4, 3)", dx=12, dy=-4, anchor="start")
ax.label(2.5, -3, "4 − 1 = 3", dy=26, color=GREEN); ax.label(4, 0, "3 − (−3) = 6", dx=12, color=GREEN, anchor="start")
ax.label(2.3, 0.4, "PQ = √(3² + 6²)", dx=-10, color=RED, anchor="end")
f.save(os.path.join(OUT, "fig34-1-length.png"))

# 34.2 midpoint of A(2, 3) and B(8, -1)
f = Fig(820, 560)
ax = Axes(f, (100, 60, 620, 420), (-0.5, 9.5), (-2.5, 4.5))
ax.grid(range(0, 10), range(-2, 5)); ax.axes(range(1, 10), ticks(-2, 4))
ax.line(2, 3, 8, -1, BLUE, 4)
ax.line(5, 1, 5, 0, GREY, 2, "6 5"); ax.line(5, 1, 0, 1, GREY, 2, "6 5")
for (x, y, s, dx, dy, an, c) in [(2, 3, "A(2, 3)", -10, -10, "end", NAVY), (8, -1, "B(8, −1)", 12, 6, "start", NAVY), (5, 1, "M(5, 1)", 14, -10, "start", RED)]:
    ax.dot(x, y, c, 8 if c == RED else 7); ax.label(x, y, s, dx=dx, dy=dy, anchor=an, color=c)
ax.label(3.5, 2.9, "(2 + 8) ÷ 2 = 5", color=RED, size=16, anchor="start", dx=20)
ax.label(3.5, 2.4, "(3 + (−1)) ÷ 2 = 1", color=RED, size=16, anchor="start", dx=20)
f.save(os.path.join(OUT, "fig34-2-midpoint.png"))

# 34.3 triangle ABC with midpoint of BC
f = Fig(820, 600)
ax = Axes(f, (100, 60, 620, 460), (-3.5, 6.5), (-0.5, 6.5))
ax.grid(range(-3, 7), range(0, 7)); ax.axes(ticks(-3, 6), range(1, 7))
pts = [(1, 1), (5, 4), (-2, 5)]
s = " ".join("%.1f,%.1f" % (ax.X(x), ax.Y(y)) for x, y in pts)
f.add('<polygon points="%s" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="3"/>' % (s, ORANGE, ORANGE))
ax.line(1, 1, 1.5, 4.5, GREEN, 3, "8 5")
for (x, y, t, dx, dy, an) in [(1, 1, "A(1, 1)", 12, 12, "start"), (5, 4, "B(5, 4)", 12, 6, "start"), (-2, 5, "C(−2, 5)", -12, -6, "end")]:
    ax.dot(x, y, NAVY, 7); ax.label(x, y, t, dx=dx, dy=dy, anchor=an)
ax.dot(1.5, 4.5, RED, 7); ax.label(1.5, 4.5, "M(1.5, 4.5)", dy=-16, color=RED)
f.save(os.path.join(OUT, "fig34-3-triangle.png"))
print("figures written to", OUT)
