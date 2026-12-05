"""Figures for Lesson 16 (Exponential Growth and Decay). Run: python3 fig_l16.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, legend, rich, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(16))

# Figure 16.1: linear growth (+20 each period) and exponential growth (x 1.2 each period) from 100
f = Fig(900, 500)
ax = Axes(f, (110, 110, 620, 320), (0, 10.6), (0, 680))
ax.grid(range(0, 11), range(0, 601, 100))
ax.axes(range(0, 11), range(0, 601, 100), "periods", "amount", origin=False)
ns = list(range(11))
lin = [100 + 20 * n for n in ns]; exp = [100 * 1.2 ** n for n in ns]
ax.func(lambda x: 100 * 1.2 ** x, ORANGE, xr=(0, 10))
ax.curve(ns, lin, BLUE)
for n in ns:
    ax.dot(n, lin[n], BLUE, 5); ax.dot(n, exp[n], ORANGE, 5)
ax.label(10, exp[10], "619.17", dx=14, dy=6, color=ORANGE, anchor="start")
ax.label(10, lin[10], "300", dx=14, dy=6, color=BLUE, anchor="start")
legend(f, 300, 34, [(BLUE, "linear: + 20 each period", None), (ORANGE, "exponential: × 1.2 each period", None)], size=18, maxw=560)
f.save(os.path.join(OUT, "fig16-1-linear-exponential.png"))

# Figure 16.2: depreciation of a car, value = 12 950 x 0.9^n
f = Fig(900, 480)
ax = Axes(f, (130, 115, 620, 300), (0, 10.6), (0, 14000))
ax.grid(range(0, 11), range(0, 14001, 2000))
ax.axes(range(0, 11), range(0, 14001, 2000), "n (years)", "value ($)", origin=False)
ax.func(lambda x: 12950 * 0.9 ** x, RED, xr=(0, 10))
for n in ns:
    ax.dot(n, 12950 * 0.9 ** n, RED, 5)
v6 = 12950 * 0.9 ** 6
ax.line(6, 0, 6, v6, GREY, 2, "6 5"); ax.line(0, v6, 6, v6, GREY, 2, "6 5")
ax.dot(6, v6, NAVY, 8)
ax.label(6, v6, "after 6 years: 6882.16", dx=14, dy=-16, color=NAVY, anchor="start")
ax.label(0, 12950, "12 950", dx=14, dy=-10, color=RED, anchor="start")
rich(f, 470, 36, [("Value = 12 950 × 0.9", False), ("n", True), (": each year the value is 90% of the year before", False)], 20, NAVY, "middle")
f.save(os.path.join(OUT, "fig16-2-depreciation.png"))
print("figures written to", OUT)
