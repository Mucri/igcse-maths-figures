"""Figures for Lesson 24 (Sequences). Run: python3 fig_l24.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(24))

# Figure 24.1: triangular numbers 1, 3, 6, 10 as dot patterns
f = Fig(900, 360)
x = 130
for n in range(1, 5):
    gap = 44
    rows = n
    base_y = 250
    for r in range(rows):          # row r (from the bottom) has n - r dots
        cnt = n - r
        for c in range(cnt):
            cx = x + c * gap + r * gap / 2
            cy = base_y - r * gap * 0.87
            f.add('<circle cx="%.1f" cy="%.1f" r="14" fill="%s"/>' % (cx, cy, ORANGE if r == 0 and n > 1 else BLUE))
    w = (n - 1) * gap
    f.text(x + w / 2, 310, "%d" % (n * (n + 1) // 2), 28, NAVY)
    f.text(x + w / 2, 345, "pattern %d" % n, 18, GREY, bold=False)
    x += w + 130
f.text(450, 40, "Each new pattern adds a new bottom row (orange) with one more dot", 20, NAVY)
f.save(os.path.join(OUT, "fig24-1-triangular-numbers.png"))

# Figure 24.2: matchstick squares, 4, 7, 10 matches
f = Fig(900, 330)
s = 80
x0 = 140
for n in range(1, 4):
    y0 = 90
    for k in range(n):
        xa = x0 + k * s
        segs = [(xa, y0, xa + s, y0), (xa, y0 + s, xa + s, y0 + s), (xa + s, y0, xa + s, y0 + s)]
        if k == 0:
            segs.append((xa, y0, xa, y0 + s))
        for (a, b, c, d) in segs:
            col = ORANGE if (k == n - 1 and n > 1) else NAVY
            f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % (a, b, c, d, col))
    w = n * s
    f.text(x0 + w / 2, 225, "Pattern %d" % n, 20, GREY, bold=False)
    f.text(x0 + w / 2, 262, "%d matches" % (3 * n + 1), 24, NAVY)
    x0 += w + 90
f.text(450, 40, "Each new square adds 3 matches (orange)", 21, NAVY)
f.text(450, 312, "matches in pattern n = 3n + 1", 22, ORANGE)
f.save(os.path.join(OUT, "fig24-2-matchsticks.png"))

# Figure 24.3: difference table for 3, 10, 21, 36, 55
terms = [2 * n * n + n for n in range(1, 6)]
d1 = [b - a for a, b in zip(terms, terms[1:])]
d2 = [b - a for a, b in zip(d1, d1[1:])]
f = Fig(900, 400)
X0, G = 240, 140
f.text(30, 70, "n", 24, GREY, "start")
f.text(30, 140, "term", 24, NAVY, "start")
f.text(30, 230, "1st diff", 22, BLUE, "start")
f.text(30, 320, "2nd diff", 22, ORANGE, "start")
for i, t in enumerate(terms):
    f.text(X0 + i * G, 70, "%d" % (i + 1), 22, GREY, bold=False)
    f.text(X0 + i * G, 140, "%d" % t, 30, NAVY)
for i, t in enumerate(d1):
    xm = X0 + (i + 0.5) * G
    f.add('<path d="M%.1f,152 L%.1f,200 M%.1f,152 L%.1f,200" stroke="%s" stroke-width="2"/>' % (X0 + i * G + 10, xm - 6, X0 + (i + 1) * G - 10, xm + 6, GREY))
    f.text(xm, 232, "+%d" % t, 26, BLUE)
for i, t in enumerate(d2):
    xm = X0 + (i + 1) * G
    f.add('<path d="M%.1f,244 L%.1f,290 M%.1f,244 L%.1f,290" stroke="%s" stroke-width="2"/>' % (X0 + (i + 0.5) * G + 10, xm - 6, X0 + (i + 1.5) * G - 10, xm + 6, GREY))
    f.text(xm, 322, "+%d" % t, 26, ORANGE)
f.text(450, 380, "2nd difference 4 is constant, so the nth term starts (4 ÷ 2)n² = 2n²", 21, NAVY)
f.save(os.path.join(OUT, "fig24-3-difference-table.png"))
print("figures written to", OUT, terms, d1, d2)
