"""Figures for Lesson 39 (Geometrical Constructions). Run: python3 fig_l39.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(39))
def line(f, x1, y1, x2, y2, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def poly(f, pts, c=BLUE, op=0.12, w=3):
    f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % p for p in pts), c, op, c, w))
def P(cx, cy, a, r): return (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
def arcpath(f, cx, cy, r, a1, a2, c, w=2.5):
    x1, y1 = P(cx, cy, a1, r); x2, y2 = P(cx, cy, a2, r)
    f.add('<path d="M%.1f,%.1f A%.1f,%.1f 0 0 0 %.1f,%.1f" fill="none" stroke="%s" stroke-width="%s"/>' % (x1, y1, r, r, x2, y2, c, w))

# 39.1 protractor measuring an angle of 50 degrees
f = Fig(820, 470)
cx, cy, R = 410, 380, 300
f.add('<path d="M%d,%d A%d,%d 0 0 1 %d,%d Z" fill="#FFF8E1" stroke="%s" stroke-width="2.5"/>' % (cx - R, cy, R, R, cx + R, cy, GREY))
for a in range(0, 181, 5):
    L = 22 if a % 10 == 0 else 12
    line(f, *P(cx, cy, a, R), *P(cx, cy, a, R - L), GREY, 1.5)
    if a % 10 == 0 and 0 < a < 180:
        f.text(*(lambda p: (p[0], p[1] + 6))(P(cx, cy, a, R - 40)), str(a), 13, NAVY, bold=False, halo=False)   # inner scale: anticlockwise from right
        f.text(*(lambda p: (p[0], p[1] + 6))(P(cx, cy, a, R - 68)), str(180 - a), 12, ORANGE, bold=False, halo=False)  # outer: from left
line(f, cx - R, cy, cx + R, cy, GREY, 2)
line(f, cx, cy, cx + R + 60, cy, NAVY, 4)
line(f, cx, cy, *P(cx, cy, 50, R + 60), BLUE, 4)
arcpath(f, cx, cy, 70, 0, 50, RED, 3)
f.add('<circle cx="%d" cy="%d" r="6" fill="%s"/>' % (cx, cy, RED))
f.text(*P(cx, cy, 25, 100), "50°", 22, RED)
f.text(120, 440, "Black numbers start at 0 on the right-hand arm; orange numbers start at 0 on the left.", 16, GREY, "start", bold=False)
f.save(os.path.join(OUT, "fig39-1-protractor.png"))

# 39.2 construct triangle with sides 7, 5, 6 (scale 60 px per cm)
s = 60; Ax, Ay = 160, 420; Bx, By = Ax + 7 * s, Ay
xC = (25 - 36 + 49) / 14; yC = math.sqrt(25 - xC ** 2)
Cx, Cy = Ax + xC * s, Ay - yC * s
f = Fig(820, 520)
line(f, Ax, Ay, Bx, By, NAVY, 3.5)
angA = math.degrees(math.atan2(yC, xC)); angB = math.degrees(math.atan2(yC, xC - 7))
arcpath(f, Ax, Ay, 5 * s, angA - 14, angA + 14, ORANGE, 2.5)
arcpath(f, Bx, By, 6 * s, angB - 12, angB + 12, GREEN, 2.5)
line(f, Ax, Ay, Cx, Cy, NAVY, 3.5); line(f, Bx, By, Cx, Cy, NAVY, 3.5)
for (x, y, t, dx, dy) in [(Ax, Ay, "A", -18, 8), (Bx, By, "B", 18, 8), (Cx, Cy, "C", 0, -18)]:
    f.add('<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (x, y, NAVY)); f.text(x + dx, y + dy, t, 22, NAVY)
f.text((Ax + Bx) / 2, Ay + 34, "AB = 7 cm", 19, NAVY)
f.text((Ax + Cx) / 2 - 50, (Ay + Cy) / 2, "AC = 5 cm", 19, ORANGE, "end")
f.text((Bx + Cx) / 2 + 40, (By + Cy) / 2, "BC = 6 cm", 19, GREEN, "start")
f.text(*(P(Ax, Ay, angA + 16, 5 * s)), "arc radius 5 cm from A", 15, ORANGE, "end", bold=False)
f.text(*(P(Bx, By, angB - 14, 6 * s)), "arc radius 6 cm from B", 15, GREEN, "start", bold=False)
f.save(os.path.join(OUT, "fig39-2-construct-triangle.png"))

# 39.3 nets
f = Fig(900, 760)
u = 45
def sq(x, y, w, h, c=BLUE, op=0.12): poly(f, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], c, op, 2.5)
# cube cross net
ox, oy = 40, 60
for (i, j) in [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]: sq(ox + i * u, oy + j * u, u, u)
f.text(ox + 2 * u, oy + 3 * u + 40, "Net of a cube", 18, NAVY)
# cuboid 3 x 4 x 5 net: l=5, w=4, h=3 (scale 22 px/cm)
k = 22; ox, oy = 360, 40; l, w, h = 5 * k, 4 * k, 3 * k
sq(ox + h, oy, l, h, ORANGE); sq(ox, oy + h, h, w, ORANGE); sq(ox + h, oy + h, l, w, ORANGE); sq(ox + h + l, oy + h, h, w, ORANGE)
sq(ox + h + l + h, oy + h, l, w, ORANGE); sq(ox + h, oy + h + w, l, h, ORANGE)
f.text(ox + h + l / 2, oy + h + w / 2 + 6, "5 × 4", 15, NAVY); f.text(ox + h + l / 2, oy + h / 2 + 6, "5 × 3", 15, NAVY)
f.text(ox + h / 2, oy + h + w / 2 + 6, "3 × 4", 13, NAVY)
f.text(ox + 2 * h + l + l / 2, oy + h + w / 2 + 6, "5 × 4", 15, NAVY)
f.text(ox + h + l / 2 + 120, oy + 2 * h + w + 50, "Net of a 5 cm × 4 cm × 3 cm cuboid", 18, NAVY)
# triangular prism net: right triangle 3-4-5 ends, length 10 (scale 20)
k = 20; ox, oy = 60, 420
L = 10 * k
sq(ox, oy, L, 3 * k, GREEN); sq(ox, oy + 3 * k, L, 4 * k, GREEN); sq(ox, oy + 7 * k, L, 5 * k, GREEN)
poly(f, [(ox, oy + 3 * k), (ox, oy + 7 * k), (ox - 3 * k, oy + 7 * k)], GREEN, 0.25, 2.5)
poly(f, [(ox + L, oy + 3 * k), (ox + L, oy + 7 * k), (ox + L + 3 * k, oy + 3 * k)], GREEN, 0.25, 2.5)
f.text(ox + L / 2, oy + 1.5 * k + 6, "10 × 3", 15, NAVY); f.text(ox + L / 2, oy + 5 * k + 6, "10 × 4", 15, NAVY); f.text(ox + L / 2, oy + 9.5 * k + 6, "10 × 5", 15, NAVY)
f.text(ox + L / 2, oy + 12 * k + 34, "Net of a triangular prism", 18, NAVY)
# square-based pyramid net
cx, cy, b, t = 660, 560, 90, 80
sq(cx - b / 2, cy - b / 2, b, b, RED, 0.12)
for ang in range(4):
    a = math.radians(90 * ang)
    def rot(x, y): return (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a))
    poly(f, [rot(-b / 2, -b / 2), rot(b / 2, -b / 2), rot(0, -b / 2 - t)], RED, 0.22, 2.5)
f.text(cx, cy + b / 2 + t + 40, "Net of a square-based pyramid", 18, NAVY)
f.save(os.path.join(OUT, "fig39-3-nets.png"))

# 39.4 rhombus from two triangles: side 5, diagonal 8 (scale 50)
s = 50; f = Fig(820, 420)
A = (210, 210); C = (A[0] + 8 * s, A[1]); B = (A[0] + 4 * s, A[1] - 3 * s); D = (A[0] + 4 * s, A[1] + 3 * s)
poly(f, [A, B, C, D], BLUE, 0.1, 3.5)
line(f, A[0], A[1], C[0], C[1], GREY, 2, "8 6")
for Pt, c in [(A, ORANGE), (C, GREEN)]:
    for sgn in (1, -1):
        ang = math.degrees(math.atan2(sgn * 3, 4 if Pt is A else -4))
        arcpath(f, Pt[0], Pt[1], 5 * s, ang - 10, ang + 10, c)
for (p, t, dx, dy) in [(A, "A", -20, 8), (B, "B", 0, -16), (C, "C", 20, 8), (D, "D", 0, 30)]:
    f.add('<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (p[0], p[1], NAVY)); f.text(p[0] + dx, p[1] + dy, t, 21, NAVY)
f.text((A[0] + C[0]) / 2, A[1] - 10, "AC = 8 cm", 17, GREY)
f.text((A[0] + B[0]) / 2 - 20, (A[1] + B[1]) / 2 - 10, "5 cm", 17, NAVY, "end")
f.save(os.path.join(OUT, "fig39-4-rhombus.png"))
print("figures written to", OUT)
