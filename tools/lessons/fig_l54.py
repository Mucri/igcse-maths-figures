"""Figures for Lesson 54 (Trigonometric Functions). Run: python3 fig_l54.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(54))
os.makedirs(OUT, exist_ok=True)
d = math.radians
xt = [0, 90, 180, 270, 360]
def deg(t): return "%d°" % t

# 54.1 sin and cos
f = Fig(940, 330)
for i, (fn, name, col) in enumerate([(lambda x: math.sin(d(x)), "y = sin x", BLUE), (lambda x: math.cos(d(x)), "y = cos x", ORANGE)]):
    a = Axes(f, (60 + i * 460, 70, 360, 200), (0, 360), (-1.2, 1.2))
    a.grid([45 * k for k in range(9)], [-1, -0.5, 0.5, 1])
    a.axes(xt[1:], [-1, 1], "x", "y", 15, origin=False, xfmt=deg)
    a.func(fn, col, 3.5)
    a.label(180, 1.2, name, 0, -26, col, 19)
f.save(os.path.join(OUT, "fig54-1-sin-cos.png"))

# 54.2 tan
f = Fig(940, 380)
a = Axes(f, (230, 50, 460, 280), (0, 360), (-4, 4))
a.grid([45 * k for k in range(9)], [-3, -2, -1, 1, 2, 3])
a.axes(xt[1:], [-3, -1, 1, 3], "x", "y", 15, origin=False, xfmt=deg)
for x0 in (90, 270): a.line(x0, -4, x0, 4, RED, 2, "8,6")
for lo, hi in ((0, 89.5), (90.5, 269.5), (270.5, 360)):
    a.func(lambda x: math.tan(d(x)), GREEN, 3.5, xr=(lo, hi))
a.label(90, 4, "x = 90°", 0, -8, RED, 15); a.label(270, 4, "x = 270°", 0, -8, RED, 15)
a.dot(45, 1, NAVY, 5); a.label(45, 1, "(45°, 1)", -10, -12, NAVY, 14, "end")
f.text(800, 190, "y = tan x", 20, GREEN, "middle")
f.text(800, 220, "repeats every 180°", 15, GREY, "middle")
f.save(os.path.join(OUT, "fig54-2-tan.png"))

# 54.3 solving equations
f = Fig(940, 330)
a = Axes(f, (60, 70, 360, 200), (0, 360), (-1.2, 1.2))
a.grid([30 * k for k in range(13)], [-1, -0.5, 0.5, 1]); a.axes(xt[1:], [-1, 1], "x", "y", 15, origin=False, xfmt=deg)
a.func(lambda x: math.sin(d(x)), BLUE, 3.5); v = math.sqrt(3) / 2
a.line(0, v, 360, v, RED, 2.5, "8,6")
for x0 in (60, 120): a.line(x0, v, x0, 0, GREY, 2, "5,5"); a.dot(x0, v, RED, 6); a.label(x0, 0, "%d°" % x0, 0, 22, RED, 14)
a.label(180, 1.2, "sin x = √3/2", 0, -26, BLUE, 19)
b = Axes(f, (520, 70, 360, 200), (0, 360), (-1.2, 1.2))
b.grid([30 * k for k in range(13)], [-1, -0.5, 0.5, 1]); b.axes(xt[1:], [-1, 1], "x", "y", 15, origin=False, xfmt=deg)
b.func(lambda x: math.cos(d(x)), ORANGE, 3.5)
b.line(0, -0.5, 360, -0.5, RED, 2.5, "8,6")
for x0 in (120, 240): b.line(x0, -0.5, x0, 0, GREY, 2, "5,5"); b.dot(x0, -0.5, RED, 6); b.label(x0, 0, "%d°" % x0, 0, -12, RED, 14)
b.label(180, 1.2, "cos x = −1/2", 0, -26, ORANGE, 19)
f.save(os.path.join(OUT, "fig54-3-solving.png"))
print("ok")
