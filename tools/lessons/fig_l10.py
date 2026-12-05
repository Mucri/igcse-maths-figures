"""Figures for Lesson 10 (Limits of Accuracy). Run: python3 fig_l10.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(10))

# Figure 10.1: bounds of 12 cm to the nearest cm
f = Fig(900, 300)
x0, x1 = 80, 820
lo, hi = 10.5, 13.5
X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
y = 170
f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x0 - 10, y, x1 + 10, y, NAVY))
for k in range(31):
    v = lo + k * 0.1
    big = abs(v * 2 - round(v * 2)) < 1e-6
    f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="%s"/>' % (X(v), y - (12 if big else 6), X(v), y + (12 if big else 6), NAVY, 2.5 if big else 1.2))
    if abs(v - round(v)) < 1e-6:
        f.text(X(v), y + 40, "%d" % round(v), 22, NAVY)
f.add('<rect x="%.1f" y="%d" width="%.1f" height="16" fill="%s" fill-opacity="0.35"/>' % (X(11.5), y - 8, X(12.5) - X(11.5), BLUE))
f.add('<circle cx="%.1f" cy="%d" r="9" fill="%s" stroke="%s" stroke-width="3"/>' % (X(11.5), y, BLUE, BLUE))
f.add('<circle cx="%.1f" cy="%d" r="9" fill="#ffffff" stroke="%s" stroke-width="3"/>' % (X(12.5), y, BLUE))
f.text(X(11.5), y - 30, "lower bound 11.5", 20, BLUE)
f.text(X(12.5), y - 30, "upper bound 12.5", 20, BLUE)
f.text(450, 50, "Every length in the shaded interval rounds to 12 cm (nearest cm)", 21, NAVY)
f.text(450, 270, "11.5 ≤ length < 12.5", 24, ORANGE)
f.save(os.path.join(OUT, "fig10-1-bounds-number-line.png"))

# Figure 10.2: rectangle 8 cm by 5 cm with its smallest and largest possible versions
f = Fig(900, 360)
s = 38
def rect(x, y, w, h, col, fill, dash=None, op=0.18):
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="3"%s/>' % (x, y, w * s, h * s, fill, op, col, (' stroke-dasharray="%s"' % dash) if dash else ""))
ox, oy = 120, 70
rect(ox, oy, 8.5, 5.5, RED, RED, "8 6")
rect(ox, oy, 8, 5, NAVY, "#ffffff", op=1)
rect(ox, oy, 7.5, 4.5, GREEN, GREEN)
f.text(ox + 4 * s, oy - 14, "8 cm (nearest cm)", 19, NAVY)
f.text(ox - 14, oy + 2.5 * s + 6, "5 cm", 19, NAVY, "end")
tx = 520
f.text(tx, 110, "Largest possible: 8.5 × 5.5", 20, RED, "start")
f.text(tx, 140, "upper bound of area = 46.75 cm²", 19, RED, "start", bold=False)
f.text(tx, 200, "Smallest possible: 7.5 × 4.5", 20, GREEN, "start")
f.text(tx, 230, "lower bound of area = 33.75 cm²", 19, GREEN, "start", bold=False)
f.text(tx, 290, "Upper bound of perimeter:", 20, NAVY, "start")
f.text(tx, 320, "2 × (8.5 + 5.5) = 28 cm", 19, NAVY, "start", bold=False)
f.save(os.path.join(OUT, "fig10-2-rectangle-bounds.png"))
print("figures written to", OUT)
