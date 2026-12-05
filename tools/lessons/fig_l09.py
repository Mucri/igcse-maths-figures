"""Figures for Lesson 9 (Estimation). Run: python3 fig_l09.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(9))

# Figure 9.1: rounding on number lines
f = Fig(900, 390)
def nl(y, lo, hi, step, fmt, val, vlab, title, mid):
    x0, x1 = 90, 810
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x0 - 20, y, x1 + 20, y, NAVY))
    n = int(round((hi - lo) / step))
    for k in range(n + 1):
        v = lo + k * step
        big = k in (0, n)
        f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="%d"/>' % (X(v), y - (14 if big else 7), X(v), y + (14 if big else 7), NAVY, 3 if big else 1.5))
        if big: f.text(X(v), y + 40, fmt(v), 22, NAVY)
    f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="2.5" stroke-dasharray="6 5"/>' % (X(mid), y - 30, X(mid), y + 25, GREY))
    f.text(X(mid), y + 44, "halfway " + fmt(mid), 17, GREY, bold=False)
    f.add('<circle cx="%.1f" cy="%d" r="9" fill="%s"/>' % (X(val), y, RED))
    f.text(X(val), y - 22, vlab, 21, RED)
    f.text(40, y - 62, title, 20, BLUE, "start")
nl(120, 5000, 6000, 100, lambda v: "%d" % v, 5764, "5764", "5764 is past halfway, so it rounds up to 6000 (nearest thousand)", 5500)
nl(310, 3.14, 3.15, 0.001, lambda v: "%.4g" % v, 3.14159, "3.14159", "3.14159 is below halfway, so it rounds down to 3.14 (2 d.p.)", 3.145)
f.save(os.path.join(OUT, "fig9-1-rounding.png"))

# Figure 9.2: significant figures in 0.004 072 and 70 049
f = Fig(900, 330)
def row(y, ds, sig, label):
    w = 62; x0 = 450 - len(ds) * w / 2
    k = 0
    for d in ds:
        if d == ".":
            f.text(x0 + k * w - 2, y + 46, ".", 40, NAVY); continue
        s = sig[k]
        f.add('<rect x="%.1f" y="%d" width="%d" height="64" rx="8" fill="%s" stroke="%s" stroke-width="2.5"/>' % (x0 + k * w + 4, y, w - 12, "#EAF7EF" if s else "#F8FAFC", GREEN if s else "#CBD5E0"))
        f.text(x0 + k * w + w / 2 - 2, y + 44, d, 32, GREEN if s else GREY)
        k += 1
    f.text(450, y + 100, label, 19, NAVY, bold=False)
row(40, ["0", ".", "0", "0", "4", "0", "7", "2"], [0, 0, 0, 1, 1, 1, 1], "0.004072: leading zeros are not significant; the zero between 4 and 7 is (4 s.f.)")
row(195, list("70049"), [1, 1, 1, 1, 1], "70 049: zeros between non-zero digits are significant (5 s.f.)")
f.save(os.path.join(OUT, "fig9-2-significant-figures.png"))
print("figures written to", OUT)
