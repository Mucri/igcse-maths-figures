"""Figures for Lesson 65 (Classifying and Interpreting Statistical Data). Run: python3 fig_l65.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(65))
os.makedirs(OUT, exist_ok=True)

def tally(f, x, y, n, h=30, gap=11):
    k = 0
    while n > 0:
        m = min(5, n)
        for i in range(min(4, m)):
            xx = x + k + i * gap
            f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (xx, y - h / 2, xx, y + h / 2, NAVY))
        if m == 5:
            f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x + k - 6, y + h / 2 - 4, x + k + 3 * gap + 6, y - h / 2 + 4, RED))
        k += 4 * gap + 22; n -= m

# 65.1 tally table
f = Fig(940, 360)
rows = [("0", 3), ("1", 6), ("2", 5), ("3", 2)]
x0, y0, cw, rh = 170, 30, (130, 330, 140), 52
X = [x0, x0 + cw[0], x0 + cw[0] + cw[1], x0 + sum(cw)]
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="#EDF2F7"/>' % (x0, y0, sum(cw), rh))
for i, h in enumerate(["Siblings", "Tally", "Frequency"]):
    f.text((X[i] + X[i + 1]) / 2, y0 + rh / 2 + 7, h, 19, NAVY, "middle")
for r, (v, n) in enumerate(rows + [("Total", 16)]):
    yy = y0 + (r + 1) * rh
    f.text((X[0] + X[1]) / 2, yy + rh / 2 + 7, v, 19, NAVY, "middle", r == 4)
    if r < 4: tally(f, X[1] + 30, yy + rh / 2, n)
    f.text((X[2] + X[3]) / 2, yy + rh / 2 + 7, str(n), 19, NAVY, "middle", r == 4)
for r in range(7):
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.5"/>' % (x0, y0 + r * rh, X[3], y0 + r * rh, GREY))
for xx in X:
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.5"/>' % (xx, y0, xx, y0 + 6 * rh, GREY))
f.save(os.path.join(OUT, "fig65-1-tally-table.png"))

# 65.2 misleading vs honest axis
f = Fig(940, 400)
data = [("2022", 52), ("2023", 54), ("2024", 57)]
for k, (box, yr, title) in enumerate([((90, 50, 330, 280), (50, 58), "Axis starts at 50"), ((560, 50, 330, 280), (0, 60), "Axis starts at 0")]):
    a = Axes(f, box, (0, 3), yr)
    step = 2 if k == 0 else 10
    a.grid([], range(yr[0], yr[1] + 1, step))
    a.axes([], range(yr[0] + step, yr[1] + 1, step), "", "Sales (thousands)", 13, False)
    for i, (lab, v) in enumerate(data):
        f.add('<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" fill="%s" fill-opacity="0.8"/>' % (a.X(i + 0.2), a.Y(v), a.X(0.6) - a.X(0), a.Y(yr[0]) - a.Y(v), BLUE))
        a.label(i + 0.5, yr[0], lab, 0, 22, NAVY, 15)
    a.label(0, yr[0], str(yr[0]), -8, 5, GREY, 13, "end")
    f.text(box[0] + box[2] / 2, 385, title, 17, RED if k == 0 else GREEN, "middle")
f.save(os.path.join(OUT, "fig65-2-misleading-axis.png"))
print("ok")
