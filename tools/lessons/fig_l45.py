"""Figures for Lesson 45 (Circle Theorems II). Run: python3 fig_l45.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(45))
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

def tick(f, P, Q, n=1, c=NAVY):
    mx, my = (P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2; a = math.atan2(Q[1] - P[1], Q[0] - P[0]); nx, ny = -math.sin(a), math.cos(a)
    for i in range(n):
        ox = (i - (n - 1) / 2) * 7; cx, cy = mx + ox * math.cos(a), my + ox * math.sin(a)
        line(f, (cx - 9 * nx, cy - 9 * ny), (cx + 9 * nx, cy + 9 * ny), c, 2.5)

# 45.1 equal chords equidistant; perpendicular from centre bisects chord
f = Fig(900, 410); R = 140
O = (220, 190); circ(f, O, R); dot(f, O)
for (a1, a2, c) in [(110, 190, ORANGE), (-10, 70, GREEN)]:
    A, B = pt(O, a1, R), pt(O, a2, R); line(f, A, B, c); M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    line(f, O, M, RED, 2.5, "8,6"); rt(f, M, O, B, 14); tick(f, O, M, 1, RED)
L(f, pt(O, 110, R), "A", -6, -12); L(f, pt(O, 190, R), "B", -16, 10); L(f, pt(O, 70, R), "C", 6, -12); L(f, pt(O, -10, R), "D", 18, 10); L(f, O, "O", 0, 30)
f.text(220, 385, "Equal chords are equidistant from O", 18)
O = (660, 190); circ(f, O, R); dot(f, O)
A, B = pt(O, 215, R), pt(O, 325, R); line(f, A, B, ORANGE); M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
line(f, (M[0], M[1] + 40), (M[0], O[1] - R - 30), RED, 2.5, "8,6"); rt(f, M, B, O, 14)
tick(f, A, M, 2); tick(f, M, B, 2)
L(f, A, "A", -16, 16); L(f, B, "B", 16, 16); L(f, M, "M", 18, 26); L(f, O, "O", 18, -6)
f.text(660, 385, "Perpendicular bisector of a chord passes through O", 18)
f.save(os.path.join(OUT, "fig45-1-chords.png"))

# 45.2 tangents from an external point
f = Fig(900, 380); R = 120
O = (300, 190); circ(f, O, R); dot(f, O)
P = (700, 190); d = P[0] - O[0]; t = math.degrees(math.acos(R / d))
A, B = pt(O, t, R), pt(O, -t, R)
line(f, P, A, GREEN); line(f, P, B, GREEN); line(f, O, A, ORANGE); line(f, O, B, ORANGE); line(f, O, P, NAVY, 2, "8,6")
rt(f, A, O, P, 14); rt(f, B, P, O, 14); tick(f, A, P, 1, GREEN); tick(f, B, P, 1, GREEN); dot(f, P)
L(f, A, "A", -4, -14); L(f, B, "B", -4, 30); L(f, O, "O", -20, 6); L(f, P, "P", 18, 6)
f.text(450, 360, "PA = PB; OP bisects angle APB and angle AOB", 18)
f.save(os.path.join(OUT, "fig45-2-tangents.png"))
print("ok")
