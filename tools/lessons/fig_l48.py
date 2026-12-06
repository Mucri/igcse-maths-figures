"""Figures for Lesson 48 (Circles, Arcs and Sectors). Run: python3 fig_l48.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(48))
os.makedirs(OUT, exist_ok=True)
def line(f, a, b, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (a[0], a[1], b[0], b[1], c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def pt(O, a, r): a = math.radians(a); return (O[0] + r * math.cos(a), O[1] - r * math.sin(a))
def sector(f, O, a1, a2, r, c, op=0.3, w=3):
    P, Q = pt(O, a1, r), pt(O, a2, r); large = 1 if (a2 - a1) % 360 > 180 else 0
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f A%d,%d 0 %d 0 %.1f,%.1f Z" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s"/>' % (O[0], O[1], P[0], P[1], r, r, large, Q[0], Q[1], c, op, c, w))
def arc(f, O, a1, a2, r, c, w=6):
    P, Q = pt(O, a1, r), pt(O, a2, r); large = 1 if (a2 - a1) % 360 > 180 else 0
    f.add('<path d="M%.1f,%.1f A%d,%d 0 %d 0 %.1f,%.1f" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (P[0], P[1], r, r, large, Q[0], Q[1], c, w))

# 48.1 circle: radius, diameter, circumference
f = Fig(900, 360); R = 130
O = (230, 170)
f.add('<circle cx="%d" cy="%d" r="%d" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="5"/>' % (O[0], O[1], R, BLUE, GREEN))
line(f, pt(O, 180, R), pt(O, 0, R), ORANGE, 3); f.add('<circle cx="%d" cy="%d" r="5" fill="%s"/>' % (O[0], O[1], NAVY))
line(f, O, pt(O, 60, R), RED, 3)
f.text(O[0], O[1] + 30, "diameter d", 17, ORANGE); f.text(*pt(O, 60, R / 2 + 4), "", 1)
x, y = pt(O, 60, R * 0.5); f.text(x + 18, y + 4, "r", 20, RED)
x, y = pt(O, 310, R + 30); f.text(x + 20, y + 10, "circumference", 17, GREEN, "start")
f.text(O[0], 335, "d = 2r", 18)
f.text(560, 120, "Circumference  C = 2πr = πd", 21, NAVY, "start")
f.text(560, 175, "Area  A = πr²", 21, NAVY, "start")
f.text(560, 235, "π ≈ 3.142 (use the π key)", 17, GREY, "start")
f.save(os.path.join(OUT, "fig48-1-circle.png"))

# 48.2 minor and major sector and arcs
f = Fig(900, 360); R = 130
O = (230, 175)
sector(f, O, 30, 90, R, ORANGE, 0.35); sector(f, O, 90, 390, R, BLUE, 0.12)
arc(f, O, 30, 90, R, RED, 6)
x, y = pt(O, 60, 42); f.text(x, y + 6, "θ", 20, NAVY)
x, y = pt(O, 60, R + 26); f.text(x + 6, y, "minor arc", 17, RED, "start")
x, y = pt(O, 60, R * 0.7); f.text(x + 4, y + 4, "", 1)
f.text(O[0] - 20, O[1] + 60, "major sector", 18, BLUE)
x, y = pt(O, 15, R + 14); f.text(x, y, "minor sector", 16, ORANGE, "start")
f.text(560, 120, "Arc length = (θ ÷ 360) × 2πr", 21, NAVY, "start")
f.text(560, 175, "Sector area = (θ ÷ 360) × πr²", 21, NAVY, "start")
f.text(560, 235, "Major sector: use 360° − θ", 17, GREY, "start")
f.save(os.path.join(OUT, "fig48-2-sector.png"))
print("ok")
