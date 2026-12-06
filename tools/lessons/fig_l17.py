"""Figures for Lesson 17 (Surds). Run: python3 fig_l17.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(17))

# Figure 17.1: spiral of right-angled triangles (legs 1) giving lengths sqrt2, sqrt3, ..., 3
pts = [(1.0, 0.0)]
for k in range(1, 9):
    x, y = pts[-1]
    r = math.hypot(x, y)
    pts.append((x - y / r, y + x / r))      # add a unit step perpendicular to OP_k (anticlockwise)
xs = [0] + [p[0] for p in pts]; ys = [0] + [p[1] for p in pts]
S = 105                                      # pixels per unit
minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
W, H = 900, 560
ox = 470 - (minx + maxx) / 2 * S
oy = 300 + (miny + maxy) / 2 * S
P = lambda x, y: (ox + x * S, oy - y * S)
f = Fig(W, H)
O = P(0, 0)
for k in range(len(pts) - 1):
    a, b = P(*pts[k]), P(*pts[k + 1])
    fill = "#EBF4FF" if k % 2 == 0 else "#F4F7F9"
    f.add('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s" stroke="%s" stroke-width="2"/>' % (O[0], O[1], a[0], a[1], b[0], b[1], fill, GREY))
    # right-angle mark at a
    ux, uy = (O[0] - a[0]), (O[1] - a[1]); n = math.hypot(ux, uy); ux, uy = ux / n * 12, uy / n * 12
    vx, vy = (b[0] - a[0]), (b[1] - a[1]); n = math.hypot(vx, vy); vx, vy = vx / n * 12, vy / n * 12
    f.add('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="1.6"/>' % (a[0] + ux, a[1] + uy, a[0] + ux + vx, a[1] + uy + vy, a[0] + vx, a[1] + vy, GREY))
    # the outer leg has length 1
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    dx, dy = m[0] - O[0], m[1] - O[1]; n = math.hypot(dx, dy)
    f.text(m[0] + dx / n * 18, m[1] + dy / n * 18 + 6, "1", 16, GREY, bold=False)
labels = {2: "√2", 3: "√3", 4: "√4 = 2", 5: "√5", 6: "√6", 7: "√7", 8: "√8 = 2√2", 9: "√9 = 3"}
f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3"/>' % (O[0], O[1], P(*pts[0])[0], P(*pts[0])[1], NAVY))
f.text((O[0] + P(*pts[0])[0]) / 2, O[1] + 24, "1", 18, NAVY)
for k in range(1, len(pts)):
    q = P(*pts[k])
    n = k + 1
    col = GREEN if n in (4, 9) else ORANGE
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3.5"/>' % (O[0], O[1], q[0], q[1], col))
    dx, dy = q[0] - O[0], q[1] - O[1]; r = math.hypot(dx, dy)
    t = 0.62
    lx, ly = O[0] + dx * t, O[1] + dy * t
    # push the label a little off the line, on the anticlockwise side
    nx, ny = dy / r, -dx / r
    f.text(lx - nx * 16, ly - ny * 16 + 7, labels[n], 19, col)
f.add('<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (O[0], O[1], NAVY))
f.text(O[0] + 14, O[1] + 24, "O", 18, NAVY, "start", italic=True)
f.text(450, 34, "Each new triangle has legs √n and 1, so its hypotenuse is √(n + 1)", 20, NAVY)
f.text(450, H - 16, "Orange lengths are surds (irrational); green lengths are whole numbers", 18, GREY, bold=False)
f.save(os.path.join(OUT, "fig17-1-root-spiral.png"))

# Figure 17.2: grid for (3 - sqrt2)(3 + sqrt2): the surd terms cancel
f = Fig(700, 395)
x0, y0, cw, ch = 140, 80, 170, 90
heads_c = ["3", "+√2"]; heads_r = ["3", "−√2"]
cells = [["9", "+3√2"], ["−3√2", "−2"]]
f.text(x0 - 60, y0 - 20, "×", 30, NAVY)
for j, h in enumerate(heads_c):
    f.text(x0 + cw * j + cw / 2, y0 - 22, h, 28, BLUE)
for i, h in enumerate(heads_r):
    f.text(x0 - 60, y0 + ch * i + ch / 2 + 10, h, 28, BLUE)
for i in range(2):
    for j in range(2):
        surd = "√" in cells[i][j]
        f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" stroke="%s" stroke-width="2.5"/>' % (x0 + cw * j, y0 + ch * i, cw, ch, "#FFF4E6" if surd else "#EAF7EF", NAVY))
        f.text(x0 + cw * j + cw / 2, y0 + ch * i + ch / 2 + 11, cells[i][j], 30, ORANGE if surd else GREEN)
f.text(495, 160, "the surd", 21, ORANGE, "start")
f.text(495, 188, "terms cancel", 21, ORANGE, "start")
f.text(350, 315, "(3 − √2)(3 + √2) = 9 + 3√2 − 3√2 − 2 = 7", 27, NAVY)
f.text(350, 360, "In general (a − √b)(a + √b) = a² − b, with no surd left", 21, GREY, bold=False)
f.save(os.path.join(OUT, "fig17-2-conjugate-grid.png"))
print("figures written to", OUT)
