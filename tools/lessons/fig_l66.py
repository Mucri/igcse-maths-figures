"""Figures for Lesson 66 (Averages and Measures of Spread). Run: python3 fig_l66.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(66))
os.makedirs(OUT, exist_ok=True)

# 66.1 ordered data with quartiles
vals = [3, 5, 6, 8, 9, 11, 12, 14, 15, 18, 21]
f = Fig(940, 300)
x0, w, y = 70, 74, 120
for i, v in enumerate(vals):
    x = x0 + i * w
    col = {2: GREEN, 5: RED, 8: GREEN}.get(i, NAVY)
    fill = {2: "#E6F4EA", 5: "#FDECEA", 8: "#E6F4EA"}.get(i, "#FFFFFF")
    f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y - 30, w - 8, 56, fill, col))
    f.text(x + (w - 8) / 2, y + 8, str(v), 22, col, "middle")
    f.text(x + (w - 8) / 2, y - 44, "%d" % (i + 1), 14, GREY, "middle")
f.text(x0 - 10, y - 44, "position", 14, GREY, "end")
for i, lab, col in [(2, "Q₁ = 6", GREEN), (5, "median = 11", RED), (8, "Q₃ = 15", GREEN)]:
    x = x0 + i * w + (w - 8) / 2
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.5"/>' % (x, y + 30, x, y + 70, col))
    f.text(x, y + 96, lab, 18, col, "middle")
f.text(470, 275, "11 values: Q₁ is the 3rd, the median the 6th, Q₃ the 9th.   IQR = 15 − 6 = 9", 16, NAVY, "middle")
f.save(os.path.join(OUT, "fig66-2-quartiles.png"))

# 66.2 outlier effect (drawn as a number line)
f = Fig(940, 300)
X = lambda v: 70 + v * 6.6
y = 200
f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (X(0), y, X(120), y, NAVY))
for t in range(0, 121, 10):
    f.add('<line x1="%.0f" y1="%d" x2="%.0f" y2="%d" stroke="%s" stroke-width="2"/>' % (X(t), y - 7, X(t), y + 7, NAVY))
    if t % 20 == 0: f.text(X(t), y + 32, str(t), 15, GREY, "middle", False)
f.text(X(60), y + 68, "Salary (thousands of dollars)", 16, NAVY, "middle")
for k, v in enumerate([20, 22, 23, 25, 110]):
    f.add('<circle cx="%.0f" cy="%d" r="7" fill="%s"/>' % (X(v), y - 22 - (k % 2) * 18, BLUE))
for v, lab, col in [(23, "median 23", RED), (40, "mean 40", ORANGE)]:
    f.add('<line x1="%.0f" y1="%d" x2="%.0f" y2="%d" stroke="%s" stroke-width="2.5" stroke-dasharray="7,5"/>' % (X(v), y, X(v), 70, col))
    f.text(X(v), 58, lab, 16, col, "middle")
f.text(X(110), y - 44, "outlier", 15, BLUE, "middle")
f.save(os.path.join(OUT, "fig66-1-outlier.png"))
print("ok")
