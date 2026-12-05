"""Figures for Lesson 5 (Ordering). Run: python3 fig_l05.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(5))

def line(f, y, lo, hi, x0=70, x1=830, labels=True):
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x0 - 25, y, x1 + 25, y, NAVY))
    f.add('<path d="M%d,%d l-14,-7 l0,14 z" fill="%s"/>' % (x1 + 32, y, NAVY))
    f.add('<path d="M%d,%d l14,-7 l0,14 z" fill="%s"/>' % (x0 - 32, y, NAVY))
    for v in range(lo, hi + 1):
        f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="2"/>' % (X(v), y - 9, X(v), y + 9, NAVY))
        if labels: f.text(X(v), y + 34, ("%d" % v).replace("-", "−"), 20, NAVY, bold=False)
    return X

# Figure 5.1: integers on a number line
f = Fig(900, 230)
X = line(f, 120, -8, 8)
for v, c in [(-5, RED), (-2, RED), (0, NAVY), (3, BLUE), (7, BLUE)]:
    f.add('<circle cx="%.1f" cy="120" r="10" fill="%s"/>' % (X(v), c))
f.text(X(-4), 60, "← smaller (further left)", 20, RED)
f.text(X(4.5), 60, "larger (further right) →", 20, BLUE)
f.save(os.path.join(OUT, "fig5-1-integers.png"))

# Figure 5.2: inequalities on number lines
f = Fig(900, 470)
rows = [(110, "x > 2", 2, None, False, None), (260, "x ≤ −1", None, -1, None, True), (410, "−2 < x ≤ 3", -2, 3, False, True)]
for y, lab, a, b, aclosed, bclosed in rows:
    X = line(f, y, -5, 5, 250, 820)
    f.text(20, y + 8, lab, 24, ORANGE, "start")
    xa = X(a) if a is not None else X(-5) - 40
    xb = X(b) if b is not None else X(5) + 40
    f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="6"/>' % (xa, y - 28, xb, y - 28, BLUE))
    if a is None:
        f.add('<path d="M%.1f,%d l14,-9 l0,18 z" fill="%s"/>' % (xa - 6, y - 28, BLUE))
    if b is None:
        f.add('<path d="M%.1f,%d l-14,-9 l0,18 z" fill="%s"/>' % (xb + 6, y - 28, BLUE))
    for v, cl in [(a, aclosed), (b, bclosed)]:
        if v is not None:
            f.add('<circle cx="%.1f" cy="%d" r="10" fill="%s" stroke="%s" stroke-width="3"/>' % (X(v), y - 28, BLUE if cl else "#ffffff", BLUE))
f.text(450, 35, "open circle: value not included   ·   filled circle: value included", 19, GREY, bold=False)
f.save(os.path.join(OUT, "fig5-2-inequalities.png"))
print("figures written to", OUT)
