"""Figures for Lesson 62 (Relative and Expected Frequencies). Run: python3 fig_l62.py"""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(62))
os.makedirs(OUT, exist_ok=True)

# 62.1 relative frequency settles down
random.seed(7)
h = 0; xs = []; ys = []
for n in range(1, 501):
    h += random.random() < 0.5
    xs.append(n); ys.append(h / n)
f = Fig(940, 420)
a = Axes(f, (130, 50, 700, 300), (0, 500), (0, 1)); a.grid(range(0, 501, 50), [i / 10 for i in range(11)])
a.axes(range(100, 501, 100), [0.2, 0.4, 0.6, 0.8, 1.0], "Tosses", "Relative frequency of heads", 14, False, None, lambda v: "%.1f" % v)
a.line(0, 0.5, 500, 0.5, RED, 2.5, "8,6"); a.label(500, 0.5, "probability 0.5", -4, 24, RED, 15, "end")
a.curve(xs, ys, BLUE, 3)
f.save(os.path.join(OUT, "fig62-1-relative-frequency.png"))
print("final", ys[-1], ys[9], ys[49])

# 62.2 spinner results
f = Fig(940, 400)
a = Axes(f, (90, 30, 560, 320), (0, 4), (0, 20)); a.grid([], range(0, 21, 2))
a.axes([], range(4, 21, 4), "", "Frequency", 14, False)
cols = [("Red", 12, RED), ("Blue", 15, BLUE), ("Green", 18, GREEN), ("Yellow", 5, ORANGE)]
for i, (nm, v, c) in enumerate(cols):
    f.add('<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" fill="%s" fill-opacity="0.8"/>' % (a.X(i + 0.2), a.Y(v), a.X(0.6) - a.X(0), a.Y(0) - a.Y(v), c))
    a.label(i + 0.5, v, str(v), 0, 28, NAVY, 17); a.label(i + 0.5, 0, nm, 0, 24, NAVY, 16)
a.line(0, 12.5, 4, 12.5, NAVY, 2.5, "8,6")
f.text(800, 150, "50 spins", 18, NAVY, "middle")
f.text(800, 190, "If fair: 12.5 each", 16, GREY, "middle")
f.text(800, 220, "(dashed line)", 16, GREY, "middle")
f.save(os.path.join(OUT, "fig62-2-spinner.png"))
