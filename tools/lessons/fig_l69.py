"""Figures for Lesson 69 (Cumulative Frequency Diagrams). Run: python3 fig_l69.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(69))
os.makedirs(OUT, exist_ok=True)

X = [0, 10, 20, 30, 40, 50]; Y = [0, 5, 13, 25, 34, 40]
def pchip(xs, ys):
    n = len(xs); h = [xs[i + 1] - xs[i] for i in range(n - 1)]; d = [(ys[i + 1] - ys[i]) / h[i] for i in range(n - 1)]
    m = [d[0]] + [0 if d[i - 1] * d[i] <= 0 else (3 * (h[i - 1] + h[i])) / ((2 * h[i] + h[i - 1]) / d[i - 1] + (h[i] + 2 * h[i - 1]) / d[i]) for i in range(1, n - 1)] + [d[-1]]
    def f(x):
        i = min(max(0, sum(1 for t in xs[1:-1] if x >= t)), n - 2)
        t = (x - xs[i]) / h[i]
        return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h[i] * m[i] + (-2 * t ** 3 + 3 * t ** 2) * ys[i + 1] + (t ** 3 - t ** 2) * h[i] * m[i + 1])
    return f
F = pchip(X, Y)
def inv(c):
    lo, hi = 0.0, 50.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if F(mid) < c else (lo, mid)
    return lo
vals = {"Q1": inv(10), "median": inv(20), "Q3": inv(30), "P90": inv(36), "cf35": F(35)}
print({k: round(v, 2) for k, v in vals.items()})

def base(f):
    a = Axes(f, (90, 55, 680, 340), (0, 50), (0, 40)); a.grid(range(0, 51, 5), range(0, 41, 5))
    a.axes(range(10, 51, 10), range(10, 41, 10), "Minutes", "Cumulative frequency", 14, True)
    xs = [i / 10 for i in range(0, 501)]; a.curve(xs, [F(x) for x in xs], BLUE, 3)
    for x, y in zip(X, Y):
        Xp, Yp = a.X(x), a.Y(y)
        f.add('<path d="M%.1f,%.1f L%.1f,%.1f M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2.6"/>' % (Xp - 6, Yp - 6, Xp + 6, Yp + 6, Xp - 6, Yp + 6, Xp + 6, Yp - 6, NAVY))
    return a
# 69.1 the curve with median and quartiles
f = Fig(940, 460)
a = base(f)
for key, c, col in [("Q1", 10, GREEN), ("median", 20, RED), ("Q3", 30, GREEN)]:
    x = vals[key]
    a.line(0, c, x, c, col, 2, "6,5"); a.line(x, c, x, 0, col, 2, "6,5")
    a.label(x, 0, "%.0f" % x if key != "median" else "%.0f" % x, 0, 44, col, 15)
f.text(870, 140, "n = 40", 16, NAVY, "middle")
f.text(870, 175, "Q₃ at 30", 15, GREEN, "middle"); f.text(870, 205, "median at 20", 15, RED, "middle"); f.text(870, 235, "Q₁ at 10", 15, GREEN, "middle")
f.save(os.path.join(OUT, "fig69-1-cumulative-frequency.png"))
# 69.2 reading more-than and percentile
f = Fig(940, 460)
a = base(f)
a.line(35, 0, 35, vals["cf35"], ORANGE, 2, "6,5"); a.line(35, vals["cf35"], 0, vals["cf35"], ORANGE, 2, "6,5")
a.label(0, vals["cf35"], "%.0f" % vals["cf35"], 8, -8, ORANGE, 15, "start")
x = vals["P90"]; a.line(0, 36, x, 36, RED, 2, "6,5"); a.line(x, 36, x, 0, RED, 2, "6,5")
a.label(0, 36, "36", 8, -8, RED, 15, "start"); a.label(x, 0, "%.0f" % x, 0, 44, RED, 15)
f.text(870, 160, "35 minutes", 15, ORANGE, "middle"); f.text(870, 185, "→ 30 students", 15, ORANGE, "middle")
f.text(870, 245, "90th percentile", 15, RED, "middle"); f.text(870, 270, "at 0.9 × 40 = 36", 15, RED, "middle")
f.save(os.path.join(OUT, "fig69-2-reading-values.png"))
