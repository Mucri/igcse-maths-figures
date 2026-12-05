"""Figures for Lesson 2 (Sets). Run: python3 fig_l02.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(2))

def frame(f, x, y, w, h, lab="U"):
    f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="3"/>' % (x, y, w, h, NAVY))
    f.text(x + 14, y + 30, lab, 24, NAVY, "start", italic=True)

def circ(f, cx, cy, r, color, fill="none", op=0.0):
    f.add('<circle cx="%d" cy="%d" r="%d" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="3"/>' % (cx, cy, r, fill, op, color))

# Figure 2.1: Venn diagram for Worked Example 1
f = Fig(760, 470)
frame(f, 20, 20, 720, 430, "U")
circ(f, 290, 235, 160, BLUE, BLUE, 0.10); circ(f, 470, 235, 160, ORANGE, ORANGE, 0.10)
f.text(190, 80, "A", 26, BLUE, italic=True); f.text(570, 80, "B", 26, ORANGE, italic=True)
for x, y, s in [(200, 200, "8"), (215, 285, "10")]: f.text(x, y, s, 28, NAVY)
for x, y, s in [(355, 175, "2"), (405, 175, "4"), (355, 270, "6"), (405, 270, "12")]: f.text(x, y, s, 28, NAVY)
for x, y, s in [(545, 200, "1"), (545, 285, "3")]: f.text(x, y, s, 28, NAVY)
for x, y, s in [(80, 400, "5"), (130, 425, "7"), (640, 400, "9"), (690, 425, "11")]: f.text(x, y, s, 28, NAVY)
f.save(os.path.join(OUT, "fig2-1-venn-example.png"))

# Figure 2.2: four shaded regions
f = Fig(900, 620)
defs = []
panels = [(0, 0, "A ∩ B"), (450, 0, "A ∪ B"), (0, 310, "A′"), (450, 310, "A ∩ B′")]
for k, (ox, oy, lab) in enumerate(panels):
    x, y, w, h = ox + 20, oy + 15, 410, 240
    ca, cb, cy, r = x + 160, x + 250, y + 125, 95
    f.add('<clipPath id="ca%d"><circle cx="%d" cy="%d" r="%d"/></clipPath>' % (k, ca, cy, r))
    if k == 0:
        f.add('<circle cx="%d" cy="%d" r="%d" fill="%s" fill-opacity="0.55" clip-path="url(#ca%d)"/>' % (cb, cy, r, BLUE, k))
    elif k == 1:
        f.add('<g opacity="0.55"><circle cx="%d" cy="%d" r="%d" fill="%s"/><circle cx="%d" cy="%d" r="%d" fill="%s"/></g>' % (ca, cy, r, BLUE, cb, cy, r, BLUE))
    elif k == 2:
        f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" fill-opacity="0.55"/>' % (x, y, w, h, BLUE))
        f.add('<circle cx="%d" cy="%d" r="%d" fill="#ffffff"/>' % (ca, cy, r))
    else:
        f.add('<circle cx="%d" cy="%d" r="%d" fill="%s" fill-opacity="0.55"/>' % (ca, cy, r, BLUE))
        f.add('<circle cx="%d" cy="%d" r="%d" fill="#ffffff" clip-path="url(#ca%d)"/>' % (cb, cy, r, k))
    frame(f, x, y, w, h, "U")
    circ(f, ca, cy, r, NAVY); circ(f, cb, cy, r, NAVY)
    f.text(ca - 70, y + 40, "A", 22, NAVY, italic=True); f.text(cb + 70, y + 40, "B", 22, NAVY, italic=True)
    f.text(x + w / 2, y + h + 34, lab, 24, ORANGE)
f.save(os.path.join(OUT, "fig2-2-shaded-regions.png"))

# Figure 2.3: three-set Venn diagram for Worked Example 4
f = Fig(760, 600)
frame(f, 20, 20, 720, 560, "U")
T, C, J = (300, 220), (460, 220), (380, 360)
r = 150
circ(f, *T, r, BLUE, BLUE, 0.08); circ(f, *C, r, ORANGE, ORANGE, 0.08); circ(f, *J, r, GREEN, GREEN, 0.08)
f.text(170, 85, "T", 26, BLUE, italic=True); f.text(590, 85, "C", 26, ORANGE, italic=True); f.text(380, 545, "J", 26, GREEN, italic=True)
vals = [(240, 195, "10"), (520, 195, "6"), (380, 450, "7"), (380, 170, "5"), (300, 320, "2"), (460, 320, "3"), (380, 270, "3")]
for x, y, s in vals: f.text(x, y, s, 30, NAVY)
f.text(660, 545, "4", 30, NAVY)
f.save(os.path.join(OUT, "fig2-3-three-set-venn.png"))
print("figures written to", OUT)
