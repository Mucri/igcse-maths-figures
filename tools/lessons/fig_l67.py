"""Figures for Lesson 67 (Statistical Charts and Diagrams). Run: python3 fig_l67.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(67))
os.makedirs(OUT, exist_ok=True)
def rect(f, a, x0, x1, y0, y1, col, op=0.85):
    f.add('<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" fill="%s" fill-opacity="%s" stroke="#FFFFFF" stroke-width="1"/>' % (a.X(x0), a.Y(y1), a.X(x1) - a.X(x0), a.Y(y0) - a.Y(y1), col, op))
def key(f, x, y, items):
    for i, (lab, col) in enumerate(items):
        f.add('<rect x="%d" y="%d" width="16" height="16" fill="%s"/>' % (x, y + i * 26 - 13, col))
        f.text(x + 24, y + i * 26 + 1, lab, 15, NAVY, "start", False)

# 67.1 dual and composite bar charts
f = Fig(940, 420)
a = Axes(f, (70, 50, 380, 300), (0, 5), (0, 4)); a.grid([], range(0, 5)); a.axes([], range(1, 5), "", "Goals", 13, False)
A = [2, 1, 3, 0, 2]; B = [1, 1, 2, 3, 1]
for i in range(5):
    rect(f, a, i + 0.15, i + 0.5, 0, A[i], BLUE); rect(f, a, i + 0.5, i + 0.85, 0, B[i], ORANGE)
    a.label(i + 0.5, 0, "M%d" % (i + 1), 0, 22, NAVY, 14)
key(f, 300, 70, [("Team A", BLUE), ("Team B", ORANGE)])
f.text(260, 405, "Dual bar chart: goals in 5 matches", 16, NAVY, "middle")
b = Axes(f, (530, 50, 270, 300), (0, 2), (0, 35)); b.grid([], range(0, 36, 5)); b.axes([], range(5, 36, 5), "", "Days", 13, False)
data = {"June": (12, 10, 8), "July": (18, 8, 5)}
for i, (m, vals) in enumerate(data.items()):
    y = 0
    for v, c in zip(vals, (ORANGE, GREY, BLUE)):
        rect(f, b, i + 0.2, i + 0.8, y, y + v, c); y += v
    b.label(i + 0.5, 0, m, 0, 22, NAVY, 14)
key(f, 825, 120, [("Sunny", ORANGE), ("Cloudy", GREY), ("Rainy", BLUE)])
f.text(665, 405, "Composite bar chart: weather", 16, NAVY, "middle")
f.save(os.path.join(OUT, "fig67-1-bar-charts.png"))

# 67.2 pie chart
f = Fig(940, 400)
cx, cy, r = 330, 200, 160
parts = [("Bus", 24, BLUE), ("Car", 15, ORANGE), ("Bike", 6, GREEN), ("Walk", 15, RED)]
ang = -90.0
for lab, n, col in parts:
    t = n / 60 * 360
    a0, a1 = math.radians(ang), math.radians(ang + t)
    large = 1 if t > 180 else 0
    f.add('<path d="M%d,%d L%.1f,%.1f A%d,%d 0 %d 1 %.1f,%.1f Z" fill="%s" fill-opacity="0.85" stroke="#FFFFFF" stroke-width="3"/>' % (cx, cy, cx + r * math.cos(a0), cy + r * math.sin(a0), r, r, large, cx + r * math.cos(a1), cy + r * math.sin(a1), col))
    am = math.radians(ang + t / 2)
    f.text(cx + r * 0.62 * math.cos(am), cy + r * 0.62 * math.sin(am) + 6, "%s %d°" % (lab, round(t)), 16, NAVY, "middle")
    ang += t
f.text(700, 130, "60 students", 18, NAVY, "middle")
f.text(700, 170, "1 student = 360° ÷ 60 = 6°", 16, GREY, "middle")
for i, (lab, n, col) in enumerate(parts):
    f.text(700, 215 + i * 30, "%s: %d × 6° = %d°" % (lab, n, n * 6), 16, col, "middle")
f.save(os.path.join(OUT, "fig67-2-pie-chart.png"))

# 67.3 pictogram
def cone(f, x, y, half=False):
    s = '<g>'
    s += '<path d="M%d,%d L%d,%d L%d,%d Z" fill="%s"/>' % (x - 13, y, x + 13, y, x, y + 34, ORANGE)
    s += '<circle cx="%d" cy="%d" r="15" fill="%s"/>' % (x, y - 6, RED)
    s += '</g>'
    if half:
        s = '<clipPath id="h%d_%d"><rect x="%d" y="%d" width="16" height="60"/></clipPath><g clip-path="url(#h%d_%d)">%s</g>' % (x, y, x - 16, y - 25, x, y, s)
    f.add(s)
f = Fig(940, 400)
days = [("Mon", 25), ("Tue", 30), ("Wed", 15), ("Thu", 40), ("Fri", 35)]
for i, (d, n) in enumerate(days):
    y = 50 + i * 62
    f.text(110, y + 16, d, 18, NAVY, "end")
    for k in range(n // 10): cone(f, 160 + k * 46, y)
    if n % 10: cone(f, 160 + (n // 10) * 46, y, True)
    f.add('<line x1="130" y1="%d" x2="400" y2="%d" stroke="#EDF2F7" stroke-width="1.5"/>' % (y + 44, y + 44))
cone(f, 600, 140); f.text(630, 162, "= 10 ice creams", 18, NAVY, "start")
cone(f, 600, 230, True); f.text(630, 252, "= 5 ice creams", 18, NAVY, "start")
f.text(600, 90, "Key", 18, GREY, "middle")
f.save(os.path.join(OUT, "fig67-3-pictogram.png"))
print("ok")
