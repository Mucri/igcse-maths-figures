"""Figures for Lesson 50 (Compound Shapes and Parts of Shapes). Run: python3 fig_l50.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(50))
os.makedirs(OUT, exist_ok=True)
def line(f, a, b, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (a[0], a[1], b[0], b[1], c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def poly(f, pts, c=BLUE, op=0.15, w=3):
    f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % p for p in pts), c, op, c, w))
def T(f, x, y, t, c=NAVY, s=17, a="middle"): f.text(x, y, t, s, c, a)

# 50.1 L-shape, garden (rectangle + semicircle), segment
f = Fig(980, 330); k = 18
# L shape: 10 x 8 outer, cut 6 x 4 from top right
x0, yb = 60, 250
P = [(x0, yb), (x0 + 10 * k, yb), (x0 + 10 * k, yb - 4 * k), (x0 + 4 * k, yb - 4 * k), (x0 + 4 * k, yb - 8 * k), (x0, yb - 8 * k)]
poly(f, P, BLUE, 0.15); line(f, (x0, yb - 4 * k), (x0 + 4 * k, yb - 4 * k), RED, 2.5, "8,6")
T(f, x0 + 5 * k, yb + 24, "10 m"); T(f, x0 - 8, yb - 4 * k, "8 m", NAVY, 17, "end"); T(f, x0 + 2 * k, yb - 8 * k - 10, "4 m")
T(f, x0 + 10 * k + 8, yb - 2 * k + 6, "4 m", NAVY, 17, "start")
T(f, x0 + 2 * k, yb - 6 * k + 6, "A", RED, 18); T(f, x0 + 5 * k, yb - 2 * k + 6, "B", RED, 18)
T(f, 150, 310, "Split into rectangles", NAVY, 18)
# garden: rectangle 10 x 6 + semicircle on the 6 m end
x0, yb, k2 = 330, 230, 20
poly(f, [(x0, yb), (x0 + 10 * k2, yb), (x0 + 10 * k2, yb - 6 * k2), (x0, yb - 6 * k2)], GREEN, 0.15)
cx, cy, r = x0 + 10 * k2, yb - 3 * k2, 3 * k2
f.add('<path d="M%d,%d A%d,%d 0 0 1 %d,%d" fill="%s" fill-opacity="0.3" stroke="%s" stroke-width="3"/>' % (cx, cy - r, r, r, cx, cy + r, ORANGE, ORANGE))
line(f, (cx, cy - r), (cx, cy + r), ORANGE, 2, "6,5")
T(f, x0 + 5 * k2, yb + 24, "10 m"); T(f, x0 - 8, yb - 3 * k2 + 6, "6 m", NAVY, 17, "end")
T(f, 440, 310, "Rectangle + semicircle", NAVY, 18)
# segment
O = (800, 170); R = 120
A = (O[0] + R, O[1]); B = (O[0], O[1] - R)
f.add('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6,5"/>' % (O[0], O[1], R, GREY))
f.add('<path d="M%d,%d A%d,%d 0 0 0 %d,%d Z" fill="%s" fill-opacity="0.35" stroke="%s" stroke-width="3"/>' % (A[0], A[1], R, R, B[0], B[1], ORANGE, ORANGE))
poly(f, [O, A, B], BLUE, 0.2)
f.add('<path d="M%d,%d l14,0 l0,-14" fill="none" stroke="%s" stroke-width="2"/>' % (O[0], O[1] - 14, NAVY))
T(f, O[0] + R / 2, O[1] + 24, "6 cm"); T(f, O[0] - 10, O[1] - R / 2, "6 cm", NAVY, 17, "end")
T(f, O[0] + 80, O[1] - 86, "segment", ORANGE, 17, "start")
T(f, 800, 310, "Segment = sector − triangle", NAVY, 18)
f.save(os.path.join(OUT, "fig50-1-compound-2d.png"))

# 50.2 cylinder + cone, hemisphere, frustum
f = Fig(980, 360)
def cyl_cone(cx, base, r, hc, hk, ry):
    top = base - hc
    f.add('<path d="M%d,%d L%d,%d A%d,%d 0 0 0 %d,%d L%d,%d" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="3"/>' % (cx - r, top, cx - r, base, r, ry, cx + r, base, cx + r, top, BLUE, BLUE))
    f.add('<path d="M%d,%d A%d,%d 0 0 1 %d,%d" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6,5"/>' % (cx - r, base, r, ry, cx + r, base, BLUE))
    f.add('<path d="M%d,%d L%d,%d L%d,%d A%d,%d 0 0 1 %d,%d Z" fill="%s" fill-opacity="0.2" stroke="%s" stroke-width="3"/>' % (cx - r, top, cx, top - hk, cx + r, top, r, ry, cx - r, top, ORANGE, ORANGE))
    f.add('<path d="M%d,%d A%d,%d 0 0 0 %d,%d" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6,5"/>' % (cx - r, top, r, ry, cx + r, top, ORANGE))
cyl_cone(150, 260, 60, 150, 80, 16)
T(f, 150 + 70, 190, "10 cm", NAVY, 16, "start"); line(f, (150, 110), (150, 30), RED, 2, "6,5"); T(f, 158, 80, "4 cm", RED, 16, "start"); T(f, 150, 298, "r = 3 cm", NAVY, 16)
T(f, 150, 335, "Cylinder + cone", NAVY, 18)
# hemisphere
cx, cy, R = 490, 170, 110
f.add('<path d="M%d,%d A%d,%d 0 0 0 %d,%d" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="3"/>' % (cx - R, cy, R, R, cx + R, cy, GREEN, GREEN))
f.add('<ellipse cx="%d" cy="%d" rx="%d" ry="28" fill="%s" fill-opacity="0.3" stroke="%s" stroke-width="3"/>' % (cx, cy, R, GREEN, GREEN))
line(f, (cx, cy), (cx + R, cy), RED, 2.5); T(f, cx + R / 2, cy - 8, "r", RED, 18)
T(f, 490, 335, "Hemisphere: half a sphere", NAVY, 18)
# frustum
cx, top, bot = 790, 110, 270
big_r, small_r = 110, 40
f.add('<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="2" stroke-dasharray="6,5"/>' % (cx - small_r, top, cx, 40, GREY)); f.add('<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="2" stroke-dasharray="6,5"/>' % (cx + small_r, top, cx, 40, GREY))
f.add('<path d="M%d,%d L%d,%d A%d,%d 0 0 0 %d,%d L%d,%d" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="3"/>' % (cx - small_r, top, cx - big_r, bot, big_r, 22, cx + big_r, bot, cx + small_r, top, ORANGE, ORANGE))
f.add('<path d="M%d,%d A%d,%d 0 0 1 %d,%d" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6,5"/>' % (cx - big_r, bot, big_r, 22, cx + big_r, bot, ORANGE))
f.add('<ellipse cx="%d" cy="%d" rx="%d" ry="9" fill="%s" fill-opacity="0.3" stroke="%s" stroke-width="3"/>' % (cx, top, small_r, ORANGE, ORANGE))
T(f, cx + 24, 60, "removed cone", GREY, 15, "start")
T(f, 790, 335, "Frustum = big cone − small cone", NAVY, 18)
f.save(os.path.join(OUT, "fig50-2-compound-solids.png"))
print("ok")
