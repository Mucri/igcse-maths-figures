"""Figures for Lesson 15 (Time and Money). Run: python3 fig_l15.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(15))

# Figure 15.1: analogue clock at 3.45 and the same time on 12-hour and 24-hour clocks
f = Fig(900, 400)
cx, cy, R = 200, 200, 160
f.add('<circle cx="%d" cy="%d" r="%d" fill="#ffffff" stroke="%s" stroke-width="5"/>' % (cx, cy, R, NAVY))
for k in range(60):
    a = math.radians(k * 6)
    r1 = R - (18 if k % 5 == 0 else 9)
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"/>' % (cx + r1 * math.sin(a), cy - r1 * math.cos(a), cx + (R - 3) * math.sin(a), cy - (R - 3) * math.cos(a), NAVY, 3 if k % 5 == 0 else 1.2))
for h in range(1, 13):
    a = math.radians(h * 30)
    f.text(cx + (R - 42) * math.sin(a), cy - (R - 42) * math.cos(a) + 9, str(h), 26, NAVY, halo=False)
hours, mins = 3, 45
ha = math.radians((hours + mins / 60) * 30); ma = math.radians(mins * 6)
f.add('<line x1="%d" y1="%d" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="9" stroke-linecap="round"/>' % (cx, cy, cx + 82 * math.sin(ha), cy - 82 * math.cos(ha), NAVY))
f.add('<line x1="%d" y1="%d" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % (cx, cy, cx + 100 * math.sin(ma), cy - 100 * math.cos(ma), ORANGE))
f.add('<circle cx="%d" cy="%d" r="8" fill="%s"/>' % (cx, cy, NAVY))
tx = 430
f.text(tx, 80, "Hour hand between 3 and 4,", 21, NAVY, "start")
f.text(tx, 110, "minute hand on 9 (45 minutes past)", 21, ORANGE, "start")
f.text(tx, 180, "Morning:   3.45 a.m.  =  03 45", 22, BLUE, "start")
f.text(tx, 225, "Afternoon: 3.45 p.m.  =  15 45", 22, GREEN, "start")
f.text(tx, 290, "24-hour clock: add 12 to p.m. hours", 19, NAVY, "start", bold=False)
f.text(tx, 320, "(but 12.30 p.m. = 12 30 and 12.30 a.m. = 00 30)", 19, NAVY, "start", bold=False)
f.save(os.path.join(OUT, "fig15-1-clock.png"))

# Figure 15.2: time zones on one time line
f = Fig(900, 330)
x0, x1 = 60, 840
rows = [("Santiago", 12, GREEN), ("Cairo", 17, BLUE), ("Tokyo", 24, RED)]
X = lambda t: x0 + t / 24 * (x1 - x0)
for k, (city, t, col) in enumerate(rows):
    y = 80 + k * 85
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x0, y, x1, y, "#A0AEC0"))
    for h in range(0, 25, 6):
        f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#A0AEC0" stroke-width="2"/>' % (X(h), y - 8, X(h), y + 8))
        f.text(X(h), y + 30, "%02d 00" % (h % 24), 16, "#4A5568", bold=False)
    f.text(x0, y - 18, city, 21, col, "start")
    f.add('<circle cx="%.1f" cy="%d" r="11" fill="%s"/>' % (X(t), y, col))
    lab = {12: "12 00 (noon)", 17: "17 00 (5 p.m.)", 24: "00 00 (midnight)"}[t]
    f.text(X(t) - 16, y - 18, lab, 19, col, "end")
f.text(450, 318, "At the same moment: Cairo is 5 h ahead of Santiago; Tokyo is 7 h ahead of Cairo", 19, NAVY)
f.save(os.path.join(OUT, "fig15-2-time-zones.png"))
print("figures written to", OUT)
