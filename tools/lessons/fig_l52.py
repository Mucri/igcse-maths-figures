"""Figures for Lesson 52 (Right-angled Triangles). Run: python3 fig_l52.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(52))
os.makedirs(OUT, exist_ok=True)
def line(f, a, b, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (a[0], a[1], b[0], b[1], c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def T(f, x, y, t, c=NAVY, s=17, a="middle"): f.text(x, y, t, s, c, a)
def rt(f, x, y, sx, sy): f.add('<path d="M%d,%d L%d,%d L%d,%d" fill="none" stroke="%s" stroke-width="2"/>' % (x + sx, y, x + sx, y + sy, x, y + sy, NAVY))
def arcm(f, V, a1, a2, r, c=ORANGE):
    P = (V[0] + r * math.cos(math.radians(a1)), V[1] - r * math.sin(math.radians(a1))); Q = (V[0] + r * math.cos(math.radians(a2)), V[1] - r * math.sin(math.radians(a2)))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f Z" fill="%s" fill-opacity="0.3" stroke="%s" stroke-width="2.5"/>' % (V[0], V[1], P[0], P[1], r, r, Q[0], Q[1], c, c))

# 52.1 opposite, adjacent, hypotenuse
f = Fig(900, 360)
A = (90, 290); B = (470, 290); C = (470, 70)   # angle theta at A, right angle at B
f.add('<polygon points="%d,%d %d,%d %d,%d" fill="%s" fill-opacity="0.1" stroke="none"/>' % (A + B + C) % () if False else '<polygon points="%d,%d %d,%d %d,%d" fill="%s" fill-opacity="0.1" stroke="none"/>' % (A[0], A[1], B[0], B[1], C[0], C[1], BLUE))
line(f, A, B, GREEN, 4); line(f, B, C, ORANGE, 4); line(f, A, C, RED, 4); rt(f, B[0], B[1], -16, -16)
ang = math.degrees(math.atan2(B[1] - C[1], C[0] - A[0]))
arcm(f, A, 0, ang, 50); T(f, A[0] + 70, A[1] - 14, "θ", NAVY, 20)
T(f, (A[0] + B[0]) / 2, B[1] + 30, "adjacent (A)", GREEN, 18); T(f, B[0] + 14, (B[1] + C[1]) / 2 + 6, "opposite (O)", ORANGE, 18, "start")
T(f, (A[0] + C[0]) / 2 - 30, (A[1] + C[1]) / 2 - 12, "hypotenuse (H)", RED, 18, "end")
T(f, 700, 140, "sin θ = O ÷ H", NAVY, 21); T(f, 700, 185, "cos θ = A ÷ H", NAVY, 21); T(f, 700, 230, "tan θ = O ÷ A", NAVY, 21)
T(f, 700, 275, "SOH CAH TOA", GREY, 18)
f.save(os.path.join(OUT, "fig52-1-sides.png"))

# 52.2 elevation and depression
f = Fig(900, 340)
G = (60, 270); Bt = (360, 270); Tp = (360, 90)
line(f, (40, 270), (420, 270), GREY, 3); line(f, G, Bt, NAVY, 2, "8,6"); line(f, Bt, Tp, GREEN, 7); line(f, G, Tp, ORANGE, 3)
f.add('<circle cx="%d" cy="%d" r="30" fill="%s" fill-opacity="0.6"/>' % (Tp[0], Tp[1] - 10, GREEN))
arcm(f, G, 0, math.degrees(math.atan2(180, 300)), 60); T(f, G[0] + 90, G[1] - 12, "elevation", ORANGE, 16, "start")
T(f, 210, 300, "horizontal", GREY, 15); rt(f, Bt[0], Bt[1], -14, -14)
T(f, 210, 330, "Elevation: look UP from the horizontal", NAVY, 16)
# cliff and boat
Ct = (520, 90); Cb = (520, 270); Bo = (830, 270)
f.add('<rect x="480" y="90" width="40" height="180" fill="%s" fill-opacity="0.4"/>' % GREY)
line(f, (480, 270), (880, 270), BLUE, 3); line(f, Ct, (860, 90), NAVY, 2, "8,6"); line(f, Ct, Bo, ORANGE, 3)
f.add('<path d="M%d,%d l40,0 l-8,10 l-24,0 z" fill="%s"/>' % (Bo[0] - 20, Bo[1] - 12, NAVY))
arcm(f, Ct, -math.degrees(math.atan2(180, 310)), 0, 70); T(f, Ct[0] + 85, Ct[1] + 32, "depression", ORANGE, 16, "start")
T(f, 690, 80, "horizontal", GREY, 15)
T(f, 690, 330, "Depression: look DOWN from the horizontal", NAVY, 16)
f.save(os.path.join(OUT, "fig52-2-elevation-depression.png"))

# 52.3 ship bearing and shortest distance
f = Fig(900, 340)
S = (120, 270); k = 22; E = (S[0] + 10 * k, 270); Nn = (E[0], 270 - 8 * k)
line(f, (S[0], 280), (S[0], 50), GREY, 2); T(f, S[0], 42, "N", NAVY, 18)
line(f, S, E, BLUE, 4); line(f, E, Nn, BLUE, 4); line(f, S, Nn, RED, 3, "9,6"); rt(f, E[0], E[1], -14, -14)
f.add('<path d="M%d,%d A60,60 0 0 1 %.1f,%.1f" fill="none" stroke="%s" stroke-width="2.5"/>' % (S[0], S[1] - 60, S[0] + 60 * math.sin(math.radians(51.3)), S[1] - 60 * math.cos(math.radians(51.3)), ORANGE))
T(f, S[0] + 30, S[1] - 72, "bearing", ORANGE, 15, "start")
T(f, (S[0] + E[0]) / 2, 298, "10 km", BLUE, 17); T(f, E[0] + 10, 190, "8 km", BLUE, 17, "start")
T(f, 230, 330, "East 10 km, then north 8 km", NAVY, 17)
# point and line: perpendicular is shortest
P = (640, 90); Fp = (640, 260)
line(f, (480, 260), (860, 260), NAVY, 3)
for x in (520, 780): line(f, P, (x, 260), GREY, 2, "6,5")
line(f, P, Fp, RED, 3.5); rt(f, Fp[0], Fp[1], 14, -14); f.add('<circle cx="%d" cy="%d" r="6" fill="%s"/>' % (P[0], P[1], NAVY))
T(f, P[0], P[1] - 14, "P", NAVY, 18); T(f, Fp[0] - 10, 180, "shortest", RED, 16, "end")
T(f, 670, 330, "Perpendicular = shortest distance to a line", NAVY, 17)
f.save(os.path.join(OUT, "fig52-3-bearing-shortest.png"))
print("ok")
