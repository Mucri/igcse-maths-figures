"""Figures for Lesson 56 (Pythagoras and Trigonometry in 3D). Run: python3 fig_l56.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(56))
os.makedirs(OUT, exist_ok=True)
def line(f, a, b, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (a[0], a[1], b[0], b[1], c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def T(f, x, y, t, c=NAVY, s=17, a="middle"): f.text(x, y, t, s, c, a)
def poly(f, pts, c=BLUE, op=0.15, w=0):
    f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="none"/>' % (" ".join("%.1f,%.1f" % p for p in pts), c, op))
# oblique projection: x right, y (depth) up-right, z up
def P(o, x, y, z, s=36, dx=0.55, dy=0.4): return (o[0] + s * (x + dx * y), o[1] - s * (z + dy * y))

# 56.1 cuboid 5 x 4 x 3
f = Fig(900, 330); o = (90, 270)
A = P(o, 0, 0, 0); B = P(o, 5, 0, 0); C = P(o, 5, 4, 0); D = P(o, 0, 4, 0)
E = P(o, 0, 0, 3); F = P(o, 5, 0, 3); G = P(o, 5, 4, 3); H = P(o, 0, 4, 3)
poly(f, [A, B, C, D], BLUE, 0.12)
for a, b in [(A, B), (B, C), (A, E), (B, F), (C, G), (E, F), (F, G), (G, H), (H, E)]: line(f, a, b, NAVY, 3)
for a, b in [(A, D), (D, C), (D, H)]: line(f, a, b, NAVY, 2, "6,5")
line(f, A, C, GREEN, 3.5); line(f, A, G, RED, 3.5); line(f, C, G, ORANGE, 3.5)
for p, t, dx, dy in [(A, "A", -14, 8), (B, "B", 6, 24), (C, "C", 16, 8), (D, "D", -16, -2), (E, "E", -16, 0), (F, "F", 0, -10), (G, "G", 14, -6), (H, "H", -6, -12)]: T(f, p[0] + dx, p[1] + dy, t, NAVY, 18)
T(f, (A[0] + B[0]) / 2, A[1] + 26, "5 cm"); T(f, (B[0] + C[0]) / 2 + 30, (B[1] + C[1]) / 2 + 10, "4 cm"); T(f, C[0] + 10, (C[1] + G[1]) / 2 + 6, "3 cm", ORANGE, 17, "start")
f.add('<path d="M%.1f,%.1f A40,40 0 0 0 %.1f,%.1f" fill="none" stroke="%s" stroke-width="2.5"/>' % (A[0] + 40 * (C[0] - A[0]) / math.dist(A, C), A[1] + 40 * (C[1] - A[1]) / math.dist(A, C), A[0] + 40 * (G[0] - A[0]) / math.dist(A, G), A[1] + 40 * (G[1] - A[1]) / math.dist(A, G), ORANGE))
T(f, A[0] + 58, A[1] - 22, "θ", ORANGE, 18)
T(f, 690, 100, "AC: diagonal of the base", GREEN, 17); T(f, 690, 140, "AG: space diagonal", RED, 17); T(f, 690, 180, "CG: vertical edge", ORANGE, 17)
T(f, 690, 230, "Triangle ACG has a right angle at C", GREY, 15)
f.save(os.path.join(OUT, "fig56-1-cuboid.png"))

# 56.2 square-based pyramid 6 x 6, height 4
f = Fig(900, 330); o = (120, 270)
A = P(o, 0, 0, 0); B = P(o, 6, 0, 0); C = P(o, 6, 6, 0); D = P(o, 0, 6, 0); M = P(o, 3, 3, 0); V = P(o, 3, 3, 4)
poly(f, [A, B, C, D], BLUE, 0.12)
for a, b in [(A, B), (B, C), (V, A), (V, B), (V, C)]: line(f, a, b, NAVY, 3)
for a, b in [(A, D), (D, C), (V, D)]: line(f, a, b, NAVY, 2, "6,5")
line(f, V, M, RED, 3, "8,6"); line(f, A, M, GREEN, 3.5); line(f, V, A, ORANGE, 4)
for p, t, dx, dy in [(A, "A", -14, 8), (B, "B", 6, 24), (C, "C", 16, 8), (D, "D", -16, -4), (V, "V", 0, -12), (M, "M", 14, 18)]: T(f, p[0] + dx, p[1] + dy, t, NAVY, 18)
T(f, (A[0] + B[0]) / 2, A[1] + 26, "6 cm"); T(f, M[0] - 8, (M[1] + V[1]) / 2 + 20, "4 cm", RED, 17, "end")
T(f, A[0] + 62, A[1] - 26, "θ", ORANGE, 18)
T(f, 690, 100, "VM: height, above the centre M", RED, 17); T(f, 690, 140, "AM: half the base diagonal", GREEN, 17); T(f, 690, 180, "VA: sloping edge", ORANGE, 17)
T(f, 690, 230, "θ is the angle between VA and the base", GREY, 15)
f.save(os.path.join(OUT, "fig56-2-pyramid.png"))
print("ok")
