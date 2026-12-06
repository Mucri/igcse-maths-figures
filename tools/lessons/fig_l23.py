"""Figures for Lesson 23 (Inequalities). Run: python3 fig_l23.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(23))
SHADE = "#718096"

def numline(f, y, lo, hi, x0, x1):
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x0 - 25, y, x1 + 25, y, NAVY))
    f.add('<path d="M%d,%d l-14,-7 l0,14 z" fill="%s"/>' % (x1 + 32, y, NAVY))
    f.add('<path d="M%d,%d l14,-7 l0,14 z" fill="%s"/>' % (x0 - 32, y, NAVY))
    for v in range(lo, hi + 1):
        f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="2"/>' % (X(v), y - 9, X(v), y + 9, NAVY))
        f.text(X(v), y + 32, ("%d" % v).replace("-", "−"), 19, NAVY, bold=False)
    return X

def segment(f, X, y, a, b, aclosed, bclosed, lo, hi):
    """Draw the solution set from a to b (None = arrow to infinity) above the number line."""
    yy = y - 28
    xa = X(a) if a is not None else X(lo) - 30
    xb = X(b) if b is not None else X(hi) + 30
    f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="6"/>' % (xa, yy, xb, yy, BLUE))
    if a is None:
        f.add('<path d="M%.1f,%d l14,-9 l0,18 z" fill="%s"/>' % (xa - 8, yy, BLUE))
    if b is None:
        f.add('<path d="M%.1f,%d l-14,-9 l0,18 z" fill="%s"/>' % (xb + 8, yy, BLUE))
    for v, cl in [(a, aclosed), (b, bclosed)]:
        if v is not None:
            f.add('<circle cx="%.1f" cy="%d" r="10" fill="%s" stroke="%s" stroke-width="3"/>' % (X(v), yy, BLUE if cl else "#ffffff", BLUE))

# Figure 23.1: five inequalities on number lines
lo, hi = -6, 7
rows = [("x > 3", [(3, None, False, None)]),
        ("y ≤ −2", [(None, -2, None, True)]),
        ("−1 < z < 5", [(-1, 5, False, False)]),
        ("−3 ≤ x < 1", [(-3, 1, True, False)]),
        ("p < 2 or p > 5", [(None, 2, None, False), (5, None, False, None)])]
f = Fig(900, 90 + 120 * len(rows))
f.text(450, 34, "open circle: value not included   ·   filled circle: value included", 19, GREY, bold=False)
for k, (lab, segs) in enumerate(rows):
    y = 120 + 120 * k
    X = numline(f, y, lo, hi, 300, 850)
    f.text(20, y + 6, lab, 23, ORANGE, "start")
    for a, b, ac, bc in segs:
        segment(f, X, y, a, b, ac, bc, lo, hi)
f.save(os.path.join(OUT, "fig23-1-number-lines.png"))

def poly(ax, pts, color=SHADE, op=0.28):
    ax.f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="none"/>'
             % (" ".join("%.1f,%.1f" % (ax.X(x), ax.Y(y)) for x, y in pts), color, op))

# Figure 23.2: x < 1 and y >= 1 (shade the unwanted region)
f = Fig(900, 470)
for k, (title, lo_, hi_) in enumerate([("x < 1", None, None), ("y ≥ 1", None, None)]):
    ax = Axes(f, (60 + 450 * k, 80, 340, 320), (-3, 4), (-3, 4))
    ax.grid(range(-3, 5), range(-3, 5))
    if k == 0:
        poly(ax, [(1, -3), (4, -3), (4, 4), (1, 4)])
        ax.line(1, -3, 1, 4, RED, 3.5, "12 8")
        ax.label(1, 3.4, "x = 1", dx=10, color=RED, anchor="start")
        ax.label(-1.5, 2.2, "wanted", color=GREEN, size=19)
        ax.label(2.5, -1.0, "unwanted", color="#4A5568", size=19)
    else:
        poly(ax, [(-3, -3), (4, -3), (4, 1), (-3, 1)])
        ax.line(-3, 1, 4, 1, RED, 3.5)
        ax.label(2.6, 1, "y = 1", dy=-12, color=RED)
        ax.label(-1.5, 2.6, "wanted", color=GREEN, size=19)
        ax.label(2.0, -2.0, "unwanted", color="#4A5568", size=19)
    ax.axes([-3, -2, -1, 1, 2, 3], [-3, -2, -1, 1, 2, 3], size=15)
    f.text(60 + 450 * k + 170, 456, title + (": broken line" if k == 0 else ": solid line"), 21, NAVY)
f.save(os.path.join(OUT, "fig23-2-single-regions.png"))

def region_fig(path, lines, shades, pts=(), rlabel=None):
    f = Fig(700, 640)
    ax = Axes(f, (90, 60, 520, 500), (-1, 7.5), (-1, 7.5))
    ax.grid(range(-1, 8), range(-1, 8))
    for s in shades:
        poly(ax, s)
    for (x1, y1, x2, y2, dash, lab, lx, ly, anc) in lines:
        ax.line(x1, y1, x2, y2, RED, 3.5, "12 8" if dash else None)
        ax.label(lx, ly, lab, color=RED, size=19, anchor=anc)
    ax.axes(range(1, 8), range(1, 8), size=16)
    for x, y in pts:
        ax.dot(x, y, NAVY, 6)
    if rlabel:
        ax.label(*rlabel, "R", color=NAVY, size=30)
    f.save(os.path.join(OUT, path))

B = (-1, 7.5)
# Figure 23.3: x >= 1, y > 2, x + y <= 6 (Worked Example 6)
pts = [(x, y) for x in range(0, 8) for y in range(0, 8) if x >= 1 and y > 2 and x + y <= 6]
region_fig("fig23-3-region-drawn.png",
           [(1, -1, 1, 7.5, False, "x = 1", 1.15, 7.0, "start"),
            (-1, 2, 7.5, 2, True, "y = 2", 6.0, 2.3, "middle"),
            (-1, 7, 7, -1, False, "x + y = 6", 5.1, 1.35, "start")],
           [[(-1, -1), (1, -1), (1, 7.5), (-1, 7.5)],
            [(-1, -1), (7.5, -1), (7.5, 2), (-1, 2)],
            [(-1, 7), (7, -1), (7.5, -1), (7.5, 7.5), (-1, 7.5)]],
           pts)

# Figure 23.4: region R for y >= 1, y < x, x + y <= 6 (Worked Example 7)
region_fig("fig23-4-region-find.png",
           [(-1, 1, 7.5, 1, False, "", 0, 0, "start"),
            (-1, -1, 7.5, 7.5, True, "", 0, 0, "start"),
            (-1, 7, 7, -1, False, "", 0, 0, "start")],
           [[(-1, -1), (7.5, -1), (7.5, 1), (-1, 1)],
            [(-1, -1), (7.5, 7.5), (-1, 7.5)],
            [(-1, 7), (7, -1), (7.5, -1), (7.5, 7.5), (-1, 7.5)]],
           rlabel=(3, 2.0))
print("figures written to", OUT, "integer points in Fig 23.3:", pts)
