"""Figures for Lesson 8 (Standard Form). Run: python3 fig_l08.py"""
import sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, rich, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(8))

# Figure 8.1: moving the decimal point
f = Fig(600, 470)
def digits(y, ds, point_after, hops, col, direction, label_parts, n_text):
    w = 56; x0 = 300 - len(ds) * w / 2
    for i, d in enumerate(ds):
        f.add('<rect x="%.1f" y="%d" width="%d" height="60" rx="6" fill="#F8FAFC" stroke="#CBD5E0" stroke-width="2"/>' % (x0 + i * w, y, w - 6))
        f.text(x0 + i * w + (w - 6) / 2, y + 42, d, 30, NAVY)
    # new point (after first non-zero digit)
    for k in range(hops):
        a = point_after - k * direction; b = a - direction
        xa = x0 + a * w - 3; xb = x0 + b * w - 3
        f.add('<path d="M%.1f,%d Q%.1f,%d %.1f,%d" fill="none" stroke="%s" stroke-width="3"/>' % (xa, y - 4, (xa + xb) / 2, y - 38, xb, y - 4, col))
    f.add('<circle cx="%.1f" cy="%d" r="6" fill="%s"/>' % (x0 + point_after * w - 3, y + 54, GREY))
    newp = point_after - hops * direction
    f.add('<circle cx="%.1f" cy="%d" r="7" fill="%s"/>' % (x0 + newp * w - 3, y + 54, col))
    f.text(300, y + 100, n_text, 20, col)
    rich(f, 300, y - 50, label_parts, 24, NAVY, "middle")
digits(90, list("345000"), 6, 5, BLUE, 1, [("345 000 = 3.45 × 10", False), ("5", True)], "point moves 5 places left: n = +5")
digits(320, list("000045"), 1, 4, RED, -1, [("0.00045 = 4.5 × 10", False), ("−4", True)], "point moves 4 places right: n = −4")
f.save(os.path.join(OUT, "fig8-1-moving-the-point.png"))

# Figure 8.2: sizes from atoms to the Sun on a powers-of-ten scale
f = Fig(900, 330)
x0, x1 = 60, 840
lo, hi = -10, 12
X = lambda e: x0 + (e - lo) / (hi - lo) * (x1 - x0)
y = 170
f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x0, y, x1, y, NAVY))
for e in range(lo, hi + 1, 2):
    f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="2"/>' % (X(e), y - 8, X(e), y + 8, NAVY))
    rich(f, X(e), y + 36, [("10", False), (("%d" % e).replace("-", "−"), True)], 17, "#4A5568", "middle", bold=False)
items = [(1e-10, "atom", [("1 × 10", False), ("−10", True), (" m", False)], True), (8e-6, "blood cell", [("8 × 10", False), ("−6", True), (" m", False)], False),
         (1.7, "person", [("1.7 m", False)], True), (1.27e7, "Earth (diameter)", [("1.27 × 10", False), ("7", True), (" m", False)], False),
         (1.5e11, "Earth to Sun", [("1.5 × 10", False), ("11", True), (" m", False)], True)]
for v, name, val, up in items:
    e = np.log10(v)
    f.add('<circle cx="%.1f" cy="%d" r="8" fill="%s"/>' % (X(e), y, ORANGE))
    yy = y - 60 if up else y + 85
    f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.5"/>' % (X(e), y + (-10 if up else 10), X(e), yy + (24 if up else -40), GREY))
    f.text(X(e), yy - 10 if up else yy, name, 19, NAVY)
    rich(f, X(e), yy + 14 if up else yy + 24, val, 17, ORANGE, "middle", bold=False)
f.text(450, 28, "Lengths on a powers-of-ten scale (metres)", 20, NAVY)
f.save(os.path.join(OUT, "fig8-2-powers-of-ten-scale.png"))
print("figures written to", OUT)
