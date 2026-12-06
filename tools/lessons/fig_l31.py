"""Figures for Lesson 31 (Coordinates). Run: python3 fig_l31.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, legend, rich, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(31))
T = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]

def poly(ax, pts, color, fill_op=0.12):
    s = " ".join("%.1f,%.1f" % (ax.X(x), ax.Y(y)) for x, y in pts)
    ax.f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="3"/>' % (s, color, fill_op, color))

# Figure 31.1: the Cartesian plane, quadrants, and A(3, 4)
f = Fig(820, 700)
ax = Axes(f, (90, 70, 600, 580), (-5.5, 5.5), (-5.5, 5.5))
ax.grid(range(-5, 6), range(-5, 6))
ax.axes(T, T)
for (x, y, s) in [(2.9, 5.0, "First quadrant"), (-2.9, 5.0, "Second quadrant"), (-2.9, -4.9, "Third quadrant"), (2.9, -4.9, "Fourth quadrant")]:
    ax.label(x, y, s, color=GREY, size=19)
for (x, y, s) in [(2.9, 4.4, "(+, +)"), (-2.9, 4.4, "(−, +)"), (-2.9, -4.3, "(−, −)"), (2.9, -4.3, "(+, −)")]:
    ax.label(x, y, s, color=GREY, size=18, bold=False)
ax.line(3, 0, 3, 4, ORANGE, 2.5, "7 5"); ax.line(0, 4, 3, 4, ORANGE, 2.5, "7 5")
ax.arrow(0.1, 0.25, 2.9, 0.25, GREEN, 2.5); ax.label(1.5, 0.25, "3 across", dy=-10, color=GREEN, size=17)
ax.arrow(3.25, 0.1, 3.25, 3.85, GREEN, 2.5); ax.label(3.35, 2, "4 up", dx=4, color=GREEN, size=17, anchor="start")
ax.dot(3, 4, RED, 8); ax.label(3, 4, "A(3, 4)", dx=36, dy=7, color=RED, anchor="start")
ax.label(0, 0, "origin (0, 0)", dx=-12, dy=-12, color=NAVY, size=16, anchor="end")
f.save(os.path.join(OUT, "fig31-1-cartesian-plane.png"))

# Figure 31.2: points to read
f = Fig(820, 700)
ax = Axes(f, (90, 70, 600, 580), (-5.5, 5.5), (-5.5, 5.5))
ax.grid([v * 0.5 for v in range(-11, 12)], [v * 0.5 for v in range(-11, 12)])
ax.axes(T, T)
pts = [("A", 2, 3, 12, -12, "start"), ("B", -1, 4, -12, -12, "end"), ("C", -3, -2, -12, 24, "end"), ("D", 5, -1, 0, 30, "middle"),
       ("E", 0, -3, 12, 6, "start"), ("F", -2.5, 0, 0, -14, "middle"), ("G", 1.5, -4.5, 12, 6, "start")]
for nm, x, y, dx, dy, an in pts:
    ax.dot(x, y, RED, 7); ax.label(x, y, nm, dx=dx, dy=dy, color=RED, anchor=an, size=21)
f.save(os.path.join(OUT, "fig31-2-reading-points.png"))

# Figure 31.3: rectangle ABCD and parallelogram PQRS
f = Fig(820, 760)
ax = Axes(f, (90, 70, 600, 640), (-3.5, 6.5), (-4.5, 7))
ax.grid(range(-3, 7), range(-4, 8))
ax.axes([-3, -1, 1, 2, 3, 5, 6], [-4, -2, -1, 2, 3, 4, 6, 7])
poly(ax, [(-2, 1), (4, 1), (4, -3), (-2, -3)], BLUE)
for nm, x, y, dx, dy, an in [("A(−2, 1)", -2, 1, -8, -12, "end"), ("B(4, 1)", 4, 1, 10, -12, "start"), ("C(4, −3)", 4, -3, 10, 24, "start"), ("D(−2, −3)", -2, -3, -8, 24, "end")]:
    ax.dot(x, y, BLUE, 6); ax.label(x, y, nm, dx=dx, dy=dy, color=BLUE, anchor=an, size=18)
poly(ax, [(1, 2), (5, 3), (4, 6), (0, 5)], ORANGE)
for nm, x, y, dx, dy, an in [("P(1, 2)", 1, 2, 0, 26, "middle"), ("Q(5, 3)", 5, 3, 12, 6, "start"), ("R(4, 6)", 4, 6, 10, -12, "start"), ("S(0, 5)", 0, 5, -12, -10, "end")]:
    ax.dot(x, y, ORANGE, 6); ax.label(x, y, nm, dx=dx, dy=dy, color=ORANGE, anchor=an, size=18)
f.save(os.path.join(OUT, "fig31-3-shapes.png"))

# Figure 31.4: distance from (2, 3) to (5, 7)
f = Fig(820, 600)
ax = Axes(f, (110, 70, 520, 470), (-0.5, 7), (-0.5, 8.2))
ax.grid(range(0, 8), range(0, 9))
ax.axes(range(1, 8), range(1, 9))
ax.line(2, 3, 5, 3, GREEN, 3, "8 5"); ax.line(5, 3, 5, 7, GREEN, 3, "8 5")
ax.line(2, 3, 5, 7, RED, 3.5)
ax.dot(2, 3, NAVY, 7); ax.dot(5, 7, NAVY, 7)
ax.label(2, 3, "(2, 3)", dx=-12, dy=6, anchor="end")
ax.label(5, 7, "(5, 7)", dx=12, dy=-6, anchor="start")
ax.label(3.5, 3, "5 − 2 = 3", dy=26, color=GREEN)
ax.label(5, 5, "7 − 3 = 4", dx=12, color=GREEN, anchor="start")
ax.label(3.4, 5.2, "√(3² + 4²) = 5", dx=-14, color=RED, anchor="end")
f.save(os.path.join(OUT, "fig31-4-distance.png"))
print("figures written to", OUT)
