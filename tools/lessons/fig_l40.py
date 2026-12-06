"""Figures for Lesson 40 (Scale Drawings). Run: python3 fig_l40.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(40))
def line(f, x1, y1, x2, y2, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def B(x, y, brg, L):  # point at bearing brg (degrees clockwise from north), screen coords
    return (x + L * math.sin(math.radians(brg)), y - L * math.cos(math.radians(brg)))
def north(f, x, y, L=90, lab=True):
    line(f, x, y, x, y - L, NAVY, 2.5)
    f.add('<path d="M%.1f,%.1f l-7,14 l14,0 z" fill="%s"/>' % (x, y - L - 6, NAVY))
    if lab: f.text(x, y - L - 14, "N", 18, NAVY)
def brg_arc(f, x, y, brg, r, c=ORANGE):
    x1, y1 = B(x, y, 0, r); x2, y2 = B(x, y, brg, r)
    large = 1 if brg > 180 else 0
    f.add('<path d="M%.1f,%.1f A%.1f,%.1f 0 %d 1 %.1f,%.1f" fill="none" stroke="%s" stroke-width="3"/>' % (x1, y1, r, r, large, x2, y2, c))
def arrow(f, x1, y1, x2, y2, c, w=3.5):
    line(f, x1, y1, x2, y2, c, w); a = math.atan2(y2 - y1, x2 - x1)
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, x2 - 14 * math.cos(a - 0.4), y2 - 14 * math.sin(a - 0.4), x2 - 14 * math.cos(a + 0.4), y2 - 14 * math.sin(a + 0.4), c))

# 40.1 three bearings
f = Fig(900, 360)
for k, (brg, c) in enumerate([(45, BLUE), (130, GREEN), (290, RED)]):
    x, y = 150 + k * 300, 200
    north(f, x, y, 110)
    arrow(f, x, y, *B(x, y, brg, 120), c)
    brg_arc(f, x, y, brg, 45, ORANGE)
    f.add('<circle cx="%d" cy="%d" r="5" fill="%s"/>' % (x, y, NAVY))
    lx, ly = {45: (x + 12, y - 125), 130: (x + 70, y + 50), 290: (x + 70, y + 60)}[brg]
    f.text(lx, ly, "%03d°" % brg, 20, ORANGE, "start")
    f.text(x, y + 120 if brg != 130 else y + 135, "bearing %03d°" % brg, 19, c)
f.save(os.path.join(OUT, "fig40-1-bearings.png"))

# 40.2 back bearing: B from A is 060; A from B is 240
f = Fig(820, 480)
A = (180, 420); Bp = B(*A, 60, 380)
north(f, *A, 120); north(f, *Bp, 120)
line(f, A[0], A[1], Bp[0], Bp[1], NAVY, 3.5)
brg_arc(f, *A, 60, 55, BLUE); brg_arc(f, *Bp, 240, 50, RED)
line(f, Bp[0], Bp[1], Bp[0], Bp[1] + 110, GREY, 2, "6 5")
for (p, t, dx, dy) in [(A, "A", -18, 10), (Bp, "B", 20, 10)]:
    f.add('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"/>' % (p[0], p[1], NAVY)); f.text(p[0] + dx, p[1] + dy, t, 22, NAVY)
f.text(A[0] + 40, A[1] - 70, "060°", 19, BLUE, "start")
f.text(Bp[0] - 70, Bp[1] + 30, "240°", 19, RED, "end")
f.text(Bp[0] + 12, Bp[1] + 80, "60° (alternate angle)", 15, GREY, "start", bold=False)
f.save(os.path.join(OUT, "fig40-2-back-bearing.png"))

# 40.3 ship journey at scale 1 cm : 1 km (60 px per cm)
s = 60; P = (130, 320)
Q1 = B(*P, 70, 6 * s); Q = B(*Q1, 160, 4 * s)
f = Fig(820, 560)
north(f, *P, 100); north(f, *Q1, 100); north(f, *Q, 70)
arrow(f, P[0], P[1], Q1[0], Q1[1], BLUE); arrow(f, Q1[0], Q1[1], Q[0], Q[1], GREEN)
line(f, P[0], P[1], Q[0], Q[1], RED, 3, "9 6")
brg_arc(f, *P, 70, 40, BLUE); brg_arc(f, *Q1, 160, 40, GREEN); brg_arc(f, *P, 104, 70, RED)
for (p, t, dx, dy) in [(P, "P", -20, 8), (Q1, "R", 0, 30), (Q, "Q", 18, 18)]:
    f.add('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"/>' % (p[0], p[1], NAVY)); f.text(p[0] + dx, p[1] + dy, t, 22, NAVY)
f.text((P[0] + Q1[0]) / 2 - 10, (P[1] + Q1[1]) / 2 - 16, "6 km on 070°", 18, BLUE, "end")
f.text((Q1[0] + Q[0]) / 2 - 16, (Q1[1] + Q[1]) / 2 + 20, "4 km on 160°", 18, GREEN, "end")
f.text((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2 + 34, "7.2 cm → 7.2 km, bearing 104°", 17, RED)
f.text(20, 545, "Scale: 1 cm represents 1 km", 16, GREY, "start", bold=False)
f.save(os.path.join(OUT, "fig40-3-journey.png"))
print("figures written to", OUT, Q, math.hypot(Q[0] - P[0], Q[1] - P[1]) / s)
