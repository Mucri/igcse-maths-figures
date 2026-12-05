"""Figures for Lesson 3 (Powers and Roots). Run: python3 fig_l03.py"""
import sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, rich, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(3))

# Figure 3.1: a square number and a cube number
f = Fig(880, 450)
s = 70; x0, y0 = 120, 60
for i in range(3):
    for j in range(3):
        f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="#EBF4FF" stroke="%s" stroke-width="3"/>' % (x0 + i * s, y0 + j * s, s, s, BLUE))
f.text(x0 + 1.5 * s, 370, "side 3", 26, GREY, bold=False)
rich(f, x0 + 1.5 * s, 420, [("3", False), ("2", True), ("\u2002= 3 × 3 = 9", False)], 36, NAVY, "middle")
# isometric 2x2x2 cube
ox, oy, a = 600, 200, 62
c30, s30 = np.cos(np.pi / 6), np.sin(np.pi / 6)
def P(i, j, k):  # i along x (right-down), j along y (left-down), k up
    return (ox + (i - j) * a * c30, oy + (i + j) * a * s30 - k * a)
def poly(pts, fill):
    f.add('<polygon points="%s" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % q for q in pts), fill, ORANGE))
for i in range(2):
    for j in range(2):
        poly([P(i, j, 2), P(i + 1, j, 2), P(i + 1, j + 1, 2), P(i, j + 1, 2)], "#FFF4E6")
for i in range(2):
    for k in range(2):
        poly([P(i, 2, k), P(i + 1, 2, k), P(i + 1, 2, k + 1), P(i, 2, k + 1)], "#FCE3C8")
for j in range(2):
    for k in range(2):
        poly([P(2, j, k), P(2, j + 1, k), P(2, j + 1, k + 1), P(2, j, k + 1)], "#F8D2A8")
f.text(600, 370, "edge 2", 26, GREY, bold=False)
rich(f, 600, 420, [("2", False), ("3", True), ("\u2002= 2 × 2 × 2 = 8", False)], 36, NAVY, "middle")
f.save(os.path.join(OUT, "fig3-1-square-and-cube.png"))

# Figure 3.2: estimating roots on number lines
f = Fig(900, 400)
def nline(y, lo, hi, marks, title):
    x0, x1 = 90, 820
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x0 - 20, y, x1 + 20, y, NAVY))
    f.text(x0 - 20, y - 70, title, 21, NAVY, "start")
    for v in np.arange(lo, hi + 1e-9, 0.5):
        big = abs(v - round(v)) < 1e-9
        f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="%s"/>' % (X(v), y - (10 if big else 6), X(v), y + (10 if big else 6), NAVY, 3 if big else 2))
        if big: f.text(X(v), y + 36, "%d" % v, 22, NAVY)
    for v, lab, col, up in marks:
        f.add('<circle cx="%.1f" cy="%d" r="8" fill="%s"/>' % (X(v), y, col))
        f.text(X(v), y + (-22 if up else 64), lab, 20, col)
nline(130, 6, 9, [(7, "√49 = 7", BLUE, True), (np.sqrt(50), "√50 ≈ 7.07", RED, False), (8, "√64 = 8", BLUE, True)],
      "√50 lies between √49 and √64, very close to 7")
nline(320, 4, 5, [(4, "∛64 = 4", BLUE, True), (100 ** (1 / 3), "∛100 ≈ 4.64", RED, True), (5, "∛125 = 5", BLUE, True)],
      "∛100 lies between ∛64 and ∛125")
f.save(os.path.join(OUT, "fig3-2-estimating-roots.png"))
print("figures written to", OUT)
