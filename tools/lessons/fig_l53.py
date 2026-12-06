"""Figures for Lesson 53 (Exact Trigonometric Values). Run: python3 fig_l53.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(53))
os.makedirs(OUT, exist_ok=True)
def line(f, a, b, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (a[0], a[1], b[0], b[1], c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def poly(f, pts, c=BLUE, op=0.15, w=3):
    f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % p for p in pts), c, op, c, w))
def T(f, x, y, t, c=NAVY, s=17, a="middle"): f.text(x, y, t, s, c, a)
def rt(f, x, y, sx, sy): f.add('<path d="M%d,%d L%d,%d L%d,%d" fill="none" stroke="%s" stroke-width="2"/>' % (x + sx, y, x + sx, y + sy, x, y + sy, NAVY))

f = Fig(900, 380); k = 120
# equilateral triangle side 2 split in half
B = (80, 300); C = (80 + 2 * k, 300); A = (80 + k, 300 - math.sqrt(3) * k); M = (80 + k, 300)
poly(f, [A, B, M], BLUE, 0.08, 2); poly(f, [A, M, C], ORANGE, 0.2)
line(f, A, M, RED, 3, "8,6"); rt(f, M[0], M[1], 14, -14)
T(f, (A[0] + C[0]) / 2 + 22, (A[1] + C[1]) / 2, "2", NAVY, 20, "start"); T(f, (M[0] + C[0]) / 2, 330, "1", NAVY, 20); T(f, (B[0] + M[0]) / 2, 330, "1", GREY, 18)
T(f, A[0] - 10, (A[1] + M[1]) / 2 + 6, "√3", RED, 20, "end")
T(f, C[0] - 40, C[1] - 12, "60°", NAVY, 17); T(f, A[0] + 16, A[1] + 50, "30°", NAVY, 17, "start")
T(f, 200, 365, "Half an equilateral triangle of side 2", NAVY, 17)
# isosceles right triangle 1,1,root2
P = (560, 300); Q = (560 + 1.6 * k, 300); R = (560 + 1.6 * k, 300 - 1.6 * k)
poly(f, [P, Q, R], GREEN, 0.18); rt(f, Q[0], Q[1], -14, -14)
T(f, (P[0] + Q[0]) / 2, 330, "1", NAVY, 20); T(f, Q[0] + 12, (Q[1] + R[1]) / 2 + 6, "1", NAVY, 20, "start"); T(f, (P[0] + R[0]) / 2 - 16, (P[1] + R[1]) / 2 - 6, "√2", NAVY, 20, "end")
T(f, P[0] + 56, P[1] - 12, "45°", NAVY, 17); T(f, R[0] - 18, R[1] + 52, "45°", NAVY, 17, "end")
T(f, 660, 365, "Isosceles right-angled triangle", NAVY, 17)
f.save(os.path.join(OUT, "fig53-1-special-triangles.png"))

# unit circle
f = Fig(900, 380); O = (300, 200); R = 150
line(f, (O[0] - 190, O[1]), (O[0] + 190, O[1]), GREY, 2); line(f, (O[0], O[1] + 170), (O[0], O[1] - 170), GREY, 2)
f.add('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="3"/>' % (O[0], O[1], R, BLUE))
th = math.radians(35); P = (O[0] + R * math.cos(th), O[1] - R * math.sin(th))
line(f, O, P, NAVY, 3); line(f, (P[0], O[1]), P, RED, 3, "8,6"); line(f, O, (P[0], O[1]), GREEN, 4)
f.add('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"/>' % (P[0], P[1], NAVY))
T(f, P[0] + 12, P[1] - 10, "(cos θ, sin θ)", NAVY, 17, "start"); T(f, (O[0] + P[0]) / 2, O[1] + 24, "cos θ", GREEN, 16); T(f, P[0] + 10, (O[1] + P[1]) / 2 + 22, "sin θ", RED, 16, "start")
T(f, O[0] + 46, O[1] - 10, "θ", NAVY, 18); T(f, (O[0] + P[0]) / 2 - 16, (O[1] + P[1]) / 2 - 6, "1", NAVY, 18)
T(f, O[0] + R + 14, O[1] + 22, "(1, 0)", NAVY, 15, "start"); T(f, O[0] + 8, O[1] - R - 8, "(0, 1)", NAVY, 15, "start")
T(f, 560, 150, "θ = 0°: point (1, 0)", NAVY, 18, "start"); T(f, 560, 185, "so cos 0° = 1, sin 0° = 0", GREY, 17, "start")
T(f, 560, 240, "θ = 90°: point (0, 1)", NAVY, 18, "start"); T(f, 560, 275, "so cos 90° = 0, sin 90° = 1", GREY, 17, "start")
f.save(os.path.join(OUT, "fig53-2-unit-circle.png"))
print("ok")
