"""Figures for Lesson 57 (Transformations). Run: python3 fig_l57.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(57))
os.makedirs(OUT, exist_ok=True)
def tri(a, pts, c, lab=None, op=0.25, dash=None):
    a.f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="3"%s/>' % (" ".join("%.1f,%.1f" % (a.X(x), a.Y(y)) for x, y in pts), c, op, c, (' stroke-dasharray="%s"' % dash) if dash else ""))
    if lab:
        cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
        a.label(cx, cy, lab, 0, 6, c, 18)
def panel(f, box, r=6):
    a = Axes(f, box, (-r, r), (-r, r)); a.grid(range(-r, r + 1), range(-r, r + 1))
    a.axes([t for t in range(-r + 1, r) if t % 2 == 0 and t], [t for t in range(-r + 1, r) if t % 2 == 0 and t], "x", "y", 13)
    return a
T = [(1, 1), (4, 1), (1, 3)]

# 57.1 reflections
f = Fig(940, 470)
a = panel(f, (50, 50, 380, 380)); tri(a, T, BLUE, "T")
tri(a, [(-2 - x, y) for x, y in T], ORANGE, "A"); a.line(-1, -6, -1, 6, RED, 2.5, "8,6"); a.label(-1, 6, "x = −1", 0, -6, RED, 15)
P = [(2, -4), (5, -4), (5, -2)]
b = panel(f, (520, 50, 380, 380)); tri(b, P, BLUE, "P")
tri(b, [(y, x) for x, y in P], GREEN, "B"); b.line(-6, -6, 6, 6, RED, 2.5, "8,6"); b.label(5.6, 5.6, "y = x", -10, -10, RED, 15, "end")
f.save(os.path.join(OUT, "fig57-1-reflections.png"))

# 57.2 rotations about the origin
f = Fig(940, 470)
a = panel(f, (50, 50, 380, 380)); tri(a, T, BLUE, "T")
tri(a, [(y, -x) for x, y in T], ORANGE, "C"); tri(a, [(-x, -y) for x, y in T], GREEN, "D"); a.dot(0, 0, RED, 6)
f.text(700, 160, "C: 90° clockwise about (0, 0)", 18, ORANGE, "middle")
f.text(700, 200, "(x, y) → (y, −x)", 17, GREY, "middle")
f.text(700, 270, "D: 180° about (0, 0)", 18, GREEN, "middle")
f.text(700, 310, "(x, y) → (−x, −y)", 17, GREY, "middle")
f.save(os.path.join(OUT, "fig57-2-rotations.png"))

# 57.3 enlargements
f = Fig(940, 470)
S = [(1, 1), (3, 1), (1, 2)]
a = panel(f, (50, 50, 380, 380), 7)
for x, y in S: a.line(0, 0, 2 * x, 2 * y, GREY, 1.8, "6,5")
tri(a, S, BLUE, None); tri(a, [(2 * x, 2 * y) for x, y in S], ORANGE, "E"); a.dot(0, 0, RED, 6); a.label(1.5, 1.2, "S", 0, 0, BLUE, 16)
a.label(0, -7, "scale factor 2, centre (0, 0)", 0, -10, NAVY, 15)
S2 = [(2, 2), (4, 2), (2, 4)]
b = panel(f, (520, 50, 380, 380), 7)
for x, y in S2: b.line(x, y, -x / 2, -y / 2, GREY, 1.8, "6,5")
tri(b, S2, BLUE, "S₂"); tri(b, [(-x / 2, -y / 2) for x, y in S2], GREEN, None); b.dot(0, 0, RED, 6); b.label(-1.6, -2.4, "F", 0, 0, GREEN, 16)
b.label(0, -7, "scale factor −½, centre (0, 0)", 0, -10, NAVY, 15)
f.save(os.path.join(OUT, "fig57-3-enlargements.png"))

# 57.4 translation
f = Fig(940, 470)
a = panel(f, (50, 50, 380, 380)); tri(a, T, BLUE, "T"); tri(a, [(x - 5, y + 2) for x, y in T], GREEN, "G")
a.arrow(1, 1, -4, 3, RED, 2.5)
f.text(700, 150, "Translation by the vector", 18, NAVY, "middle")
f.add('<path d="M688,175 Q672,210 688,245" fill="none" stroke="%s" stroke-width="2.5"/>' % NAVY)
f.add('<path d="M722,175 Q738,210 722,245" fill="none" stroke="%s" stroke-width="2.5"/>' % NAVY)
f.text(705, 202, "−5", 20, RED, "middle"); f.text(705, 234, "2", 20, RED, "middle")
f.text(700, 285, "5 left, 2 up", 16, GREY, "middle")
f.text(700, 335, "Every point moves the same way", 17, NAVY, "middle")
f.save(os.path.join(OUT, "fig57-4-translation.png"))
print("ok")
