"""Figures for Lesson 42 (Symmetry). Run: python3 fig_l42.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(42))
os.makedirs(OUT, exist_ok=True)
def line(f, a, b, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (a[0], a[1], b[0], b[1], c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def poly(f, pts, c=BLUE, op=0.15, w=3):
    f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % p for p in pts), c, op, c, w))
def sym(f, cx, cy, ang, L, c=RED):
    a = math.radians(ang); dx, dy = L * math.cos(a), -L * math.sin(a)
    line(f, (cx - dx, cy - dy), (cx + dx, cy + dy), c, 2.5, "9,6")
def reg(cx, cy, r, n, start=90):
    return [(cx + r * math.cos(math.radians(start + 360 * i / n)), cy - r * math.sin(math.radians(start + 360 * i / n))) for i in range(n)]
def dot(f, x, y, c=NAVY): f.add('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"/>' % (x, y, c))

# 42.1 lines of symmetry: isosceles, equilateral, rectangle, square
f = Fig(960, 340)
cy = 160
# isosceles
P = [(120, 60), (60, 240), (180, 240)]; poly(f, P); sym(f, 120, 150, 90, 115)
f.text(120, 300, "Isosceles: 1", 19)
# equilateral (centroid at (360,170))
P = reg(360, 170, 100, 3); poly(f, P, ORANGE)
for a in (90, 210, 330): sym(f, 360, 170, a, 120)
f.text(360, 300, "Equilateral: 3", 19)
# rectangle
P = [(510, 90), (690, 90), (690, 220), (510, 220)]; poly(f, P, GREEN)
sym(f, 600, 155, 90, 90); sym(f, 600, 155, 0, 115)
f.text(600, 300, "Rectangle: 2", 19)
# square
P = [(760, 80), (900, 80), (900, 220), (760, 220)]; poly(f, P, BLUE)
for a in (0, 45, 90, 135): sym(f, 830, 150, a, 100 if a % 90 == 0 else 120)
f.text(830, 300, "Square: 4", 19)
f.save(os.path.join(OUT, "fig42-1-lines-of-symmetry.png"))

# 42.2 rotational symmetry: parallelogram, rhombus, regular hexagon, kite
f = Fig(960, 360)
P = [(60, 220), (110, 100), (240, 100), (190, 220)]; poly(f, P, BLUE); dot(f, 150, 160)
f.text(150, 280, "Parallelogram", 19); f.text(150, 308, "lines 0, order 2", 17, GREY)
P = [(380, 70), (450, 160), (380, 250), (310, 160)]; poly(f, P, ORANGE); sym(f, 380, 160, 90, 110); sym(f, 380, 160, 0, 95); dot(f, 380, 160)
f.text(380, 280, "Rhombus", 19); f.text(380, 308, "lines 2, order 2", 17, GREY)
P = reg(610, 160, 95, 6, 0); poly(f, P, GREEN); dot(f, 610, 160)
f.text(610, 280, "Regular hexagon", 19); f.text(610, 308, "lines 6, order 6", 17, GREY)
P = [(840, 70), (900, 130), (840, 250), (780, 130)]; poly(f, P, BLUE); sym(f, 840, 160, 90, 110)
f.text(840, 280, "Kite", 19); f.text(840, 308, "lines 1, order 1", 17, GREY)
f.save(os.path.join(OUT, "fig42-2-rotational.png"))

# 42.3 3D: cuboid plane, cylinder axis, square-based pyramid axis, cone axis
f = Fig(960, 380)
# cuboid with one plane of symmetry (vertical, through middle of length)
x0, y0, w, h, dx, dy = 50, 140, 170, 110, 60, -45
F = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
poly(f, F, BLUE, 0.08)
line(f, (x0, y0), (x0 + dx, y0 + dy), BLUE); line(f, (x0 + w, y0), (x0 + w + dx, y0 + dy), BLUE); line(f, (x0 + w, y0 + h), (x0 + w + dx, y0 + h + dy), BLUE)
line(f, (x0 + dx, y0 + dy), (x0 + w + dx, y0 + dy), BLUE); line(f, (x0 + w + dx, y0 + dy), (x0 + w + dx, y0 + h + dy), BLUE)
line(f, (x0, y0 + h), (x0 + dx, y0 + h + dy), BLUE, 2, "6,5"); line(f, (x0 + dx, y0 + h + dy), (x0 + w + dx, y0 + h + dy), BLUE, 2, "6,5"); line(f, (x0 + dx, y0 + dy), (x0 + dx, y0 + h + dy), BLUE, 2, "6,5")
m = x0 + w / 2
poly(f, [(m, y0), (m + dx, y0 + dy), (m + dx, y0 + h + dy), (m, y0 + h)], RED, 0.25, 2.5)
f.text(165, 300, "Cuboid", 19); f.text(165, 328, "a plane of symmetry", 17, GREY)
# cylinder with axis
cx, top, bot, rx, ry = 400, 90, 240, 60, 18
f.add('<path d="M%d,%d L%d,%d A%d,%d 0 0 0 %d,%d L%d,%d" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="3"/>' % (cx - rx, top, cx - rx, bot, rx, ry, cx + rx, bot, cx + rx, top, ORANGE, ORANGE))
f.add('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" fill-opacity="0.2" stroke="%s" stroke-width="3"/>' % (cx, top, rx, ry, ORANGE, ORANGE))
f.add('<path d="M%d,%d A%d,%d 0 0 1 %d,%d" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6,5"/>' % (cx - rx, bot, rx, ry, cx + rx, bot, ORANGE))
line(f, (cx, top - 40), (cx, bot + 40), RED, 2.5, "9,6")
f.text(cx, 300, "Cylinder", 19); f.text(cx, 328, "axis of symmetry", 17, GREY)
# square-based pyramid with axis
A = (600, 230); B = (700, 230); C = (735, 195); D = (635, 195); T = (667, 70)
poly(f, [A, B, T], GREEN, 0.12); poly(f, [B, C, T], GREEN, 0.2)
line(f, A, D, GREEN, 2, "6,5"); line(f, D, C, GREEN, 2, "6,5"); line(f, D, T, GREEN, 2, "6,5")
line(f, (667, 40), (667, 255), RED, 2.5, "9,6")
f.text(667, 300, "Square-based pyramid", 19); f.text(667, 328, "axis, order 4", 17, GREY)
# cone with axis
cx, top, bot, rx, ry = 870, 80, 230, 55, 16
f.add('<path d="M%d,%d L%d,%d A%d,%d 0 0 0 %d,%d Z" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="3"/>' % (cx, top, cx - rx, bot, rx, ry, cx + rx, bot, BLUE, BLUE))
f.add('<path d="M%d,%d A%d,%d 0 0 1 %d,%d" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6,5"/>' % (cx - rx, bot, rx, ry, cx + rx, bot, BLUE))
line(f, (cx, top - 40), (cx, bot + 35), RED, 2.5, "9,6")
f.text(cx, 300, "Cone", 19); f.text(cx, 328, "axis of symmetry", 17, GREY)
f.save(os.path.join(OUT, "fig42-3-solids.png"))
print("ok")
