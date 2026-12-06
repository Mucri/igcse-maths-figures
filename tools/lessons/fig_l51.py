"""Figures for Lesson 51 (Pythagoras' Theorem). Run: python3 fig_l51.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(51))
os.makedirs(OUT, exist_ok=True)
def line(f, a, b, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (a[0], a[1], b[0], b[1], c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def poly(f, pts, c=BLUE, op=0.15, w=3):
    f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % p for p in pts), c, op, c, w))
def T(f, x, y, t, c=NAVY, s=17, a="middle"): f.text(x, y, t, s, c, a)
def rt(f, x, y, sx, sy): f.add('<path d="M%d,%d L%d,%d L%d,%d" fill="none" stroke="%s" stroke-width="2"/>' % (x + sx, y, x + sx, y + sy, x, y + sy, NAVY))

# 51.1 squares on the sides of a 3-4-5 triangle
f = Fig(900, 440); k = 30
C = (260, 300); A = (C[0], C[1] - 3 * k); B = (C[0] + 4 * k, C[1])   # right angle at C, CA = 3 up, CB = 4 right
poly(f, [A, B, C], NAVY, 0.08)
poly(f, [C, B, (B[0], B[1] + 4 * k), (C[0], C[1] + 4 * k)], BLUE, 0.2)   # square on CB (4)
poly(f, [C, A, (A[0] - 3 * k, A[1]), (C[0] - 3 * k, C[1])], GREEN, 0.2)   # square on CA (3)
dx, dy = B[0] - A[0], B[1] - A[1]   # outward normal for AB
nx, ny = dy, -dx
poly(f, [A, B, (B[0] + nx, B[1] + ny), (A[0] + nx, A[1] + ny)], ORANGE, 0.2)
rt(f, C[0], C[1], 14, -14)
T(f, C[0] + 2 * k, C[1] + 2 * k + 6, "4² = 16", BLUE, 20); T(f, C[0] - 1.5 * k, C[1] - 1.5 * k + 6, "3² = 9", GREEN, 18)
T(f, (A[0] + B[0] + nx) / 2 + 0, (A[1] + B[1] + ny) / 2 + 6, "5² = 25", ORANGE, 20)

T(f, 640, 170, "9 + 16 = 25", NAVY, 24, "start")
T(f, 640, 215, "a² + b² = c²", NAVY, 24, "start")
T(f, 640, 260, "c is the hypotenuse,", GREY, 18, "start"); T(f, 640, 286, "opposite the right angle", GREY, 18, "start")
f.save(os.path.join(OUT, "fig51-1-squares.png"))

# 51.2 ladder and ship
f = Fig(900, 340)
W = (120, 40); G = (120, 260); F = (240, 260)
line(f, (60, 260), (330, 260), GREY, 3); line(f, W, G, GREY, 8)
line(f, (F[0], F[1]), (W[0] + 4, 100), ORANGE, 5); rt(f, G[0], G[1], 14, -14)
T(f, (F[0] + G[0]) / 2, 288, "3 m", NAVY, 17); T(f, 180, 150, "5 m", ORANGE, 18, "start"); T(f, 108, 175, "h", RED, 20, "end")
T(f, 190, 325, "Ladder against a wall", NAVY, 18)
S = (520, 260); E = (520 + 12 * 22, 260); Nn = (E[0], 260 - 5 * 22)
line(f, S, E, BLUE, 4); line(f, E, Nn, BLUE, 4); line(f, S, Nn, RED, 3, "9,6"); rt(f, E[0], E[1], -14, -14)
T(f, (S[0] + E[0]) / 2, 288, "12 km east", BLUE, 17); T(f, E[0] + 10, 210, "5 km north", BLUE, 17, "start"); T(f, 640, 175, "d", RED, 20)
f.add('<circle cx="%d" cy="%d" r="6" fill="%s"/>' % (S[0], S[1], NAVY)); T(f, S[0], S[1] + 28, "start", NAVY, 15)
T(f, 660, 325, "Ship journey", NAVY, 18)
f.save(os.path.join(OUT, "fig51-2-problems.png"))
print("ok")
