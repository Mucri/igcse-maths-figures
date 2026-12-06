"""Figures for Lesson 55 (Non-right-angled Triangles). Run: python3 fig_l55.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(55))
os.makedirs(OUT, exist_ok=True)
def line(f, a, b, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (a[0], a[1], b[0], b[1], c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))
def poly(f, pts, c=BLUE, op=0.15, w=3):
    f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % p for p in pts), c, op, c, w))
def T(f, x, y, t, c=NAVY, s=17, a="middle"): f.text(x, y, t, s, c, a)
def mid(p, q): return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)

# 55.1 labelling convention
f = Fig(900, 340)
A = (90, 280); B = (470, 280); C = (330, 70)
poly(f, [A, B, C], BLUE, 0.1)
T(f, A[0] - 16, A[1] + 8, "A", RED, 22); T(f, B[0] + 16, B[1] + 8, "B", GREEN, 22); T(f, C[0], C[1] - 12, "C", ORANGE, 22)
m = mid(B, C); T(f, m[0] + 18, m[1] + 6, "a", RED, 22, "start"); m = mid(A, C); T(f, m[0] - 18, m[1], "b", GREEN, 22, "end"); m = mid(A, B); T(f, m[0], m[1] + 30, "c", ORANGE, 22)
T(f, 690, 110, "a/sin A = b/sin B = c/sin C", NAVY, 19)
T(f, 690, 160, "a² = b² + c² − 2bc cos A", NAVY, 19)
T(f, 690, 210, "Area = ½ab sin C", NAVY, 19)
T(f, 690, 260, "side a is opposite angle A", GREY, 16)
f.save(os.path.join(OUT, "fig55-1-labels.png"))

# 55.2 ambiguous case: A = 30, b = 8, a = 5 -> two positions for B
f = Fig(900, 340); k = 38
A = (80, 250); C = (A[0] + 8 * k * math.cos(math.radians(30)), A[1] - 8 * k * math.sin(math.radians(30)))
# B on the line from A at angle 0 such that CB = 5
cx = C[0] - A[0]; cy = A[1] - C[1]; dd = math.sqrt((5 * k) ** 2 - cy ** 2)
B1 = (A[0] + cx - dd, A[1]); B2 = (A[0] + cx + dd, A[1])
line(f, A, (B2[0] + 60, A[1]), GREY, 2)
poly(f, [A, B2, C], BLUE, 0.1); poly(f, [A, B1, C], ORANGE, 0.25)
line(f, C, B1, ORANGE, 3.5); line(f, C, B2, BLUE, 3.5)
f.add('<path d="M%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6,5"/>' % (B1[0], B1[1], 5 * k, 5 * k, B2[0], B2[1], GREY))
T(f, A[0] - 14, A[1] + 8, "A", NAVY, 20); T(f, C[0], C[1] - 12, "C", NAVY, 20); T(f, B1[0] - 22, B1[1] + 26, "B₁", ORANGE, 20); T(f, B2[0] + 22, B2[1] + 26, "B₂", BLUE, 20)
T(f, A[0] + 62, A[1] - 10, "30°", NAVY, 16); m = mid(A, C); T(f, m[0] - 12, m[1] - 8, "b = 8", NAVY, 17, "end")
m = mid(C, B1); T(f, m[0] - 10, m[1], "5", ORANGE, 18, "end"); m = mid(C, B2); T(f, m[0] + 12, m[1], "5", BLUE, 18, "start")
T(f, 720, 100, "Two triangles fit:", NAVY, 18); T(f, 720, 135, "B = 53.1° or 126.9°", NAVY, 18)
T(f, 720, 180, "The arc of radius 5 about C", GREY, 15); T(f, 720, 202, "cuts the base line twice", GREY, 15)
f.save(os.path.join(OUT, "fig55-2-ambiguous.png"))
print("ok")
