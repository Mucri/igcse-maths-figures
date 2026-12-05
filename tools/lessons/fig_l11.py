"""Figures for Lesson 11 (Ratio and Proportion). Run: python3 fig_l11.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(11))

# Figure 11.1: bar model for dividing 60 in the ratio 2 : 3
f = Fig(900, 330)
x0, w, y = 100, 140, 120
for k in range(5):
    col = BLUE if k < 2 else ORANGE
    f.add('<rect x="%d" y="%d" width="%d" height="70" fill="%s" fill-opacity="0.2" stroke="%s" stroke-width="3"/>' % (x0 + k * w, y, w, col, col))
    f.text(x0 + k * w + w / 2, y + 45, "12", 26, NAVY)
f.add('<path d="M%d,%d l0,-14 l%d,0 l0,14" fill="none" stroke="%s" stroke-width="2.5"/>' % (x0, y - 12, 5 * w, NAVY))
f.text(x0 + 2.5 * w, y - 36, "total 60 = 5 equal parts, so 1 part = 60 ÷ 5 = 12", 21, NAVY)
for a, b, col, lab, sub in [(0, 2, BLUE, "first share: 2 × 12 = 24", "2/5 of 60"), (2, 5, ORANGE, "second share: 3 × 12 = 36", "3/5 of 60")]:
    f.add('<path d="M%d,%d l0,14 l%d,0 l0,-14" fill="none" stroke="%s" stroke-width="2.5"/>' % (x0 + a * w + 4, y + 82, (b - a) * w - 8, col))
    f.text(x0 + (a + b) / 2 * w, y + 130, lab, 21, col)
    f.text(x0 + (a + b) / 2 * w, y + 160, sub, 19, col, bold=False)
f.save(os.path.join(OUT, "fig11-1-bar-model.png"))

# Figure 11.2: comparing two paint mixes with unitary ratios
f = Fig(900, 370)
def mix(y, name, red, white, unit):
    s = 48; x = 230
    f.text(30, y + 38, name, 22, NAVY, "start")
    for k in range(red):
        f.add('<rect x="%d" y="%d" width="%d" height="56" fill="%s" stroke="#ffffff" stroke-width="3"/>' % (x + k * s, y, s, RED))
    for k in range(white):
        f.add('<rect x="%d" y="%d" width="%d" height="56" fill="#F8FAFC" stroke="#A0AEC0" stroke-width="2"/>' % (x + (red + k) * s, y, s))
    f.text(x, y + 88, "red : white = %d : %d" % (red, white), 19, NAVY, "start")
    f.text(x + 172, y + 88, "= 1 : %s" % unit, 19, ORANGE, "start")
mix(40, "Summer pink", 2, 3, "1.5")
mix(180, "Spring pink", 5, 7, "1.4")
f.text(450, 340, "More white for each litre of red (1.5 > 1.4), so summer pink is lighter", 20, NAVY)
f.save(os.path.join(OUT, "fig11-2-unitary-ratios.png"))
print("figures written to", OUT)
