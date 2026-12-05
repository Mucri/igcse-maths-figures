"""Figures for Lesson 14 (Using a Calculator). Run: python3 fig_l14.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, rich, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(14))

# Figure 14.1: four calculator displays and what they mean
f = Fig(900, 400)
def disp(x, y, ctx, shown, meaning, col):
    f.text(x + 190, y - 12, ctx, 19, col)
    f.add('<rect x="%d" y="%d" width="380" height="70" rx="8" fill="#E8F0E4" stroke="%s" stroke-width="3"/>' % (x, y, NAVY))
    f.add('<text x="%d" y="%d" font-family="Liberation Mono, monospace" font-size="34" font-weight="bold" fill="%s" text-anchor="end">%s</text>' % (x + 360, y + 48, NAVY, shown))
    f.text(x + 190, y + 104, meaning, 20, col)
disp(40, 50, "Money (dollars)", "4.8", "means $4.80", GREEN)
disp(480, 50, "Time (hours)", "3.25", "means 3 h 15 min, not 3 h 25 min", ORANGE)
disp(40, 245, "Standard form", "1.52E11", "", BLUE)
rich(f, 230, 245 + 104, [("means 1.52 × 10", False), ("11", True)], 20, BLUE, "middle")
disp(480, 245, "Square root of −4", "Math ERROR", "check the input", RED)
f.save(os.path.join(OUT, "fig14-1-displays.png"))

# Figure 14.2: decimal parts of an hour and minutes
f = Fig(900, 260)
x0, x1, y = 70, 830, 130
X = lambda h: x0 + h * (x1 - x0)
f.add('<rect x="%d" y="%d" width="%d" height="34" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="2.5"/>' % (x0, y - 17, x1 - x0, BLUE, BLUE))
for m in range(0, 61, 6):
    f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="2"/>' % (X(m / 60), y - 17, X(m / 60), y + 17, NAVY))
for h in (0.25, 0.75):
    f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="4"/>' % (X(h), y - 24, X(h), y + 24, ORANGE))
for h, m in [(0, 0), (0.1, 6), (0.25, 15), (0.5, 30), (0.75, 45), (1, 60)]:
    f.text(X(h), y - 32, "%g h" % h, 19, BLUE)
    f.text(X(h), y + 46, "%d min" % m, 19, ORANGE)
f.text(450, 40, "1 hour = 60 minutes: multiply the decimal part by 60", 22, NAVY)
f.text(450, 230, "3.25 h = 3 h + 0.25 × 60 min = 3 h 15 min;   2.7 h = 2 h + 0.7 × 60 min = 2 h 42 min", 19, NAVY, bold=False)
f.save(os.path.join(OUT, "fig14-2-decimal-hours.png"))
print("figures written to", OUT)
