"""Figures for Lesson 4 (Fractions, Decimals and Percentages). Run: python3 fig_l04.py"""
import sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(4))

def frac(f, x, y, a, b, size=22, color=NAVY):
    f.text(x, y - 4, str(a), size, color)
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.5"/>' % (x - size * 0.45, y + 2, x + size * 0.45, y + 2, color))
    f.text(x, y + size + 2, str(b), size, color)

# Figure 4.1: fractions on a number line (0 to 2 in fifths)
f = Fig(900, 300)
x0, x1 = 70, 830
X = lambda v: x0 + v / 2 * (x1 - x0)
f.add('<line x1="%d" y1="150" x2="%d" y2="150" stroke="%s" stroke-width="3"/>' % (x0 - 20, x1 + 20, NAVY))
for k in range(11):
    big = k % 5 == 0
    f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="%d"/>' % (X(k / 5), 150 - (14 if big else 9), X(k / 5), 150 + (14 if big else 9), NAVY, 3 if big else 2))
    if big: f.text(X(k / 5), 200, str(k // 5), 26, NAVY)
# steps for 2/5
for k in range(2):
    f.add('<path d="M%.1f,135 Q%.1f,95 %.1f,135" fill="none" stroke="%s" stroke-width="3"/>' % (X(k / 5), X((k + .5) / 5), X((k + 1) / 5), BLUE))
f.add('<circle cx="%.1f" cy="150" r="9" fill="%s"/>' % (X(.4), BLUE))
frac(f, X(.4), 210, 2, 5, 24, BLUE)
f.text(X(.2), 80, "2 steps of 1/5", 19, BLUE)
f.add('<circle cx="%.1f" cy="150" r="9" fill="%s"/>' % (X(1.4), ORANGE))
frac(f, X(1.4), 210, 7, 5, 24, ORANGE)
f.text(X(1.4), 95, "7/5 = 1 2/5", 21, ORANGE)
f.save(os.path.join(OUT, "fig4-1-number-line.png"))

# Figure 4.2: conversion triangle
f = Fig(1020, 600)
P = {"F": (510, 90), "D": (230, 470), "P": (790, 470)}
names = {"F": "Fraction", "D": "Decimal", "P": "Percentage"}
ex = {"F": "3/8", "D": "0.375", "P": "37.5%"}
for k, (x, y) in P.items():
    f.add('<rect x="%d" y="%d" width="200" height="90" rx="14" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (x - 100, y - 45, NAVY))
    f.text(x, y - 6, names[k], 24, NAVY)
    f.text(x, y + 28, ex[k], 24, ORANGE)
def arr(a, b, lab, off, lx, ly, anchor="middle"):
    (xa, ya), (xb, yb) = a, b
    d = np.array([xb - xa, yb - ya], float); L = np.hypot(*d); u = d / L; nrm = np.array([-u[1], u[0]])
    s = np.array([xa, ya]) + u * 95 + nrm * off; e = np.array([xb, yb]) - u * 95 + nrm * off
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3"/>' % (s[0], s[1], e[0], e[1], BLUE))
    ang = np.arctan2(u[1], u[0])
    p1 = e - 14 * np.array([np.cos(ang - .4), np.sin(ang - .4)]); p2 = e - 14 * np.array([np.cos(ang + .4), np.sin(ang + .4)])
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (e[0], e[1], p1[0], p1[1], p2[0], p2[1], BLUE))
    f.text(lx, ly, lab, 18, NAVY, anchor, bold=False)
arr(P["F"], P["D"], "", 14, 0, 0); arr(P["D"], P["F"], "", 14, 0, 0)
arr(P["D"], P["P"], "", 14, 0, 0); arr(P["P"], P["D"], "", 14, 0, 0)
arr(P["F"], P["P"], "", 14, 0, 0); arr(P["P"], P["F"], "", 14, 0, 0)
f.text(300, 250, "F → D: divide top by bottom", 18, NAVY, "end", bold=False)
f.text(300, 284, "D → F: over 10, 100 or 1000,", 18, NAVY, "end", bold=False)
f.text(300, 308, "then simplify", 18, NAVY, "end", bold=False)
f.text(510, 445, "P → D: ÷ 100", 18, NAVY, bold=False)
f.text(510, 540, "D → P: × 100", 18, NAVY, bold=False)
f.text(720, 250, "F → P: × 100%", 18, NAVY, "start", bold=False)
f.text(720, 284, "P → F: over 100,", 18, NAVY, "start", bold=False)
f.text(720, 308, "then simplify", 18, NAVY, "start", bold=False)
f.save(os.path.join(OUT, "fig4-2-conversions.png"))
print("figures written to", OUT)
