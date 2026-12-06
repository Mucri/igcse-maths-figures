"""Figures for Lesson 25 (Proportion). Run: python3 fig_l25.py"""
import sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, rich, rich_legend, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(25))

# Figure 25.1: direct proportion y = 3x and inverse proportion y = 12/x
f = Fig(900, 470)
ax = Axes(f, (70, 80, 330, 300), (0, 6.5), (0, 20))
ax.grid(range(0, 7), range(0, 21, 4))
ax.axes(range(1, 7), range(4, 21, 4), size=15, origin=False)
ax.func(lambda x: 3 * x, BLUE, xr=(0, 6.5))
for x in (2, 4, 6):
    ax.dot(x, 3 * x, BLUE, 6)
ax.label(4, 12, "(4, 12)", dx=-12, dy=-8, color=BLUE, anchor="end", size=17)
ax.label(6, 18, "(6, 18)", dx=-12, dy=-8, color=BLUE, anchor="end", size=17)
f.text(235, 445, "y ∝ x:  y = 3x", 22, BLUE)
ax2 = Axes(f, (510, 80, 330, 300), (0, 13), (0, 13))
ax2.grid(range(0, 14, 2), range(0, 14, 2))
ax2.axes(range(2, 13, 2), range(2, 13, 2), size=15, origin=False)
ax2.func(lambda x: 12 / x, RED, xr=(0.9, 13))
for x in (1, 2, 3, 4, 6, 12):
    ax2.dot(x, 12 / x, RED, 6)
ax2.label(2, 6, "(2, 6)", dx=12, dy=-6, color=RED, anchor="start", size=17)
ax2.label(6, 2, "(6, 2)", dx=4, dy=-14, color=RED, anchor="start", size=17)
f.text(675, 445, "y ∝ 1/x:  y = 12/x", 22, RED)
f.text(450, 36, "Direct: a straight line through the origin   ·   Inverse: xy = 12 for every point", 19, NAVY)
f.save(os.path.join(OUT, "fig25-1-direct-inverse.png"))

# Figure 25.2: other types of proportion with k = 1
f = Fig(800, 500)
ax = Axes(f, (70, 110, 640, 340), (0, 4.2), (0, 4.2))
ax.grid(np.arange(0, 4.01, 0.5), np.arange(0, 4.01, 0.5))
ax.axes([1, 2, 3, 4], [1, 2, 3, 4], size=16)
ax.func(lambda x: x * x, BLUE, xr=(0, 2.05))
ax.func(lambda x: x ** 3, GREEN, xr=(0, 1.62))
ax.func(lambda x: np.sqrt(x), ORANGE, xr=(0, 4.2))
ax.func(lambda x: 1 / x ** 2, RED, xr=(0.49, 4.2))
ax.func(lambda x: 1 / x, NAVY, dash="10 7", xr=(0.24, 4.2))
ax.dot(1, 1, NAVY, 7)
rich_legend(f, 60, 40, [(BLUE, [("y = x", False), ("2", True)], None), (GREEN, [("y = x", False), ("3", True)], None),
                        (ORANGE, [("y = √x", False)], None), (NAVY, [("y = 1/x", False)], "10 7"),
                        (RED, [("y = 1/x", False), ("2", True)], None)], size=19, maxw=720)
f.save(os.path.join(OUT, "fig25-2-other-proportion.png"))
print("figures written to", OUT)
