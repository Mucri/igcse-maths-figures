"""Figures for Lesson 43 (Angles). Run: python3 fig_l43.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(43))
os.makedirs(OUT, exist_ok=True)
def line(f, a, b, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (a[0], a[1], b[0], b[1], c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def pt(O, ang, r): a = math.radians(ang); return (O[0] + r * math.cos(a), O[1] - r * math.sin(a))
def arc(f, O, a1, a2, r, c=ORANGE, fill=True):
    """arc counterclockwise (maths sense) from a1 to a2 degrees"""
    P, Q = pt(O, a1, r), pt(O, a2, r); large = 1 if (a2 - a1) % 360 > 180 else 0
    if fill:
        f.add('<path d="M%.1f,%.1f L%.1f,%.1f A%d,%d 0 %d 0 %.1f,%.1f Z" fill="%s" fill-opacity="0.25" stroke="%s" stroke-width="2.5"/>' % (O[0], O[1], P[0], P[1], r, r, large, Q[0], Q[1], c, c))
    else:
        f.add('<path d="M%.1f,%.1f A%d,%d 0 %d 0 %.1f,%.1f" fill="none" stroke="%s" stroke-width="2.5"/>' % (P[0], P[1], r, r, large, Q[0], Q[1], c))
def rt(f, O, a, s=18, c=NAVY):
    P = pt(O, a, s); Q = pt(O, a + 90, s); R = (P[0] + Q[0] - O[0], P[1] + Q[1] - O[1])
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" fill="none" stroke="%s" stroke-width="2"/>' % (P[0], P[1], R[0], R[1], Q[0], Q[1], c))
def lab(f, O, ang, r, t, c=NAVY, s=18): x, y = pt(O, ang, r); f.text(x, y + 6, t, s, c)
def arrows(f, a, b, n=1, c=NAVY):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    for i in range(n):
        x = mx + i * 12
        f.add('<path d="M%.1f,%.1f l-12,-7 M%.1f,%.1f l-12,7" stroke="%s" stroke-width="2.5" fill="none"/>' % (x, my, x, my, c))

# 43.1 point, straight line, vertically opposite
f = Fig(960, 360)
O = (160, 170)
for a in (0, 90, 210): line(f, O, pt(O, a, 120))
rt(f, O, 0, 20); arc(f, O, 90, 210, 40, BLUE); arc(f, O, 210, 360, 50, ORANGE)
lab(f, O, 150, 70, "120°", BLUE); lab(f, O, 285, 80, "x", ORANGE, 22)
f.text(160, 335, "Angles at a point: 360°", 18)
O = (480, 220)
line(f, (O[0] - 150, O[1]), (O[0] + 150, O[1])); line(f, O, pt(O, 60, 140))
arc(f, O, 0, 60, 45, BLUE); arc(f, O, 60, 180, 38, ORANGE)
lab(f, O, 30, 75, "60°", BLUE); lab(f, O, 120, 65, "y", ORANGE, 22)
f.text(480, 335, "Angles on a straight line: 180°", 18)
O = (800, 170)
line(f, pt(O, 30, 130), pt(O, 210, 130)); line(f, pt(O, 120, 120), pt(O, 300, 120))
arc(f, O, 30, 120, 40, BLUE); arc(f, O, 210, 300, 40, BLUE); arc(f, O, 120, 210, 34, ORANGE); arc(f, O, 300, 390, 34, ORANGE)
lab(f, O, 75, 62, "a", BLUE, 22); lab(f, O, 255, 62, "a", BLUE, 22); lab(f, O, 165, 58, "b", ORANGE, 22); lab(f, O, 345, 58, "b", ORANGE, 22)
f.text(800, 335, "Vertically opposite: equal", 18)
f.save(os.path.join(OUT, "fig43-1-point-line-opposite.png"))

# 43.2 parallel lines: corresponding, alternate, co-interior
f = Fig(960, 380)
for k, (name, rule, mode) in enumerate([("Corresponding", "equal (F shape)", 0), ("Alternate", "equal (Z shape)", 1), ("Co-interior", "add to 180° (C shape)", 2)]):
    x0 = 20 + k * 320
    y1, y2 = 110, 250
    line(f, (x0, y1), (x0 + 280, y1)); line(f, (x0, y2), (x0 + 280, y2))
    arrows(f, (x0 + 220, y1), (x0 + 260, y1)); arrows(f, (x0 + 220, y2), (x0 + 260, y2))
    T1 = (x0 + 170, y1); T2 = (x0 + 110, y2)
    ang = math.degrees(math.atan2(y2 - y1, T1[0] - T2[0]))  # angle of transversal measured upward from T2
    top = pt(T1, ang, 55); bot = pt(T2, ang + 180, 55); line(f, bot, top, GREEN, 3)
    if mode == 0:
        arc(f, T1, 0, ang, 34, ORANGE); arc(f, T2, 0, ang, 34, ORANGE)
    elif mode == 1:
        arc(f, T1, 180, 180 + ang, 34, ORANGE); arc(f, T2, 0, ang, 34, ORANGE)
    else:
        arc(f, T1, 180 + ang, 360, 34, BLUE); arc(f, T2, 0, ang, 34, ORANGE)
    f.text(x0 + 140, 330, name, 19); f.text(x0 + 140, 357, rule, 17, GREY)
f.save(os.path.join(OUT, "fig43-2-parallel-lines.png"))

# 43.3 polygon: hexagon split into 4 triangles, regular pentagon exterior angles
f = Fig(960, 400)
C = (230, 190); R = 140
H = [pt(C, 90 + 60 * i + 15, R) for i in range(6)]
H = [(C[0] + R * math.cos(math.radians(200 + 52 * i + (i * i))), C[1] - R * math.sin(math.radians(200 + 52 * i + (i * i)))) for i in range(6)]
f.add('<polygon points="%s" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="3"/>' % (" ".join("%.1f,%.1f" % p for p in H), BLUE, BLUE))
for i in (2, 3, 4): line(f, H[0], H[i], ORANGE, 2.5, "8,6")
f.text(230, 370, "6 sides: 4 triangles, 4 × 180° = 720°", 18)
C = (720, 190); R = 110
P = [pt(C, 90 + 72 * i, R) for i in range(5)]
f.add('<polygon points="%s" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="3"/>' % (" ".join("%.1f,%.1f" % p for p in P), GREEN, GREEN))
for i in range(5):
    A, B = P[i], P[(i + 1) % 5]
    d = (B[0] - A[0], B[1] - A[1]); L = math.hypot(*d); E = (B[0] + d[0] / L * 70, B[1] + d[1] / L * 70)
    line(f, B, E, GREEN, 2.5, "8,6")
    a1 = math.degrees(math.atan2(-(d[1]), d[0])); a2 = a1 + 72
    arc(f, B, a1, a2, 30, ORANGE)
f.text(720, 370, "Regular pentagon: exterior angles 5 × 72° = 360°", 18)
f.save(os.path.join(OUT, "fig43-3-polygons.png"))
print("ok")
