"""Figures for Lesson 32 (Drawing Linear Graphs). Run: python3 fig_l32.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, legend, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(32))
def ticks(a, b): return [v for v in range(a, b + 1) if v != 0]

# 32.1 y = 2x - 3 from a table of values
f = Fig(820, 760)
ax = Axes(f, (90, 60, 620, 640), (-2.5, 4.5), (-8, 6.5))
ax.grid(range(-2, 5), range(-7, 7)); ax.axes(ticks(-2, 4), ticks(-7, 6))
ax.func(lambda x: 2 * x - 3, BLUE, xr=(-2.3, 4.3))
for x in range(-2, 5):
    y = 2 * x - 3; ax.dot(x, y, RED, 7)
    ax.label(x, y, ("(%d, %d)" % (x, y)).replace("-", "−"), dx=14, dy=6, anchor="start", size=16, color=RED)
ax.label(3.2, 5.6, "y = 2x − 3", color=BLUE, size=20, anchor="end")
f.save(os.path.join(OUT, "fig32-1-table-of-values.png"))

# 32.2 gradient-intercept: y = 1/2 x + 1 and y = -2x + 5
f = Fig(820, 730)
ax = Axes(f, (90, 100, 620, 570), (-3.5, 5.5), (-3.5, 7.5))
ax.grid(range(-3, 6), range(-3, 8)); ax.axes(ticks(-3, 5), ticks(-3, 7))
ax.func(lambda x: 0.5 * x + 1, BLUE); ax.func(lambda x: -2 * x + 5, ORANGE)
ax.dot(0, 1, BLUE, 7); ax.line(0, 1, 2, 1, GREEN, 3, "7 5"); ax.line(2, 1, 2, 2, GREEN, 3, "7 5"); ax.dot(2, 2, BLUE, 7)
ax.label(1, 1, "2 right", dy=24, color=GREEN, size=16); ax.label(2, 1.5, "1 up", dx=8, color=GREEN, size=16, anchor="start")
ax.dot(0, 5, ORANGE, 7); ax.line(0, 5, 1, 5, GREEN, 3, "7 5"); ax.line(1, 5, 1, 3, GREEN, 3, "7 5"); ax.dot(1, 3, ORANGE, 7)
ax.label(0.5, 5, "1 right", dy=-12, color=GREEN, size=16); ax.label(1, 4, "2 down", dx=8, color=GREEN, size=16, anchor="start")
legend(f, 110, 40, [(BLUE, "y = ½x + 1", None), (ORANGE, "y = −2x + 5", None)])
f.save(os.path.join(OUT, "fig32-2-gradient-intercept.png"))

# 32.3 3x + 2y = 6 by intercepts, x = -1 and y = 4
f = Fig(820, 670)
ax = Axes(f, (90, 100, 620, 510), (-3.5, 5.5), (-3.5, 5.5))
ax.grid(range(-3, 6), range(-3, 6)); ax.axes(ticks(-3, 5), ticks(-3, 5))
ax.func(lambda x: (6 - 3 * x) / 2, BLUE)
ax.line(-1, -3.4, -1, 5.4, GREEN, 3.5); ax.line(-3.4, 4, 5.4, 4, ORANGE, 3.5)
ax.dot(0, 3, RED, 7); ax.dot(2, 0, RED, 7)
ax.label(0, 3, "(0, 3)", dx=12, dy=-4, anchor="start", color=RED); ax.label(2, 0, "(2, 0)", dx=10, dy=-12, anchor="start", color=RED)
legend(f, 110, 40, [(BLUE, "3x + 2y = 6", None), (GREEN, "x = −1", None), (ORANGE, "y = 4", None)])
f.save(os.path.join(OUT, "fig32-3-other-forms.png"))

# 32.4 intersection of y = 2x - 1 and x + y = 5
f = Fig(820, 690)
ax = Axes(f, (90, 100, 620, 530), (-1.5, 5.5), (-2.5, 6.5))
ax.grid(range(-1, 6), range(-2, 7)); ax.axes(ticks(-1, 5), ticks(-2, 6))
ax.func(lambda x: 2 * x - 1, BLUE); ax.func(lambda x: 5 - x, ORANGE)
ax.line(2, 0, 2, 3, GREY, 2, "6 5"); ax.line(0, 3, 2, 3, GREY, 2, "6 5")
ax.dot(2, 3, RED, 8); ax.label(2, 3, "(2, 3)", dx=14, dy=-8, anchor="start", color=RED)
legend(f, 110, 40, [(BLUE, "y = 2x − 1", None), (ORANGE, "x + y = 5", None)])
f.save(os.path.join(OUT, "fig32-4-intersection.png"))
print("figures written to", OUT)
