"""Figures for Lesson 68 (Scatter Diagrams). Run: python3 fig_l68.py"""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(68))
os.makedirs(OUT, exist_ok=True)
def cross(a, x, y, col=NAVY, s=6):
    X, Y = a.X(x), a.Y(y)
    a.f.add('<path d="M%.1f,%.1f L%.1f,%.1f M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2.6"/>' % (X - s, Y - s, X + s, Y + s, X - s, Y + s, X + s, Y - s, col))

# 68.1 correlation types
random.seed(3)
f = Fig(940, 340)
for k, (title, fn, col) in enumerate([("Positive correlation", lambda x: x, BLUE), ("Negative correlation", lambda x: 10 - x, RED), ("Zero correlation", None, GREY)]):
    a = Axes(f, (40 + k * 305, 30, 250, 250), (0, 10), (0, 10)); a.axes([], [], "", "", 13, False)
    for i in range(14):
        x = 0.7 + i * 0.65
        y = fn(x) + random.uniform(-1.4, 1.4) if fn else random.uniform(1, 9)
        cross(a, x, min(max(y, 0.5), 9.5), col)
    f.text(40 + k * 305 + 125, 320, title, 17, col, "middle")
f.save(os.path.join(OUT, "fig68-1-correlation.png"))

# 68.2 revision hours vs score with line of best fit
pts = [(1, 32), (2, 40), (3, 41), (3.5, 50), (4, 52), (5, 55), (5.5, 62), (6, 60), (7, 70), (8, 74), (9, 79)]
n = len(pts); mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n
m = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts); c = my - m * mx
print("mean", mx, my, "m", m, "c", c, "at 6.5:", m * 6.5 + c)
f = Fig(940, 460)
a = Axes(f, (100, 40, 760, 340), (0, 10), (20, 90)); a.grid(range(0, 11), range(20, 91, 10))
a.axes(range(1, 11), range(30, 91, 10), "Hours", "Test score", 14, False)
a.line(0.5, m * 0.5 + c, 9.5, m * 9.5 + c, ORANGE, 3)
for x, y in pts: cross(a, x, y)
a.dot(mx, my, GREEN, 6); a.label(mx, my, "mean point", 10, 24, GREEN, 14, "start")
yy = m * 6.5 + c
a.line(6.5, 20, 6.5, yy, RED, 2, "6,5"); a.line(6.5, yy, 0, yy, RED, 2, "6,5")
a.label(0, yy, "%.0f" % yy, 10, -8, RED, 15, "start")
f.save(os.path.join(OUT, "fig68-2-line-of-best-fit.png"))
