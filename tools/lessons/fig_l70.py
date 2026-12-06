"""Figures for Lesson 70 (Histograms). Run: python3 fig_l70.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(70))
os.makedirs(OUT, exist_ok=True)
def bars(f, a, classes, col):
    for lo, hi, fr in classes:
        fd = fr / (hi - lo)
        f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" fill-opacity="0.45" stroke="%s" stroke-width="2.5"/>' % (a.X(lo), a.Y(fd), a.X(hi) - a.X(lo), a.Y(0) - a.Y(fd), col, NAVY))

# 70.1 homework times, unequal widths
f = Fig(940, 430)
a = Axes(f, (100, 50, 700, 320), (0, 90), (0, 1.6)); a.grid(range(0, 91, 5), [i / 10 for i in range(0, 17)])
a.axes(range(10, 91, 10), [0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6], "Minutes", "Frequency density", 13, True, None, lambda v: "%.1f" % v)
H = [(0, 10, 8), (10, 20, 14), (20, 40, 22), (40, 60, 12), (60, 90, 6)]
bars(f, a, H, BLUE)
for lo, hi, fr in H:
    a.label((lo + hi) / 2, fr / (hi - lo) / 2, "f = %d" % fr, 0, 6, NAVY, 14)
f.save(os.path.join(OUT, "fig70-1-histogram.png"))

# 70.2 masses: read frequencies
f = Fig(940, 430)
a = Axes(f, (100, 50, 700, 320), (0, 80), (0, 4)); a.grid(range(0, 81, 5), [i / 2 for i in range(0, 9)])
a.axes(range(10, 81, 10), [0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4], "Mass (g)", "Frequency density", 13, True, None, lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
M = [(0, 20, 10), (20, 30, 24), (30, 35, 18), (35, 50, 18), (50, 80, 9)]
bars(f, a, M, ORANGE)
f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="7,5"/>' % (a.X(25), a.Y(3.75), a.X(40) - a.X(25), a.Y(0) - a.Y(3.75), RED))
a.label(32.5, 3.75, "25 to 40 g", 0, -8, RED, 15)
f.save(os.path.join(OUT, "fig70-2-reading-histogram.png"))
print("ok")
