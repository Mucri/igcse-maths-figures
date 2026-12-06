"""Figures for Lesson 47 (Area and Perimeter). Run: python3 fig_l47.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(47))
os.makedirs(OUT, exist_ok=True)
def line(f, a, b, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (a[0], a[1], b[0], b[1], c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def poly(f, pts, c=BLUE, op=0.15, w=3):
    f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % p for p in pts), c, op, c, w))
def rt(f, x, y, sx=14, sy=-14): f.add('<path d="M%d,%d L%d,%d L%d,%d" fill="none" stroke="%s" stroke-width="2"/>' % (x + sx, y, x + sx, y + sy, x, y + sy, NAVY))

# 47.1 four shapes, k = 20 px per cm
f = Fig(990, 290); k = 20
# rectangle 8 x 5
x0, yb = 20, 190; poly(f, [(x0, yb), (x0 + 8 * k, yb), (x0 + 8 * k, yb - 5 * k), (x0, yb - 5 * k)], BLUE)
f.text(x0 + 4 * k, yb + 26, "l = 8 cm", 17); f.text(x0 + 8 * k + 8, yb - 2.5 * k + 6, "w = 5 cm", 17, NAVY, "start")
f.text(x0 + 4 * k, 262, "Rectangle: A = l × w", 18)
# triangle base 6 height 4 (apex offset)
x0 = 300; A = (x0, yb); B = (x0 + 6 * k * 1.3, yb); C = (x0 + 2 * k * 1.3, yb - 4 * k * 1.3); s = 1.3
poly(f, [A, B, C], ORANGE); line(f, C, (C[0], yb), RED, 2.5, "8,6"); rt(f, C[0], yb)
f.text((A[0] + B[0]) / 2, yb + 26, "b = 6 cm", 17); f.text(C[0] + 8, yb - 2 * k * s + 16, "h = 4 cm", 17, RED, "start")
f.text((A[0] + B[0]) / 2, 262, "Triangle: A = ½ × b × h", 18)
# parallelogram base 10 height 7 scaled 0.9
x0 = 545; s = 0.9; P = [(x0, yb), (x0 + 10 * k * s * 0.8, yb), (x0 + 10 * k * s * 0.8 + 3 * k * s, yb - 7 * k * s), (x0 + 3 * k * s, yb - 7 * k * s)]
poly(f, P, GREEN); line(f, P[3], (P[3][0], yb), RED, 2.5, "8,6"); rt(f, P[3][0], yb)
f.text((P[0][0] + P[1][0]) / 2, yb + 26, "b", 18); f.text(P[3][0] + 8, yb - 3.5 * k * s + 6, "h", 18, RED, "start")
f.text((P[0][0] + P[2][0]) / 2, 262, "Parallelogram: A = b × h", 18)
# trapezium a top, b bottom
x0 = 770; T = [(x0, yb), (x0 + 180, yb), (x0 + 130, yb - 100), (x0 + 40, yb - 100)]
poly(f, T, BLUE); line(f, T[3], (T[3][0], yb), RED, 2.5, "8,6"); rt(f, T[3][0], yb)
f.text(x0 + 85, yb - 110, "a", 18); f.text(x0 + 90, yb + 26, "b", 18); f.text(T[3][0] + 8, yb - 44, "h", 18, RED, "start")
f.text(x0 + 90, 262, "Trapezium: A = ½(a + b)h", 18)
f.save(os.path.join(OUT, "fig47-1-four-shapes.png"))

# 47.2 why the formulas work: parallelogram -> rectangle; trapezium = two triangles
f = Fig(940, 330)
x0, yb = 40, 230; d = 70; w = 200; h = 140
poly(f, [(x0, yb), (x0 + w, yb), (x0 + w + d, yb - h), (x0 + d, yb - h)], GREEN, 0.15)
poly(f, [(x0, yb), (x0 + d, yb), (x0 + d, yb - h)], ORANGE, 0.45, 2)
poly(f, [(x0 + w, yb), (x0 + w + d, yb), (x0 + w + d, yb - h)], ORANGE, 0.15, 2)
f.add('<path d="M%d,%d Q%d,%d %d,%d" fill="none" stroke="%s" stroke-width="2.5" stroke-dasharray="6,5"/>' % (x0 + 30, yb + 10, x0 + 130, yb + 60, x0 + w + 40, yb + 12, ORANGE))
f.text(x0 + (w + d) / 2, 300, "Move the triangle: a rectangle, b by h", 18)
x0 = 520; T = [(x0, yb), (x0 + 300, yb), (x0 + 210, yb - h), (x0 + 60, yb - h)]
poly(f, [T[0], T[1], T[3]], BLUE, 0.2); poly(f, [T[1], T[2], T[3]], ORANGE, 0.25)
f.text(x0 + 135, yb - h - 12, "a", 18); f.text(x0 + 150, yb + 26, "b", 18)
f.text(x0 + 150, 300, "Two triangles: ½ah + ½bh = ½(a + b)h", 18)
f.save(os.path.join(OUT, "fig47-2-why-formulas.png"))
print("ok")
