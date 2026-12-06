"""Figures for Lesson 30 (Functions). Run: python3 fig_l30.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, legend, rich, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(30))

def oval(f, cx, cy, rx, ry, title):
    f.add('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#F8FAFC" stroke="%s" stroke-width="2.5"/>' % (cx, cy, rx, ry, NAVY))
    f.text(cx, cy - ry - 16, title, 20, NAVY)

def arrow(f, x1, y1, x2, y2, color=ORANGE):
    import math
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.5"/>' % (x1, y1, x2, y2, color))
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 13 * math.cos(a - 0.4), y2 - 13 * math.sin(a - 0.4)); p2 = (x2 - 13 * math.cos(a + 0.4), y2 - 13 * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], color))

# Figure 30.1: mapping diagrams. Left: f(x) = 2x + 1 (a function). Right: x -> +-sqrt(x) (one-to-many, not a function)
f = Fig(900, 460)
f.text(225, 40, "f(x) = 2x + 1: a function", 21, GREEN)
f.text(675, 40, "x → ±√x: not a function", 21, RED)
ins = [-1, 0, 1, 2]
oval(f, 110, 250, 60, 140, "domain"); oval(f, 340, 250, 60, 140, "range")
for k, v in enumerate(ins):
    y = 160 + k * 60
    f.text(110, y + 7, ("%g" % v).replace("-", "−"), 22, NAVY)
    f.text(340, y + 7, ("%g" % (2 * v + 1)).replace("-", "−"), 22, NAVY)
    arrow(f, 135, y, 312, y)
oval(f, 560, 250, 60, 140, "inputs"); oval(f, 790, 250, 60, 140, "outputs")
ins2 = [1, 4, 9]; outs2 = [-3, -2, -1, 1, 2, 3]
for k, v in enumerate(ins2):
    f.text(560, 180 + k * 70 + 7, str(v), 22, NAVY)
for k, v in enumerate(outs2):
    f.text(790, 145 + k * 42 + 7, ("%g" % v).replace("-", "−"), 22, NAVY)
pos = {v: 145 + k * 42 for k, v in enumerate(outs2)}
for k, v in enumerate(ins2):
    y = 180 + k * 70; r = int(v ** 0.5)
    arrow(f, 585, y, 768, pos[r], RED); arrow(f, 585, y, 768, pos[-r], RED)
f.save(os.path.join(OUT, "fig30-1-mapping-diagrams.png"))

# Figure 30.2: g(x) = x^2 - 4, domain all real numbers, range g(x) >= -4
f = Fig(900, 520)
ax = Axes(f, (150, 80, 600, 380), (-4, 4), (-5.5, 8))
ax.grid(range(-4, 5), range(-5, 9))
ax.axes([-3, -2, -1, 1, 2, 3], [-2, 2, 4, 6, 8], "x", "y")
ax.func(lambda x: x * x - 4, BLUE)
ax.line(-4, -4, 4, -4, RED, 2.5, "8 6")
ax.dot(0, -4, RED, 7)
ax.label(0.3, -4, "(0, −4)", dx=8, dy=28, color=RED, anchor="start")
ax.label(-3.9, -4, "range: g(x) ≥ −4", dy=-12, color=RED, anchor="start")
rich(f, 450, 36, [("g(x) = x", False), ("2", True), (" − 4", False)], 22, BLUE, "middle")
f.save(os.path.join(OUT, "fig30-2-range.png"))

# Figure 30.3: f(x) = 3x - 2 and its inverse (x + 2)/3 are reflections in y = x
f = Fig(900, 620)
ax = Axes(f, (190, 100, 480, 480), (-4, 6), (-4, 6))
ax.grid(range(-4, 7), range(-4, 7))
ax.axes([-4, -2, 2, 4, 6], [-4, -2, 2, 4, 6])
ax.func(lambda x: x, GREY, 2.5, "8 6", xr=(-4, 6))
ax.func(lambda x: 3 * x - 2, BLUE, xr=(-0.67, 2.67))
ax.func(lambda x: (x + 2) / 3, ORANGE, xr=(-4, 6))
ax.dot(2, 4, BLUE, 6); ax.dot(4, 2, ORANGE, 6)
ax.label(2, 4, "(2, 4)", dx=-12, dy=4, color=BLUE, anchor="end")
ax.label(4, 2, "(4, 2)", dx=8, dy=26, color=ORANGE, anchor="start")
ax.line(2, 4, 4, 2, GREEN, 2, "4 4")
ax.label(5.2, 5.2, "y = x", dx=-8, dy=-12, color=GREY, anchor="end")
legend(f, 160, 40, [(BLUE, "f(x) = 3x − 2", None), (ORANGE, "f⁻¹(x) = (x + 2)/3", None)], size=20, maxw=640)
f.save(os.path.join(OUT, "fig30-3-inverse.png"))
print("figures written to", OUT)
