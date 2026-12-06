"""Figures for Lesson 46 (Units of Measure). Run: python3 fig_l46.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(46))
os.makedirs(OUT, exist_ok=True)
def box(f, x, y, w, h, t, c):
    f.add('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="2.5"/>' % (x, y, w, h, c, c))
    f.text(x + w / 2, y + h / 2 + 8, t, 22, NAVY)
def arr(f, x1, x2, y, t, c, up=True):
    f.add('<path d="M%d,%d L%d,%d" stroke="%s" stroke-width="2.5" marker-end="url(#ah%s)"/>' % (x1, y, x2, y, c, c.strip("#")))
    f.text((x1 + x2) / 2, y - 9 if up else y + 24, t, 17, c)
def markers(f, cols):
    f.add("<defs>" + "".join('<marker id="ah%s" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="%s"/></marker>' % (c.strip("#"), c) for c in cols) + "</defs>")

# 46.1 conversion ladders
f = Fig(940, 400); markers(f, [ORANGE, BLUE])
rows = [("Length", ["km", "m", "cm", "mm"], ["× 1000", "× 100", "× 10"], 40),
        ("Mass", ["kg", "g"], ["× 1000"], 165),
        ("Capacity", ["l", "ml"], ["× 1000"], 290)]
for name, units, facs, y in rows:
    f.text(70, y + 40, name, 20, NAVY)
    for i, u in enumerate(units):
        x = 160 + i * 200; box(f, x, y + 8, 110, 50, u, GREEN if name == "Length" else (BLUE if name == "Mass" else ORANGE))
        if i < len(units) - 1:
            arr(f, x + 116, x + 194, y + 22, facs[i], ORANGE, True)
            arr(f, x + 194, x + 116, y + 48, facs[i].replace("×", "÷"), BLUE, False)
f.text(640, 230, "big unit → small unit: multiply", 18, ORANGE, "start")
f.text(640, 262, "small unit → big unit: divide", 18, BLUE, "start")
f.save(os.path.join(OUT, "fig46-1-conversion-ladders.png"))

# 46.2 area and volume of 1 cm
f = Fig(940, 410)
x0, y0, s = 70, 60, 22
for i in range(11):
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="%s"/>' % (x0 + i * s, y0, x0 + i * s, y0 + 10 * s, BLUE, 3 if i in (0, 10) else 1))
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="%s"/>' % (x0, y0 + i * s, x0 + 10 * s, y0 + i * s, BLUE, 3 if i in (0, 10) else 1))
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" fill-opacity="0.5"/>' % (x0, y0, s, s, ORANGE))
f.text(x0 + 5 * s, y0 - 14, "1 cm = 10 mm", 18)
f.text(x0 + 5 * s, y0 + 10 * s + 34, "1 cm² = 10 × 10 = 100 mm²", 18)
f.text(x0 + 5 * s, y0 + 10 * s + 60, "(each small square is 1 mm²)", 16, GREY)
# cube 10 cm = 1 litre
cx, cy, a, d = 470, 120, 170, 70
F = [(cx, cy), (cx + a, cy), (cx + a, cy + a), (cx, cy + a)]
f.add('<polygon points="%s" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="3"/>' % (" ".join("%d,%d" % p for p in F), GREEN, GREEN))
f.add('<polygon points="%d,%d %d,%d %d,%d %d,%d" fill="%s" fill-opacity="0.22" stroke="%s" stroke-width="3"/>' % (cx, cy, cx + d, cy - d * 0.6, cx + a + d, cy - d * 0.6, cx + a, cy, GREEN, GREEN))
f.add('<polygon points="%d,%d %d,%d %d,%d %d,%d" fill="%s" fill-opacity="0.3" stroke="%s" stroke-width="3"/>' % (cx + a, cy, cx + a + d, cy - d * 0.6, cx + a + d, cy + a - d * 0.6, cx + a, cy + a, GREEN, GREEN))
f.add('<rect x="%d" y="%d" width="17" height="17" fill="%s"/>' % (cx + 4, cy + a - 21, ORANGE))
f.text(cx + a / 2, cy + a + 30, "10 cm", 18); f.text(cx + a + d + 14, cy + a / 2 - 20, "10 cm", 18, NAVY, "start")
f.text(cx + a / 2 + 30, cy - d * 0.6 - 14, "10 cm", 18)
f.text(cx + 120, cy + a + 62, "10 × 10 × 10 = 1000 cm³ = 1 litre", 18)
f.text(cx + 120, cy + a + 88, "small orange cube: 1 cm³ = 1 ml", 16, ORANGE)
f.save(os.path.join(OUT, "fig46-2-area-volume.png"))
print("ok")
