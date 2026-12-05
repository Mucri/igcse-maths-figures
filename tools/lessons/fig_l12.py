"""Figures for Lesson 12 (Rates). Run: python3 fig_l12.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(12))

# Figure 12.1: three formula triangles (speed, density, pressure)
f = Fig(900, 380)
def tri(cx, top, bl, br, title, col, rule):
    w, h = 220, 190
    y0 = 60
    f.add('<path d="M%d,%d L%d,%d L%d,%d z" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="3"/>' % (cx, y0, cx - w / 2, y0 + h, cx + w / 2, y0 + h, col, col))
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (cx - w / 4 - 8, y0 + h * 0.5, cx + w / 4 + 8, y0 + h * 0.5, col))
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (cx, y0 + h * 0.5, cx, y0 + h, col))
    f.text(cx, y0 + h * 0.4, top, 22, NAVY)
    f.text(cx - w / 4 + 4, y0 + h * 0.8, bl, 20, NAVY)
    f.text(cx + w / 4 - 4, y0 + h * 0.8, br, 20, NAVY)
    f.text(cx, 32, title, 22, col)
    for k, r in enumerate(rule):
        f.text(cx, 290 + 28 * k, r, 18, NAVY, bold=False)
tri(150, "D", "S", "T", "Speed", BLUE, ["S = D ÷ T", "D = S × T", "T = D ÷ S"])
tri(450, "M", "D", "V", "Density", ORANGE, ["D = M ÷ V", "M = D × V", "V = M ÷ D"])
tri(750, "F", "P", "A", "Pressure", GREEN, ["P = F ÷ A", "F = P × A", "A = F ÷ P"])
f.save(os.path.join(OUT, "fig12-1-formula-triangles.png"))

# Figure 12.2: a two-stage journey drawn to scale (time axis), with total distance and time
f = Fig(900, 290)
x0, x1 = 80, 820
T = 17 / 6
X = lambda t: x0 + t / T * (x1 - x0)
y = 100
f.add('<rect x="%.1f" y="%d" width="%.1f" height="60" fill="%s" fill-opacity="0.2" stroke="%s" stroke-width="3"/>' % (X(0), y, X(1.5) - X(0), BLUE, BLUE))
f.add('<rect x="%.1f" y="%d" width="%.1f" height="60" fill="%s" fill-opacity="0.2" stroke="%s" stroke-width="3"/>' % (X(1.5), y, X(T) - X(1.5), ORANGE, ORANGE))
f.text((X(0) + X(1.5)) / 2, y + 28, "60 km at 40 km/h", 20, BLUE)
f.text((X(0) + X(1.5)) / 2, y + 52, "time 1.5 h", 18, BLUE, bold=False)
f.text((X(1.5) + X(T)) / 2, y + 28, "80 km at 60 km/h", 20, ORANGE)
f.text((X(1.5) + X(T)) / 2, y + 52, "time 1 h 20 min", 18, ORANGE, bold=False)
f.add('<path d="M%.1f,%d l0,-14 l%.1f,0 l0,14" fill="none" stroke="%s" stroke-width="2.5"/>' % (X(0), y - 14, X(T) - X(0), NAVY))
f.text(450, y - 42, "Whole journey: 140 km in 2 h 50 min", 22, NAVY)
for t, lab in [(0, "0"), (1, "1 h"), (1.5, "1.5 h"), (2, "2 h"), (T, "2 h 50 min")]:
    f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="2"/>' % (X(t), y + 60, X(t), y + 72, NAVY))
    f.text(X(t), y + 96, lab, 17, "#4A5568", bold=False)
f.text(450, 268, "Average speed = 140 km ÷ 2 h 50 min = 49.4 km/h (not (40 + 60) ÷ 2 = 50)", 21, ORANGE)
f.save(os.path.join(OUT, "fig12-2-two-stage-journey.png"))
print("figures written to", OUT)
