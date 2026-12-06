"""Figures for Lesson 44 (Circle Theorems I). Run: python3 fig_l44.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(44))
os.makedirs(OUT, exist_ok=True)
def line(f, a, b, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (a[0], a[1], b[0], b[1], c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def pt(O, ang, r): a = math.radians(ang); return (O[0] + r * math.cos(a), O[1] - r * math.sin(a))
def circ(f, O, r): f.add('<circle cx="%.1f" cy="%.1f" r="%d" fill="%s" fill-opacity="0.05" stroke="%s" stroke-width="3"/>' % (O[0], O[1], r, BLUE, BLUE))
def dot(f, P, c=NAVY): f.add('<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (P[0], P[1], c))
def dirn(V, P): return math.degrees(math.atan2(-(P[1] - V[1]), P[0] - V[0]))
def ang(f, V, P, Q, r=28, c=ORANGE):
    a1, a2 = dirn(V, P), dirn(V, Q)
    if (a2 - a1) % 360 > 180: a1, a2 = a2, a1
    A, B = pt(V, a1, r), pt(V, a2, r)
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f Z" fill="%s" fill-opacity="0.3" stroke="%s" stroke-width="2.5"/>' % (V[0], V[1], A[0], A[1], r, r, B[0], B[1], c, c))
def rt(f, V, P, Q, s=18, c=NAVY):
    a1, a2 = dirn(V, P), dirn(V, Q); A = pt(V, a1, s); B = pt(V, a2, s); C = (A[0] + B[0] - V[0], A[1] + B[1] - V[1])
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" fill="none" stroke="%s" stroke-width="2.2"/>' % (A[0], A[1], C[0], C[1], B[0], B[1], c))
def L(f, P, t, dx, dy, c=NAVY, s=20): f.text(P[0] + dx, P[1] + dy, t, s, c)

# 44.1 angle in semicircle; tangent and radius
f = Fig(900, 400); R = 130
O = (220, 190); circ(f, O, R); A = pt(O, 180, R); B = pt(O, 0, R); C = pt(O, 62, R)
line(f, A, B); line(f, A, C, ORANGE); line(f, B, C, ORANGE); dot(f, O); rt(f, C, A, B)
L(f, A, "A", -18, 6); L(f, B, "B", 18, 6); L(f, C, "C", 6, -12); L(f, O, "O", 0, 26)
f.text(220, 385, "Angle in a semicircle = 90°", 19)
O = (640, 190); circ(f, O, R); T = pt(O, 300, R)
d = (math.cos(math.radians(30)), -math.sin(math.radians(30)))  # tangent direction perpendicular to radius at 300 deg (screen coords)
P1 = (T[0] - 75 * d[0], T[1] - 75 * d[1]); P2 = (T[0] + 95 * d[0], T[1] + 95 * d[1])
line(f, P1, P2, GREEN); line(f, O, T, ORANGE); dot(f, O); dot(f, T); rt(f, T, O, P2)
L(f, O, "O", -6, -14); L(f, T, "P", 4, 30); L(f, P2, "T", 14, 6); L(f, P2, "tangent", 40, 30, GREEN, 17)
f.text(640, 385, "Tangent ⊥ radius: angle OPT = 90°", 19)
f.save(os.path.join(OUT, "fig44-1-semicircle-tangent.png"))

# 44.2 angle at centre; same segment
f = Fig(900, 400); R = 130
O = (220, 190); circ(f, O, R); A = pt(O, 215, R); B = pt(O, 325, R); C = pt(O, 100, R)
line(f, A, O, ORANGE); line(f, B, O, ORANGE); line(f, A, C, GREEN); line(f, B, C, GREEN); dot(f, O)
ang(f, O, A, B, 30, ORANGE); ang(f, C, A, B, 36, GREEN)
L(f, A, "A", -16, 18); L(f, B, "B", 16, 18); L(f, C, "C", 0, -12); L(f, O, "O", 0, -12)
L(f, O, "2x", 0, 58, ORANGE, 18); L(f, C, "x", 0, 62, GREEN, 18)
f.text(220, 370, "Angle at centre = 2 × angle at circumference", 18)
O = (660, 190); circ(f, O, R); A = pt(O, 205, R); B = pt(O, 335, R); C = pt(O, 125, R); D = pt(O, 60, R)
for P in (C, D): line(f, A, P, GREEN); line(f, B, P, GREEN)
line(f, A, B, NAVY, 2.5); ang(f, C, A, B, 32, ORANGE); ang(f, D, A, B, 32, ORANGE)
L(f, A, "A", -16, 18); L(f, B, "B", 16, 18); L(f, C, "C", -10, -12); L(f, D, "D", 10, -12)
f.text(660, 370, "Angles in the same segment are equal", 18)
f.save(os.path.join(OUT, "fig44-2-centre-segment.png"))

# 44.3 cyclic quadrilateral; alternate segment
f = Fig(900, 410); R = 130
O = (220, 180); circ(f, O, R); A = pt(O, 140, R); B = pt(O, 50, R); C = pt(O, 330, R); D = pt(O, 230, R)
f.add('<polygon points="%s" fill="%s" fill-opacity="0.1" stroke="%s" stroke-width="3"/>' % (" ".join("%.1f,%.1f" % p for p in (A, B, C, D)), GREEN, GREEN))
ang(f, A, D, B, 30, ORANGE); ang(f, C, B, D, 30, ORANGE); ang(f, B, A, C, 26, BLUE); ang(f, D, C, A, 26, BLUE)
L(f, A, "A", -14, -8); L(f, B, "B", 14, -8); L(f, C, "C", 16, 16); L(f, D, "D", -16, 18)
f.text(220, 358, "Cyclic quadrilateral:", 18); f.text(220, 384, "A + C = 180° and B + D = 180°", 18)
O = (660, 160); circ(f, O, R); T = pt(O, 270, R); B = pt(O, 20, R); C = pt(O, 145, R)
P1 = (T[0] - 170, T[1]); P2 = (T[0] + 170, T[1]); line(f, P1, P2, GREEN)
line(f, T, B, NAVY); line(f, T, C, NAVY); line(f, B, C, NAVY)
ang(f, T, P2, B, 38, ORANGE); ang(f, C, T, B, 38, ORANGE)
L(f, T, "T", 0, 30); L(f, B, "B", 16, 0); L(f, C, "C", -14, -8); L(f, P2, "tangent", -20, -12, GREEN, 17)
f.text(660, 358, "Alternate segment theorem:", 18); f.text(660, 384, "tangent-chord angle = angle TCB", 18)
f.save(os.path.join(OUT, "fig44-3-cyclic-alternate.png"))
print("ok")
