"""Figures for Lesson 59 (Magnitude of a Vector). Run: python3 fig_l59.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(59))
os.makedirs(OUT, exist_ok=True)
def grid(f, box, xr, yr):
    a = Axes(f, box, xr, yr); a.grid(range(xr[0], xr[1] + 1), range(yr[0], yr[1] + 1)); return a
def rt(a, x, y, sx, sy, s=0.35):
    a.line(x + sx * s, y, x + sx * s, y + sy * s, NAVY, 1.8); a.line(x + sx * s, y + sy * s, x, y + sy * s, NAVY, 1.8)

# 59.1 magnitude of (4, 3) and (-3, -4)
f = Fig(940, 400)
a = grid(f, (40, 30, 400, 340), (0, 6), (0, 5))
a.line(1, 1, 5, 1, GREEN, 3, "8,6"); a.line(5, 1, 5, 4, GREEN, 3, "8,6"); rt(a, 5, 1, -1, 1)
a.arrow(1, 1, 5, 4, BLUE, 4); a.label(3, 1, "4", 0, 26, GREEN, 20); a.label(5, 2.5, "3", 14, 6, GREEN, 20, "start")
a.label(2.8, 2.6, "|a| = 5", -10, -8, BLUE, 20, "end")
b = grid(f, (500, 30, 400, 340), (0, 6), (0, 5))
b.line(5, 5, 2, 5, GREEN, 3, "8,6"); b.line(2, 5, 2, 1, GREEN, 3, "8,6"); rt(b, 2, 5, 1, -1)
b.arrow(5, 5, 2, 1, RED, 4); b.label(3.5, 5, "3 left", 0, -10, GREEN, 18); b.label(2, 3, "4 down", -12, 6, GREEN, 18, "end")
b.label(3.6, 2.9, "|b| = 5", 12, 10, RED, 20, "start")
f.save(os.path.join(OUT, "fig59-1-magnitude.png"))

# 59.2 ship displacement
f = Fig(940, 400)
a = Axes(f, (180, 30, 480, 340), (0, 24), (0, 17)); a.grid(range(0, 25, 4), range(0, 18, 4))
a.arrow(2, 1, 22, 1, GREEN, 3.5); a.arrow(22, 1, 22, 16, ORANGE, 3.5); a.arrow(2, 1, 22, 16, BLUE, 4); rt(a, 22, 1, -1.4, 1.4, 1)
a.dot(2, 1, NAVY, 6); a.label(2, 1, "Start", -10, 6, NAVY, 17, "end")
a.label(12, 1, "20 km east", 0, 26, GREEN, 17); a.label(22, 8.5, "15 km north", 12, 6, ORANGE, 17, "start")
a.label(11, 8.7, "displacement", -12, -8, BLUE, 17, "end")
f.save(os.path.join(OUT, "fig59-2-ship.png"))
print("ok")
