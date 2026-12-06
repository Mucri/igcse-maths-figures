"""Figures for Lesson 38 (Geometrical Terms). Run: python3 fig_l38.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(38))
def line(f, x1, y1, x2, y2, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def poly(f, pts, c=BLUE, op=0.12, w=3, close=True):
    tag = "polygon" if close else "polyline"
    f.add('<%s points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (tag, " ".join("%.1f,%.1f" % p for p in pts), c if close else "none", op, c, w))
def arc(f, cx, cy, r, a1, a2, c=ORANGE, w=3):
    """angles in degrees, anticlockwise from east (screen y down)"""
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
    x1, y1 = p(a1); x2, y2 = p(a2); large = 1 if (a2 - a1) % 360 > 180 else 0
    f.add('<path d="M%.1f,%.1f A%.1f,%.1f 0 %d 0 %.1f,%.1f" fill="none" stroke="%s" stroke-width="%s"/>' % (x1, y1, r, r, large, x2, y2, c, w))
def ray(cx, cy, a, L): return (cx + L * math.cos(math.radians(a)), cy - L * math.sin(math.radians(a)))

# 38.1 types of angle
f = Fig(900, 470)
specs = [(110, "Acute", "less than 90°", 50), (330, "Right angle", "exactly 90°", 90), (560, "Obtuse", "between 90° and 180°", 130),
         (110, "Straight", "exactly 180°", 180), (330, "Reflex", "between 180° and 360°", 220), (560, "Full turn", "360°", 359.5)]
for k, (cx, name, desc, ang) in enumerate(specs):
    cx = [120, 420, 720][k % 3]; cy = 150 if k < 3 else 340
    line(f, cx - 0 if ang < 180 else cx, cy, cx + 110, cy)
    if ang == 180: line(f, cx, cy, cx - 110, cy)
    elif ang < 359: line(f, cx, cy, *ray(cx, cy, ang, 110))
    if ang == 90:
        poly(f, [(cx + 22, cy), (cx + 22, cy - 22), (cx, cy - 22)], ORANGE, 0, 3, close=False)
    else:
        arc(f, cx, cy, 34, 0, ang)
    f.dot = None
    f.add('<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (cx, cy, NAVY))
    ly = cy + 40 if k < 3 else cy + 95
    f.text(cx + 20, ly, name, 20, NAVY)
    f.text(cx + 20, ly + 24, desc, 17, GREY, bold=False)
f.save(os.path.join(OUT, "fig38-1-angles.png"))

# 38.2 special quadrilaterals
f = Fig(900, 560)
def lab(x, y, t, s=""):
    f.text(x, y, t, 20, NAVY); 
    if s: f.text(x, y + 24, s, 16, GREY, bold=False)
poly(f, [(60, 60), (220, 60), (220, 220), (60, 220)], BLUE); lab(140, 254, "Square")
poly(f, [(330, 90), (560, 90), (560, 210), (330, 210)], BLUE); lab(445, 254, "Rectangle")
poly(f, [(670, 210), (720, 90), (870, 90), (820, 210)], BLUE); lab(770, 254, "Parallelogram")
poly(f, [(140, 300), (230, 400), (140, 500), (50, 400)], ORANGE); lab(140, 534, "Rhombus")
poly(f, [(445, 300), (525, 360), (445, 500), (365, 360)], ORANGE); lab(445, 534, "Kite")
poly(f, [(690, 480), (720, 340), (820, 340), (870, 480)], ORANGE); lab(770, 534, "Trapezium")
# equal-side ticks and parallel arrows (simple)
def tick(x1, y1, x2, y2, n=1):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    for i in range(n):
        o = (i - (n - 1) / 2) * 7
        line(f, mx + ux * o - nx * 9, my + uy * o - ny * 9, mx + ux * o + nx * 9, my + uy * o + ny * 9, NAVY, 2.5)
for a, b in [((60, 60), (220, 60)), ((220, 60), (220, 220)), ((220, 220), (60, 220)), ((60, 220), (60, 60))]: tick(*a, *b)
for a, b in [((140, 300), (230, 400)), ((230, 400), (140, 500)), ((140, 500), (50, 400)), ((50, 400), (140, 300))]: tick(*a, *b)
tick(445, 300, 525, 360); tick(445, 300, 365, 360); tick(525, 360, 445, 500, 2); tick(365, 360, 445, 500, 2)
tick(330, 90, 560, 90); tick(330, 210, 560, 210); tick(330, 90, 330, 210, 2); tick(560, 90, 560, 210, 2)
def arrowhead(x, y, ang, n=1):
    for i in range(n):
        xx = x + i * 10 * math.cos(ang); yy = y + i * 10 * math.sin(ang)
        p1 = (xx - 11 * math.cos(ang - 0.5), yy - 11 * math.sin(ang - 0.5)); p2 = (xx - 11 * math.cos(ang + 0.5), yy - 11 * math.sin(ang + 0.5))
        f.add('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="2.5"/>' % (p1[0], p1[1], xx, yy, p2[0], p2[1], NAVY))
arrowhead(795, 90, 0); arrowhead(745, 210, 0); arrowhead(695, 150, math.atan2(-120, 50), 2); arrowhead(845, 150, math.atan2(-120, 50), 2)
arrowhead(770, 340, 0); arrowhead(780, 480, 0)
f.save(os.path.join(OUT, "fig38-2-quadrilaterals.png"))

# 38.3 solids (oblique drawings)
f = Fig(900, 600)
def box(x, y, w, h, dx, dy, c):
    front = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    poly(f, front, c, 0.12)
    poly(f, [(x, y), (x + dx, y - dy), (x + w + dx, y - dy), (x + w, y)], c, 0.2)
    poly(f, [(x + w, y), (x + w + dx, y - dy), (x + w + dx, y + h - dy), (x + w, y + h)], c, 0.28)
box(40, 110, 110, 110, 45, 40, BLUE); f.text(120, 270, "Cube", 19, NAVY)
box(250, 130, 170, 90, 45, 40, BLUE); f.text(355, 270, "Cuboid", 19, NAVY)
# triangular prism
A, B, C = (520, 220), (620, 220), (570, 140); d = (90, -45)
poly(f, [A, B, C], ORANGE, 0.15)
poly(f, [C, (C[0] + d[0], C[1] + d[1]), (B[0] + d[0], B[1] + d[1]), B], ORANGE, 0.25)
f.text(615, 270, "Triangular prism", 19, NAVY)
# cylinder
cx, top, bot, rx, ry = 800, 110, 220, 55, 16
f.add('<path d="M%d,%d L%d,%d A%d,%d 0 0 0 %d,%d L%d,%d" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="3"/>' % (cx - rx, top, cx - rx, bot, rx, ry, cx + rx, bot, cx + rx, top, GREEN, GREEN))
f.add('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" fill-opacity="0.25" stroke="%s" stroke-width="3"/>' % (cx, top, rx, ry, GREEN, GREEN))
f.text(800, 270, "Cylinder", 19, NAVY)
# square-based pyramid
base = [(50, 500), (160, 500), (200, 465), (90, 465)]; apex = (125, 350)
poly(f, base, RED, 0.08); poly(f, [base[0], base[1], apex], RED, 0.15); poly(f, [base[1], base[2], apex], RED, 0.25)
f.text(125, 545, "Pyramid", 19, NAVY)
# cone
cx, cy, rx, ry = 340, 490, 65, 18
f.add('<path d="M%d,%d L%d,%d L%d,%d A%d,%d 0 0 1 %d,%d" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="3"/>' % (cx - rx, cy, cx, 350, cx + rx, cy, rx, ry, cx - rx, cy, ORANGE, ORANGE))
f.add('<path d="M%d,%d A%d,%d 0 0 1 %d,%d" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6 5"/>' % (cx - rx, cy, rx, ry, cx + rx, cy, ORANGE))
f.text(340, 545, "Cone", 19, NAVY)
# sphere and hemisphere
f.add('<circle cx="540" cy="430" r="65" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="3"/>' % (BLUE, BLUE))
f.add('<ellipse cx="540" cy="430" rx="65" ry="16" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6 5"/>' % BLUE)
f.text(540, 545, "Sphere", 19, NAVY)
# frustum
cx, t, b = 770, 390, 490
f.add('<path d="M%d,%d L%d,%d A%d,%d 0 0 0 %d,%d L%d,%d" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="3"/>' % (cx - 40, t, cx - 75, b, 75, 18, cx + 75, b, cx + 40, t, GREEN, GREEN))
f.add('<ellipse cx="%d" cy="%d" rx="40" ry="11" fill="%s" fill-opacity="0.25" stroke="%s" stroke-width="3"/>' % (cx, t, GREEN, GREEN))
f.text(770, 545, "Frustum of a cone", 19, NAVY)
f.save(os.path.join(OUT, "fig38-3-solids.png"))

# 38.4 parts of a circle
f = Fig(900, 470)
cx, cy, r = 230, 235, 170
f.add('<circle cx="%d" cy="%d" r="%d" fill="#ffffff" stroke="%s" stroke-width="3"/>' % (cx, cy, r, NAVY))
# sector (shaded) between 20 and 80 degrees
p1, p2 = ray(cx, cy, 20, r), ray(cx, cy, 80, r)
f.add('<path d="M%d,%d L%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f Z" fill="%s" fill-opacity="0.25" stroke="%s" stroke-width="3"/>' % (cx, cy, p1[0], p1[1], r, r, p2[0], p2[1], ORANGE, ORANGE))
# segment cut by chord between 200 and 250 degrees
q1, q2 = ray(cx, cy, 200, r), ray(cx, cy, 250, r)
f.add('<path d="M%.1f,%.1f A%d,%d 0 0 1 %.1f,%.1f Z" fill="%s" fill-opacity="0.25" stroke="%s" stroke-width="3"/>' % (q1[0], q1[1], r, r, q2[0], q2[1], GREEN, GREEN))
# diameter and radius
d1, d2 = ray(cx, cy, 150, r), ray(cx, cy, 330, r)
line(f, d1[0], d1[1], d2[0], d2[1], BLUE, 3)
# tangent at 290 degrees
t = ray(cx, cy, 290, r); ux, uy = math.cos(math.radians(20)), -math.sin(math.radians(20))
line(f, t[0] - 140 * ux, t[1] - 140 * uy, t[0] + 140 * ux, t[1] + 140 * uy, RED, 3)
f.add('<circle cx="%d" cy="%d" r="5" fill="%s"/>' % (cx, cy, NAVY))
f.text(cx - 8, cy + 26, "centre", 16, NAVY)
f.text(*ray(cx, cy, 50, r * 0.62), "sector", 17, ORANGE)
f.text(*ray(cx, cy, 225, r * 0.82), "segment", 16, GREEN)
f.text(*ray(cx, cy, 160, r * 0.5), "diameter", 17, BLUE)
f.text(*ray(cx, cy, 88, r * 0.55), "radius", 16, ORANGE, "end")
f.text(t[0] + 125 * ux + 10, t[1] + 125 * uy - 14, "tangent", 17, RED)
f.text(*ray(cx, cy, 225, r + 34), "chord", 16, GREEN)
f.text(*ray(cx, cy, 50, r + 30), "arc", 17, ORANGE)
# key on the right
rows = [("radius", "centre to the circle (half the diameter)"), ("diameter", "chord through the centre"), ("circumference", "the distance round the circle"),
        ("chord", "line joining two points on the circle"), ("arc", "part of the circumference (minor or major)"), ("sector", "region between two radii and an arc"),
        ("segment", "region between a chord and an arc"), ("tangent", "line touching the circle at one point")]
for k, (a, b) in enumerate(rows):
    f.text(450, 60 + k * 48, a, 18, NAVY, "start"); f.text(450, 82 + k * 48, b, 15, GREY, "start", bold=False)
f.save(os.path.join(OUT, "fig38-4-circle.png"))
print("figures written to", OUT)
