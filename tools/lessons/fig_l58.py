"""Figures for Lesson 58 (Vectors in Two Dimensions). Run: python3 fig_l58.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(58))
os.makedirs(OUT, exist_ok=True)
def cvec(f, x, y, top, bot, color=NAVY, size=18, name=None):
    """Column vector drawn at (x, y) = centre, optional 'name =' to its left."""
    h = size * 2.1; w = 10 + 0.32 * size * max(len(top), len(bot))
    if name: f.text(x - w - 16, y + size * 0.35, name + " =", size, color, "end")
    f.add('<path d="M%.0f,%.0f Q%.0f,%.0f %.0f,%.0f" fill="none" stroke="%s" stroke-width="2.2"/>' % (x - w, y - h / 2, x - w - 10, y + size * 0.4, x - w, y + h / 2 + size * 0.4, color))
    f.add('<path d="M%.0f,%.0f Q%.0f,%.0f %.0f,%.0f" fill="none" stroke="%s" stroke-width="2.2"/>' % (x + w, y - h / 2, x + w + 10, y + size * 0.4, x + w, y + h / 2 + size * 0.4, color))
    f.text(x, y - size * 0.15, top, size, color, "middle"); f.text(x, y + size * 0.95, bot, size, color, "middle")
def grid(f, box, xr, yr):
    a = Axes(f, box, xr, yr); a.grid(range(xr[0], xr[1] + 1), range(yr[0], yr[1] + 1)); return a

# 58.1 a vector on a grid
f = Fig(940, 420)
a = grid(f, (40, 30, 560, 360), (0, 14), (0, 9))
a.line(1, 2, 7, 2, GREY, 2, "7,5"); a.line(7, 2, 7, 6, GREY, 2, "7,5")
a.arrow(1, 2, 7, 6, ORANGE, 3.5); a.dot(1, 2, NAVY, 6); a.dot(7, 6, NAVY, 6)
a.label(1, 2, "A", -14, 6, NAVY, 18, "end"); a.label(7, 6, "B", 0, -14, NAVY, 18)
a.label(4, 2, "6 right", 0, 24, GREY, 15); a.label(7, 4, "4 up", 10, 5, GREY, 15, "start")
a.line(9, 8, 12, 8, GREY, 2, "7,5"); a.line(12, 8, 12, 3, GREY, 2, "7,5")
a.arrow(9, 8, 12, 3, BLUE, 3.5); a.label(10.2, 5.2, "a", -6, 0, BLUE, 22, "end")
a.label(10.5, 8, "3 right", 0, -10, GREY, 15); a.label(12, 5.5, "5 down", 10, 5, GREY, 15, "start")
cvec(f, 790, 150, "6", "4", ORANGE, 20, "AB")
f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (704, 134, 734, 134, ORANGE))
f.add('<path d="M729,129 L735,134 L729,139" fill="none" stroke="%s" stroke-width="2"/>' % ORANGE)
cvec(f, 790, 290, "3", "−5", BLUE, 20, "a")
f.save(os.path.join(OUT, "fig58-1-column-vectors.png"))

# 58.2 adding and subtracting
f = Fig(940, 430)
a = grid(f, (40, 40, 400, 340), (0, 7), (0, 6))
a.arrow(1, 1, 4, 2, BLUE, 3.5); a.arrow(4, 2, 5, 5, GREEN, 3.5); a.arrow(1, 1, 5, 5, RED, 3.5)
a.label(2.6, 1.5, "a", 4, 22, BLUE, 22); a.label(4.5, 3.5, "b", 12, 6, GREEN, 22, "start"); a.label(3, 3, "a + b", -10, -6, RED, 20, "end")
f.text(240, 415, "a + b: b starts where a ends", 16, GREY, "middle")
b = grid(f, (500, 40, 400, 340), (0, 7), (0, 6))
b.arrow(1, 1, 4, 2, BLUE, 3.5); b.arrow(1, 1, 2, 4, GREEN, 3.5); b.arrow(2, 4, 4, 2, RED, 3.5)
b.label(2.6, 1.5, "a", 4, 22, BLUE, 22); b.label(1.5, 2.5, "b", -12, 0, GREEN, 22, "end"); b.label(3, 3, "a − b", 12, -8, RED, 20, "start")
f.text(700, 415, "a − b goes from the tip of b to the tip of a", 16, GREY, "middle")
f.save(os.path.join(OUT, "fig58-2-add-subtract.png"))

# 58.3 scalar multiples
f = Fig(940, 400)
a = grid(f, (40, 30, 600, 340), (0, 15), (0, 8))
a.arrow(1, 2, 3, 3, BLUE, 3.5); a.label(2, 2.5, "a", 0, 24, BLUE, 20)
a.arrow(4, 2, 8, 4, ORANGE, 3.5); a.label(6, 3, "2a", 0, 26, ORANGE, 20)
a.arrow(11, 5, 9, 4, GREEN, 3.5); a.label(10.4, 4.7, "−a", 6, 34, GREEN, 20, "start")
a.arrow(12, 2, 13, 2.5, NAVY, 3.5); a.label(12.5, 2.25, "½a", 0, 26, NAVY, 20)
a.arrow(7, 7, 1, 4, RED, 3.5); a.label(4, 5.5, "−3a", -8, -12, RED, 20, "end")
cvec(f, 790, 80, "2", "1", BLUE, 18, "a")
cvec(f, 790, 170, "4", "2", ORANGE, 18, "2a")
cvec(f, 790, 260, "−2", "−1", GREEN, 18, "−a")
f.text(790, 360, "All are parallel to a", 16, GREY, "middle")
f.save(os.path.join(OUT, "fig58-3-scalar-multiples.png"))
print("ok")
