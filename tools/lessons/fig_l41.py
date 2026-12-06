"""Figures for Lesson 41 (Similarity). Run: python3 fig_l41.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(41))
def line(f, x1, y1, x2, y2, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def poly(f, pts, c=BLUE, op=0.12, w=3):
    f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % p for p in pts), c, op, c, w))
def mid(p, q, dx=0, dy=0): return ((p[0] + q[0]) / 2 + dx, (p[1] + q[1]) / 2 + dy)
def vlab(f, p, t, dx, dy, c=NAVY): f.text(p[0] + dx, p[1] + dy, t, 21, c)
def angle_mark(f, V, P, Q, r=28, c=ORANGE, n=1):
    a1 = math.atan2(P[1] - V[1], P[0] - V[0]); a2 = math.atan2(Q[1] - V[1], Q[0] - V[0])
    for i in range(n):
        rr = r + i * 7
        x1, y1 = V[0] + rr * math.cos(a1), V[1] + rr * math.sin(a1); x2, y2 = V[0] + rr * math.cos(a2), V[1] + rr * math.sin(a2)
        sweep = 1 if ((a2 - a1) % (2 * math.pi)) < math.pi else 0
        f.add('<path d="M%.1f,%.1f A%.1f,%.1f 0 0 %d %.1f,%.1f" fill="none" stroke="%s" stroke-width="2.5"/>' % (x1, y1, rr, rr, sweep, x2, y2, c))

# 41.1 similar triangles ABC (AB 6, BC 8) and DEF (x1.5)
f = Fig(860, 420)
k = 28
A = (60, 350); B = (60 + 6 * k, 350); C = (60 + 2 * k, 350 - 7 * k)
s = 1.5; o = (400, 0)
D = (o[0] + A[0] + 0, A[1]); E = (D[0] + 6 * k * s, D[1]); F = (D[0] + 2 * k * s, D[1] - 7 * k * s)
poly(f, [A, B, C], BLUE); poly(f, [D, E, F], ORANGE)
for T in [(A, B, C), (D, E, F)]:
    angle_mark(f, T[0], T[1], T[2], 26, GREEN, 1); angle_mark(f, T[1], T[2], T[0], 26, RED, 2)
vlab(f, A, "A", -16, 8); vlab(f, B, "B", 16, 8); vlab(f, C, "C", 0, -12)
vlab(f, D, "D", -16, 8); vlab(f, E, "E", 16, 8); vlab(f, F, "F", 0, -12)
f.text(*mid(A, B, 0, 30), "6 cm", 18, BLUE); f.text(*mid(B, C, 34, 0), "8 cm", 18, BLUE)
f.text(*mid(D, E, 0, 30), "9 cm", 18, ORANGE); f.text(*mid(E, F, 40, 0), "?", 22, ORANGE)
f.save(os.path.join(OUT, "fig41-1-similar-triangles.png"))

# 41.2 nested triangles: DE parallel to BC
f = Fig(820, 470)
A = (140, 60); B = (60, 420); C = (700, 420); t = 0.4
D = (A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1])); E = (A[0] + t * (C[0] - A[0]), A[1] + t * (C[1] - A[1]))
poly(f, [A, B, C], BLUE, 0.08); poly(f, [A, D, E], ORANGE, 0.2)
line(f, D[0], D[1], E[0], E[1], ORANGE, 3.5)
for P, Q in [(D, E), (B, C)]:
    mx, my = mid(P, Q); f.add('<path d="M%.1f,%.1f l-12,-7 M%.1f,%.1f l-12,7" stroke="%s" stroke-width="2.5" fill="none"/>' % (mx + 6, my, mx + 6, my, NAVY))
vlab(f, A, "A", 0, -14); vlab(f, B, "B", -14, 22); vlab(f, C, "C", 14, 22); vlab(f, D, "D", -20, 4); vlab(f, E, "E", 18, -2)
f.text(*mid(A, D, -26, 0), "4 cm", 17, ORANGE, "end"); f.text(*mid(D, B, -24, 0), "6 cm", 17, BLUE, "end")
f.text(*mid(D, E, 0, -12), "6 cm", 17, ORANGE); f.text(*mid(B, C, 0, 30), "BC = ?", 18, BLUE)
f.save(os.path.join(OUT, "fig41-2-nested.png"))

# 41.3 hourglass: AB parallel to DE, AE and BD cross at C
f = Fig(820, 480)
Cc = (380, 200); A = (Cc[0] - 4 * 40, Cc[1] - 110); B = (Cc[0] - 4 * 40 + 125, Cc[1] - 110 - 0)
A = (180, 70); B = (305, 70); s = 1.5
D = (Cc[0] + (Cc[0] - B[0]) * s, Cc[1] + (Cc[1] - B[1]) * s); E = (Cc[0] + (Cc[0] - A[0]) * s, Cc[1] + (Cc[1] - A[1]) * s)
poly(f, [A, B, Cc], BLUE); poly(f, [D, E, Cc], ORANGE)
angle_mark(f, Cc, A, B, 26, GREEN); angle_mark(f, Cc, E, D, 26, GREEN)
vlab(f, A, "A", -14, -8); vlab(f, B, "B", 14, -8); vlab(f, Cc, "C", 22, 6); vlab(f, D, "D", -16, 22); vlab(f, E, "E", 16, 22)
f.text(*mid(A, B, 0, -14), "5 cm", 17, BLUE); f.text(*mid(A, Cc, -20, 4), "4 cm", 17, BLUE, "end"); f.text(*mid(Cc, E, 22, 0), "6 cm", 17, ORANGE, "start")
f.text(*mid(D, E, 0, 30), "DE = ?", 18, ORANGE)
f.save(os.path.join(OUT, "fig41-3-hourglass.png"))

# 41.4 length, area and volume scale factors (cubes of side 1 and 2)
f = Fig(900, 380)
def cube(x, y, a, c):
    d = a * 0.45
    poly(f, [(x, y), (x + a, y), (x + a, y - a), (x, y - a)], c, 0.12)
    poly(f, [(x, y - a), (x + d, y - a - d), (x + a + d, y - a - d), (x + a, y - a)], c, 0.2)
    poly(f, [(x + a, y), (x + a + d, y - d), (x + a + d, y - a - d), (x + a, y - a)], c, 0.28)
cube(80, 300, 80, BLUE); cube(330, 300, 160, ORANGE)
f.text(140, 340, "side 1 cm", 17, BLUE); f.text(450, 340, "side 2 cm", 17, ORANGE)
rows = [("length", "× 2", "k"), ("area", "× 4", "k²"), ("volume", "× 8", "k³")]
for i, (a, b, c) in enumerate(rows):
    f.text(620, 150 + i * 50, a, 18, NAVY, "start"); f.text(870, 150 + i * 50, b + "  (" + c + ")", 18, RED, "end")
f.text(745, 110, "scale factor k = 2", 18, GREY)
f.save(os.path.join(OUT, "fig41-4-area-volume.png"))
print("figures written to", OUT)
