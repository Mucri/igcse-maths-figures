"""Figures for Lesson 22 (Equations). Run: python3 fig_l22.py"""
import sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, legend, rich, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(22))

def balance(f, cx, top, left, right, col=NAVY, half=78):
    """A level balance: pivot at (cx, top), pans at cx -/+ half, with labels."""
    f.add('<path d="M%d,%d l-18,120 l36,0 z" fill="#E2E8F0" stroke="%s" stroke-width="2.5"/>' % (cx, top, GREY))
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % (cx - half - 12, top, cx + half + 12, top, NAVY))
    for x, lab in ((cx - half, left), (cx + half, right)):
        f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (x, top, x - 34, top + 50, GREY))
        f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (x, top, x + 34, top + 50, GREY))
        f.add('<path d="M%d,%d Q%d,%d %d,%d z" fill="#FFF4E6" stroke="%s" stroke-width="2.5"/>' % (x - 42, top + 50, x, top + 78, x + 42, top + 50, ORANGE))
        f.text(x, top + 42, lab, 21, col)

# Figure 22.1: solving 3x + 5 = 14 keeps the balance level
f = Fig(900, 330)
f.text(450, 34, "Do the same to both sides and the equation stays balanced", 21, NAVY)
for cx, l, r, eqn in ((140, "3x + 5", "14", "3x + 5 = 14"), (450, "3x", "9", "3x = 9"), (760, "x", "3", "x = 3")):
    balance(f, cx, 110, l, r, GREEN if l == "x" else NAVY)
    f.text(cx, 290, eqn, 21, GREEN if l == "x" else NAVY)
for x0, t in ((295, "− 5 from both sides"), (605, "÷ 3 on both sides")):
    f.add('<line x1="%d" y1="80" x2="%d" y2="80" stroke="%s" stroke-width="3"/>' % (x0 - 45, x0 + 35, BLUE))
    f.add('<path d="M%d,80 l-12,-6 l0,12 z" fill="%s"/>' % (x0 + 45, BLUE))
    f.text(x0, 250, t, 18, BLUE)
f.save(os.path.join(OUT, "fig22-1-balance.png"))

# Figure 22.2: simultaneous linear equations meet at (3, 1)
f = Fig(820, 560)
ax = Axes(f, (100, 90, 600, 400), (-1, 6), (-3, 8))
ax.grid(range(-1, 7), range(-3, 9))
ax.axes([-1, 1, 2, 3, 4, 5, 6], [-2, 2, 4, 6, 8], "x", "y")
ax.func(lambda x: 7 - 2 * x, BLUE, xr=(-0.5, 5))
ax.func(lambda x: x - 2, ORANGE, xr=(-1, 6))
ax.dot(3, 1, RED, 8)
ax.label(3, 1, "(3, 1)", dx=14, dy=26, color=RED, anchor="start")
legend(f, 110, 40, [(BLUE, "2x + y = 7", None), (ORANGE, "x − y = 2", None)], size=19, maxw=600)
f.save(os.path.join(OUT, "fig22-2-simultaneous-lines.png"))

# Figure 22.3: a line meets a curve at two points
f = Fig(820, 580)
ax = Axes(f, (100, 100, 600, 410), (-3, 6), (-5, 9))
ax.grid(range(-3, 7), range(-5, 10))
ax.axes([-2, 2, 4, 6], [-4, -2, 2, 4, 6, 8], "x", "y")
ax.func(lambda x: x * x - 2 * x - 3, BLUE, xr=(-2.3, 4.6))
ax.func(lambda x: x + 1, ORANGE, xr=(-3, 6))
for px, py, dx, dy, anc in ((-1, 0, -14, -14, "end"), (4, 5, 16, 8, "start")):
    ax.dot(px, py, RED, 8)
    ax.label(px, py, ("(%d, %d)" % (px, py)).replace("-", "−"), dx=dx, dy=dy, color=RED, anchor=anc)
rich_parts = [(BLUE, [("y = x", False), ("2", True), (" − 2x − 3", False)]), (ORANGE, [("y = x + 1", False)])]
from figs import rich_legend
rich_legend(f, 110, 44, [(c, p, None) for c, p in rich_parts], size=19, maxw=640)
f.save(os.path.join(OUT, "fig22-3-line-and-curve.png"))

# Figure 22.4: completed square form shows the turning point and the roots
f = Fig(820, 580)
ax = Axes(f, (100, 100, 600, 410), (-8, 2), (-8, 10))
ax.grid(range(-8, 3), range(-8, 11, 2))
ax.axes([-8, -6, -4, -2, 2], [-8, -6, -4, -2, 2, 4, 6, 8, 10], "x", "y")
ax.func(lambda x: x * x + 6 * x + 2, BLUE, xr=(-7.4, 1.4))
r1, r2 = -3 - np.sqrt(7), -3 + np.sqrt(7)
ax.line(-3, -8, -3, 10, GREY, 2, "6 5")
ax.dot(-3, -7, RED, 8); ax.label(-3, -7, "turning point (−3, −7)", dx=16, dy=6, color=RED, anchor="start")
ax.dot(r1, 0, GREEN, 7); ax.dot(r2, 0, GREEN, 7)
ax.label(r1, 0, "−5.65", dx=12, dy=-14, color=GREEN, anchor="start")
ax.label(r2, 0, "−0.35", dx=-12, dy=-14, color=GREEN, anchor="end")
rich(f, 110, 44, [("y = x", False), ("2", True), (" + 6x + 2 = (x + 3)", False), ("2", True), (" − 7", False)], 21, BLUE)
f.text(110, 74, "roots: x = −3 ± √7", 19, GREEN, "start")
f.save(os.path.join(OUT, "fig22-4-completed-square.png"))
print("figures written to", OUT)
