"""Figures for Lesson 29 (Differentiation). Run: python3 fig_l29.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, legend, rich, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(29))

# Figure 29.1: y = x^2 with the tangent at P(2, 4); the tangent y = 4x - 4 passes through (1, 0) and (3, 8)
f = Fig(900, 560)
ax = Axes(f, (150, 90, 600, 400), (-2.5, 4), (-1, 10))
ax.grid([v * 0.5 for v in range(-5, 9)], range(-1, 11))
ax.axes([-2, -1, 1, 2, 3], range(2, 11, 2))
ax.func(lambda x: x * x, BLUE)
ax.func(lambda x: 4 * x - 4, ORANGE, xr=(0.25, 3.5))
ax.line(1, 0, 3, 0, GREEN, 3, "8 5"); ax.line(3, 0, 3, 8, GREEN, 3, "8 5")
ax.label(2, 0, "across 2", dy=-12, color=GREEN)
ax.label(3, 4, "up 8", dx=12, color=GREEN, anchor="start")
ax.dot(1, 0, NAVY, 6); ax.dot(3, 8, NAVY, 6)
ax.label(1, 0, "(1, 0)", dx=-12, dy=-12, anchor="end")
ax.label(3, 8, "(3, 8)", dx=-14, dy=4, anchor="end")
ax.dot(2, 4, RED, 8)
ax.label(2, 4, "P(2, 4)", dx=-16, dy=0, color=RED, anchor="end")
rich(f, 450, 40, [("y = x", False), ("2", True), ("   tangent at P: gradient = 8 ÷ 2 = 4", False)], 20, NAVY, "middle")
f.save(os.path.join(OUT, "fig29-1-tangent.png"))

# Figure 29.2: y = x^3 - 3x^2 with its turning points (0, 0) maximum and (2, -4) minimum
f = Fig(900, 560)
ax = Axes(f, (150, 90, 600, 400), (-1.5, 3.6), (-6, 3))
ax.grid([v * 0.5 for v in range(-3, 8)], range(-6, 4))
ax.axes([-1, 1, 2, 3], [-6, -4, -2, 2])
ax.func(lambda x: x ** 3 - 3 * x ** 2, BLUE)
ax.line(-0.7, 0, 0.7, 0, ORANGE, 4); ax.line(1.3, -4, 2.7, -4, ORANGE, 4)
ax.dot(0, 0, RED, 8); ax.dot(2, -4, RED, 8)
ax.label(0, 0, "maximum (0, 0)", dx=14, dy=-18, color=RED, anchor="start")
ax.label(2, -4, "minimum (2, −4)", dy=34, color=RED)
ax.label(-0.9, -2.2, "gradient +", color=GREEN, anchor="middle")
ax.label(1.0, -0.9, "gradient −", color=RED, anchor="start", dx=10)
ax.label(3.12, -2.2, "gradient +", color=GREEN, anchor="start")
rich(f, 450, 40, [("y = x", False), ("3", True), (" − 3x", False), ("2", True), ("    dy/dx = 0 at both turning points", False)], 20, NAVY, "middle")
f.save(os.path.join(OUT, "fig29-2-turning-points.png"))

# Figure 29.3: gradient either side of a maximum and a minimum
f = Fig(900, 420)
for k, (sgn, title) in enumerate([(-1, "Maximum: + then 0 then −"), (1, "Minimum: − then 0 then +")]):
    ax = Axes(f, (60 + k * 440, 90, 340, 260), (-2, 2), (-2.6, 2.6))
    ax.func(lambda x: sgn * (x * x - 1.2) * 1.0 if True else 0, BLUE, xr=(-1.9, 1.9))
    yv = -1.2 * sgn
    for x0 in (-1.2, 0, 1.2):
        y0 = sgn * (x0 * x0 - 1.2); m = sgn * 2 * x0; d = 0.45
        ax.line(x0 - d, y0 - m * d, x0 + d, y0 + m * d, ORANGE, 4)
        ax.dot(x0, y0, RED if x0 == 0 else NAVY, 6)
        lab = "0" if x0 == 0 else ("+" if m > 0 else "−")
        col = NAVY if x0 == 0 else (GREEN if m > 0 else RED)
        ax.label(x0, y0, lab, dy=(-22 if sgn < 0 else 40), color=col, size=26)
    f.text(60 + k * 440 + 170, 50, title, 21, NAVY)
f.save(os.path.join(OUT, "fig29-3-max-min-gradients.png"))
print("figures written to", OUT)
