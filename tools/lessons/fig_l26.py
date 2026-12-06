"""Figures for Lesson 26 (Graphs in Practical Situations). Run: python3 fig_l26.py"""
import sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, legend, rich, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(26))

# Figure 26.1: conversion graph, miles to kilometres (50 miles = 80 km)
f = Fig(900, 560)
ax = Axes(f, (130, 90, 620, 390), (0, 52), (0, 86))
ax.grid(range(0, 51, 5), range(0, 81, 10))
ax.axes(range(0, 51, 10), range(0, 81, 10), "miles", "kilometres", origin=False)
ax.func(lambda x: 1.6 * x, BLUE, xr=(0, 50))
# 25 miles -> 40 km
ax.line(25, 0, 25, 40, ORANGE, 2.5, "8 6"); ax.arrow(25, 40, 0.6, 40, ORANGE)
ax.dot(25, 40, ORANGE, 6)
ax.label(25, 40, "25 miles = 40 km", dx=14, dy=26, color=ORANGE, anchor="start")
# 72 km -> 45 miles
ax.line(0, 72, 45, 72, GREEN, 2.5, "8 6"); ax.arrow(45, 72, 45, 0.8, GREEN)
ax.dot(45, 72, GREEN, 6)
ax.label(45, 72, "72 km = 45 miles", dx=-14, dy=-14, color=GREEN, anchor="end")
f.text(450, 40, "Gradient = 80 ÷ 50 = 1.6 kilometres per mile", 21, NAVY)
f.save(os.path.join(OUT, "fig26-1-conversion-graph.png"))

# Figure 26.2: distance-time graph of a car journey (09 00 to 14 30)
f = Fig(900, 560)
ax = Axes(f, (130, 90, 640, 380), (0, 5.8), (0, 135))
ax.grid([k * 0.5 for k in range(12)], range(0, 131, 10))
hh = lambda t: "%02d 00" % (9 + int(t))
ax.axes(range(0, 6), range(0, 121, 20), "time", "distance (km)", origin=False, xfmt=hh)
T = [0, 2, 2.5, 5.5]; D = [0, 120, 120, 0]
ax.curve(T, D, BLUE)
for t, d in zip(T, D):
    ax.dot(t, d, BLUE, 6)
ax.label(1, 60, "60 km/h", dx=-14, dy=-8, color=NAVY, anchor="end")
ax.label(2.25, 120, "stop 30 min", dy=-16, color=RED)
ax.label(4, 60, "40 km/h back", dx=14, dy=-8, color=NAVY, anchor="start")
ax.label(5.5, 0, "home 14 30", dx=-4, dy=-22, color=GREY, size=16, anchor="start")
f.text(450, 40, "Gradient of a distance–time graph = speed", 21, NAVY)
f.save(os.path.join(OUT, "fig26-2-distance-time.png"))

# Figure 26.3: speed-time graph of a train, area = distance
f = Fig(900, 560)
ax = Axes(f, (130, 100, 640, 360), (0, 128), (0, 25))
ax.grid(range(0, 121, 10), range(0, 26, 5))
ax.axes(range(0, 121, 20), range(0, 26, 5), "time (s)", "speed (m/s)", origin=False)
T = [0, 40, 100, 120]; S = [0, 20, 20, 0]
ax.shade(np.array([0, 40]), np.array([0, 0]), np.array([0, 20]), ORANGE, 0.22)
ax.shade(np.array([40, 100]), np.array([0, 0]), np.array([20, 20]), BLUE, 0.15)
ax.shade(np.array([100, 120]), np.array([0, 0]), np.array([20, 0]), GREEN, 0.22)
ax.line(40, 0, 40, 20, GREY, 2, "6 5"); ax.line(100, 0, 100, 20, GREY, 2, "6 5")
ax.curve(T, S, NAVY)
ax.label(27, 6, "½ × 40 × 20", color=ORANGE, size=17)
ax.label(27, 3.2, "= 400", color=ORANGE, size=17)
ax.label(70, 11, "60 × 20 = 1200", color=BLUE)
ax.label(108, 3.2, "200", color=GREEN, size=17)
ax.label(4, 22.5, "acceleration 0.5 m/s²", color=NAVY, anchor="start", size=17)
ax.label(127, 22.5, "deceleration 1 m/s²", color=NAVY, anchor="end", size=17)
f.text(450, 40, "Distance = area under the graph = 400 + 1200 + 200 = 1800 m", 21, NAVY)
f.save(os.path.join(OUT, "fig26-3-speed-time.png"))

# Figure 26.4: tangent to a curved distance-time graph, d = 0.5 t^2, at t = 6
f = Fig(900, 560)
ax = Axes(f, (130, 90, 640, 390), (0, 10.6), (0, 52))
ax.grid(range(0, 11), range(0, 51, 5))
ax.axes(range(0, 11), range(0, 51, 10), "time (s)", "distance (m)", origin=False)
ax.func(lambda t: 0.5 * t * t, BLUE, xr=(0, 10))
ax.line(3, 0, 10, 42, RED, 3)
ax.line(3, 0, 10, 0, ORANGE, 2.5, "8 6"); ax.line(10, 0, 10, 42, ORANGE, 2.5, "8 6")
ax.dot(6, 18, NAVY, 7)
ax.label(6, 18, "(6, 18)", dx=14, dy=20, color=NAVY, anchor="start")
ax.label(10, 21, "rise 42", dx=10, color=ORANGE, anchor="start")
ax.label(6.5, 0, "run 10 − 3 = 7", dy=-12, color=ORANGE)
ax.label(8.6, 50, "curve", color=BLUE, anchor="end")
ax.label(8.5, 33, "tangent", dx=14, dy=26, color=RED, anchor="start")
f.text(450, 40, "Speed at t = 6 ≈ gradient of tangent = 42 ÷ 7 = 6 m/s", 21, NAVY)
f.save(os.path.join(OUT, "fig26-4-tangent.png"))
print("figures written to", OUT)
