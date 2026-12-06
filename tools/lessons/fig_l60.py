"""Figures for Lesson 60 (Vector Geometry). Run: python3 fig_l60.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(60))
os.makedirs(OUT, exist_ok=True)
def midarrow(a, x1, y1, x2, y2, color, width=3.5, t=0.5):
    """Line with an arrowhead at its middle (a vector label on a side of a shape)."""
    a.line(x1, y1, x2, y2, color, width)
    a.arrow(x1 + (x2 - x1) * (t - 0.15), y1 + (y2 - y1) * (t - 0.15), x1 + (x2 - x1) * (t + 0.08), y1 + (y2 - y1) * (t + 0.08), color, width)

# 60.1 parallelogram
f = Fig(940, 420)
a = Axes(f, (120, 20, 700, 380), (0, 10), (0, 6))
O, A, B, C = (1, 1), (7, 1), (9, 5), (3, 5)
midarrow(a, *O, *A, BLUE); midarrow(a, *O, *C, GREEN)
a.line(*A, *B, GREY, 2.5); a.line(*C, *B, GREY, 2.5)
a.line(*O, *B, RED, 2.2, "8,6"); a.line(*A, *C, ORANGE, 2.2, "8,6")
for (x, y), s, dx, dy, an in [(O, "O", -12, 8, "end"), (A, "A", 12, 8, "start"), (B, "B", 12, 0, "start"), (C, "C", -12, 0, "end")]:
    a.dot(x, y, NAVY, 6); a.label(x, y, s, dx, dy, NAVY, 20, an)
a.dot(5, 3, NAVY, 6); a.label(5, 3, "M", 0, 30, NAVY, 18)
a.label(4, 1, "a", 0, 28, BLUE, 22); a.label(2, 3, "c", -14, 0, GREEN, 22, "end")
a.label(8, 3, "c", 14, 0, GREY, 20, "start"); a.label(6, 5, "a", 0, -12, GREY, 20)
f.save(os.path.join(OUT, "fig60-1-parallelogram.png"))

# 60.2 triangle: ratio point and midpoints
f = Fig(940, 400)
O, A, B = (1, 1), (3, 6), (9, 2)
for k, box in enumerate([(30, 20, 420, 360), (490, 20, 420, 360)]):
    a = Axes(f, box, (0, 10), (0, 7))
    t = 0.5 if k == 0 else 0.75
    midarrow(a, *O, *A, BLUE, t=t); midarrow(a, *O, *B, GREEN, t=t); a.line(*A, *B, GREY, 2.5)
    for (x, y), s, dx, dy, an in [(O, "O", -12, 8, "end"), (A, "A", -10, -6, "end"), (B, "B", 12, 8, "start")]:
        a.dot(x, y, NAVY, 6); a.label(x, y, s, dx, dy, NAVY, 20, an)
    a.label(2, 3.5, "a", -14, 0, BLUE, 22, "end"); a.label(6.5 if k else 5, 1.69 if k else 1.5, "b", 0, 30, GREEN, 22)
    if k == 0:
        P = (5, 6 - 4 / 3); a.line(*O, *P, RED, 3, "8,6"); a.dot(*P, RED, 7); a.label(*P, "P", 10, -10, RED, 20, "start")
        a.label(4, 5.33, "1", 0, -12, GREY, 17); a.label(7, 3.33, "2", 10, -8, GREY, 17, "start")
        a.label(5, 0, "AP : PB = 1 : 2", 0, 0, NAVY, 17)
    else:
        M, N = (2, 3.5), (5, 1.5)
        a.line(*M, *N, RED, 3.5); a.dot(*M, RED, 6); a.dot(*N, RED, 6)
        a.label(*M, "M", 12, -4, RED, 18, "start"); a.label(*N, "N", 4, -14, RED, 18, "start")
        a.label(5, 0, "M, N are midpoints of OA, OB", 0, 0, NAVY, 17)
f.save(os.path.join(OUT, "fig60-2-triangle.png"))
print("ok")
