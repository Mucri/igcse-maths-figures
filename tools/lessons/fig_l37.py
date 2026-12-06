"""Figures for Lesson 37 (Perpendicular Lines). Run: python3 fig_l37.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, legend, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(37))
def ticks(a, b): return [v for v in range(a, b + 1) if v != 0]
def rangle(ax, P, u, v, s=0.4, color=NAVY):
    import math
    nu = math.hypot(*u); nv = math.hypot(*v); u = (u[0] / nu * s, u[1] / nu * s); v = (v[0] / nv * s, v[1] / nv * s)
    pts = [(P[0] + u[0], P[1] + u[1]), (P[0] + u[0] + v[0], P[1] + u[1] + v[1]), (P[0] + v[0], P[1] + v[1])]
    ax.f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5"/>' % (" ".join("%.1f,%.1f" % (ax.X(x), ax.Y(y)) for x, y in pts), color))

# 37.1 y = 2x + 1 and y = -1/2 x + 6 meet at (2, 5) at right angles; gradient triangles
f = Fig(820, 840)
ax = Axes(f, (100, 100, 600, 675), (-1.5, 6.5), (-1.5, 7.5))
ax.grid(range(-1, 7), range(-1, 8)); ax.axes(ticks(-1, 6), ticks(-1, 7))
ax.func(lambda x: 2 * x + 1, BLUE); ax.func(lambda x: -0.5 * x + 6, ORANGE)
rangle(ax, (2, 5), (1, 2), (2, -1), 0.55)
ax.line(0, 1, 1, 1, BLUE, 2.5, "6 4"); ax.line(1, 1, 1, 3, BLUE, 2.5, "6 4")
ax.label(0.5, 1, "1", dy=22, color=BLUE, size=16); ax.label(1, 2, "2", dx=10, color=BLUE, size=16, anchor="start")
ax.line(4, 4, 6, 4, ORANGE, 2.5, "6 4"); ax.line(4, 4, 4, 5, ORANGE, 2.5, "6 4")
ax.label(5, 4, "2", dy=22, color=ORANGE, size=16); ax.label(4, 4.5, "1", dx=-10, color=ORANGE, size=16, anchor="end")
ax.dot(2, 5, RED, 7)
legend(f, 110, 40, [(BLUE, "y = 2x + 1  (m = 2)", None), (ORANGE, "y = −½x + 6  (m = −½)", None)])
f.save(os.path.join(OUT, "fig37-1-perpendicular.png"))

# 37.2 perpendicular bisector of (-3, 8) and (9, -2)
f = Fig(820, 700)
ax = Axes(f, (100, 70, 620, 560), (-4.5, 10.5), (-3.5, 10.5))
ax.grid(range(-4, 11), range(-3, 11)); ax.axes([v for v in range(-4, 11, 2) if v], [v for v in range(-2, 11, 2) if v])
ax.line(-3, 8, 9, -2, BLUE, 4)
ax.func(lambda x: 1.2 * x - 0.6, ORANGE, xr=(-2.4, 9.3))
ax.dot(-3, 8, NAVY, 7); ax.dot(9, -2, NAVY, 7); ax.dot(3, 3, RED, 8)
ax.label(-3, 8, "A(−3, 8)", dx=10, dy=-12, anchor="start"); ax.label(9, -2, "B(9, −2)", dx=-12, dy=26, anchor="middle")
ax.label(3, 3, "M(3, 3)", dx=-16, dy=28, anchor="end", color=RED)
rangle(ax, (3, 3), (6, -5), (5, 6), 0.6)
ax.label(8.2, 9.3, "perpendicular bisector", color=ORANGE, anchor="end", size=17)
f.save(os.path.join(OUT, "fig37-2-perpendicular-bisector.png"))

# 37.3 right-angled triangle A(1,2) B(5,4) C(3,8)
f = Fig(760, 790)
ax = Axes(f, (120, 60, 490, 665), (-0.5, 6.5), (-0.5, 9))
ax.grid(range(0, 7), range(0, 10)); ax.axes(range(1, 7), range(1, 10))
pts = [(1, 2), (5, 4), (3, 8)]
s = " ".join("%.1f,%.1f" % (ax.X(x), ax.Y(y)) for x, y in pts)
f.add('<polygon points="%s" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="3"/>' % (s, GREEN, GREEN))
rangle(ax, (5, 4), (-4, -2), (-2, 4), 0.5)
for (x, y, t, dx, dy, an) in [(1, 2, "A(1, 2)", 14, 24, "start"), (5, 4, "B(5, 4)", 14, 8, "start"), (3, 8, "C(3, 8)", 12, -8, "start")]:
    ax.dot(x, y, NAVY, 7); ax.label(x, y, t, dx=dx, dy=dy, anchor=an)
f.save(os.path.join(OUT, "fig37-3-right-angle.png"))
print("figures written to", OUT)
