"""Figures for Lesson 49 (Surface Area and Volume). Run: python3 fig_l49.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(49))
os.makedirs(OUT, exist_ok=True)
def line(f, a, b, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (a[0], a[1], b[0], b[1], c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def poly(f, pts, c=BLUE, op=0.15, w=3):
    f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % p for p in pts), c, op, c, w))
def ell(f, cx, cy, rx, ry, c, op=0.15, dash_back=False):
    if dash_back:
        f.add('<path d="M%d,%d A%d,%d 0 0 1 %d,%d" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6,5"/>' % (cx - rx, cy, rx, ry, cx + rx, cy, c))
        f.add('<path d="M%d,%d A%d,%d 0 0 0 %d,%d" fill="none" stroke="%s" stroke-width="3"/>' % (cx - rx, cy, rx, ry, cx + rx, cy, c))
    else:
        f.add('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="3"/>' % (cx, cy, rx, ry, c, op, c))
def T(f, x, y, t, c=NAVY, s=17, a="middle"): f.text(x, y, t, s, c, a)

# 49.1 cuboid, triangular prism, cylinder and its net
f = Fig(980, 360)
# cuboid 5 x 4 x 3 (scale 26)
x0, y0, l, h, dx, dy = 30, 150, 130, 78, 55, -40
poly(f, [(x0, y0), (x0 + l, y0), (x0 + l, y0 + h), (x0, y0 + h)], BLUE, 0.12)
poly(f, [(x0, y0), (x0 + dx, y0 + dy), (x0 + l + dx, y0 + dy), (x0 + l, y0)], BLUE, 0.22)
poly(f, [(x0 + l, y0), (x0 + l + dx, y0 + dy), (x0 + l + dx, y0 + h + dy), (x0 + l, y0 + h)], BLUE, 0.3)
T(f, x0 + l / 2, y0 + h + 24, "l = 5 cm"); T(f, x0 + l + dx + 8, y0 + dy + h / 2 + 6, "h = 3 cm", NAVY, 17, "start"); T(f, x0 + l + dx / 2 + 10, y0 + h + dy / 2 + 22, "w = 4 cm", NAVY, 17, "start")
T(f, 120, 330, "Cuboid", NAVY, 19)
# triangular prism
x0, y0 = 330, 230; A = (x0, y0); B = (x0 + 90, y0); C = (x0 + 30, y0 - 80); d = (110, -45)
poly(f, [A, B, C], ORANGE, 0.35)
for P in (A, B, C): line(f, P, (P[0] + d[0], P[1] + d[1]), ORANGE, 3, "6,5" if P == A else None)
line(f, (B[0] + d[0], B[1] + d[1]), (C[0] + d[0], C[1] + d[1]), ORANGE); line(f, (A[0] + d[0], A[1] + d[1]), (B[0] + d[0], B[1] + d[1]), ORANGE, 2, "6,5"); line(f, (A[0] + d[0], A[1] + d[1]), (C[0] + d[0], C[1] + d[1]), ORANGE, 2, "6,5")
T(f, x0 + 45, y0 + 26, "cross-section", RED, 15)
T(f, 420, 330, "Prism: V = area of cross-section × length", NAVY, 17)
# cylinder and net
cx, top, bot, rx, ry = 650, 90, 230, 45, 14
f.add('<path d="M%d,%d L%d,%d A%d,%d 0 0 0 %d,%d L%d,%d" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="3"/>' % (cx - rx, top, cx - rx, bot, rx, ry, cx + rx, bot, cx + rx, top, GREEN, GREEN))
ell(f, cx, top, rx, ry, GREEN, 0.25); ell(f, cx, bot, rx, ry, GREEN, 0, True)
line(f, (cx, top), (cx + rx, top), RED, 2.5); T(f, cx + rx / 2, top - 8, "r", RED, 17)
T(f, cx - rx - 10, (top + bot) / 2, "h", NAVY, 18, "end")
nx, ny, nw, nh = 770, 110, 170, 100
poly(f, [(nx, ny), (nx + nw, ny), (nx + nw, ny + nh), (nx, ny + nh)], GREEN, 0.15)
f.add('<circle cx="%d" cy="%d" r="28" fill="%s" fill-opacity="0.25" stroke="%s" stroke-width="3"/>' % (nx + nw / 2, ny - 30, GREEN, GREEN))
f.add('<circle cx="%d" cy="%d" r="28" fill="%s" fill-opacity="0.25" stroke="%s" stroke-width="3"/>' % (nx + nw / 2, ny + nh + 30, GREEN, GREEN))
T(f, nx + nw / 2, ny + nh / 2 + 6, "2πr × h", NAVY, 17); T(f, nx + nw + 8, ny + nh / 2 + 6, "h", NAVY, 17, "start")
T(f, 780, 330, "Cylinder and its net", NAVY, 19)
f.save(os.path.join(OUT, "fig49-1-prisms.png"))

# 49.2 pyramid, cone, sphere
f = Fig(980, 360)
# square-based pyramid
A = (60, 250); B = (220, 250); C = (275, 205); D = (115, 205); M = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2); Tp = (M[0], 60)
poly(f, [A, B, Tp], BLUE, 0.12); poly(f, [B, C, Tp], BLUE, 0.22)
line(f, A, D, BLUE, 2, "6,5"); line(f, D, C, BLUE, 2, "6,5"); line(f, D, Tp, BLUE, 2, "6,5")
line(f, Tp, M, RED, 2.5, "8,6"); T(f, M[0] + 8, 150, "h", RED, 18, "start")
T(f, 165, 330, "Pyramid: V = ⅓ × base area × h", NAVY, 17)
# cone
cx, top, bot, rx, ry = 490, 60, 250, 85, 22
f.add('<path d="M%d,%d L%d,%d A%d,%d 0 0 0 %d,%d Z" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="3"/>' % (cx, top, cx - rx, bot, rx, ry, cx + rx, bot, ORANGE, ORANGE))
f.add('<path d="M%d,%d A%d,%d 0 0 1 %d,%d" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6,5"/>' % (cx - rx, bot, rx, ry, cx + rx, bot, ORANGE))
line(f, (cx, top), (cx, bot), RED, 2.5, "8,6"); line(f, (cx, bot), (cx + rx, bot), NAVY, 2.5)
f.add('<path d="M%d,%d l12,0 l0,-12" fill="none" stroke="%s" stroke-width="2"/>' % (cx, bot - 12, NAVY))
T(f, cx - 10, 160, "h", RED, 18, "end"); T(f, cx + rx / 2, bot - 8, "r", NAVY, 18); T(f, cx + rx / 2 + 14, 150, "l", GREEN, 20, "start")
line(f, (cx + 6, top + 4), (cx + rx - 2, bot - 2), GREEN, 4)
T(f, 490, 330, "Cone: l² = r² + h²", NAVY, 17)
# sphere
cx, cy, R = 810, 160, 95
f.add('<circle cx="%d" cy="%d" r="%d" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="3"/>' % (cx, cy, R, BLUE, BLUE))
f.add('<path d="M%d,%d A%d,%d 0 0 0 %d,%d" fill="none" stroke="%s" stroke-width="2"/>' % (cx - R, cy, R, 26, cx + R, cy, BLUE))
f.add('<path d="M%d,%d A%d,%d 0 0 1 %d,%d" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6,5"/>' % (cx - R, cy, R, 26, cx + R, cy, BLUE))
line(f, (cx, cy), (cx + R * 0.7, cy - R * 0.7), RED, 2.5); f.add('<circle cx="%d" cy="%d" r="4" fill="%s"/>' % (cx, cy, NAVY))
T(f, cx + 22, cy - 40, "r", RED, 18)
T(f, 810, 330, "Sphere", NAVY, 19)
f.save(os.path.join(OUT, "fig49-2-pyramid-cone-sphere.png"))
print("ok")
