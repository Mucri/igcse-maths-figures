"""Figures for Lesson 61 (Introduction to Probability). Run: python3 fig_l61.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(61))
os.makedirs(OUT, exist_ok=True)

# 61.1 probability scale
f = Fig(940, 300)
x0, x1, y = 90, 850, 150
f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="4"/>' % (x0, y, x1, y, NAVY))
for t, lab, word, col in [(0, "0", "Impossible", RED), (0.25, "¼", "Unlikely", ORANGE), (0.5, "½", "Even chance", BLUE), (0.75, "¾", "Likely", GREEN), (1, "1", "Certain", GREEN)]:
    x = x0 + t * (x1 - x0)
    f.add('<line x1="%.0f" y1="%d" x2="%.0f" y2="%d" stroke="%s" stroke-width="3"/>' % (x, y - 14, x, y + 14, NAVY))
    f.text(x, y + 44, lab, 22, NAVY, "middle"); f.text(x, y - 30, word, 17, col, "middle")
f.text(x0, y + 80, "0%", 15, GREY, "middle"); f.text((x0 + x1) / 2, y + 80, "0.5 = 50%", 15, GREY, "middle"); f.text(x1, y + 80, "100%", 15, GREY, "middle")
for t, s in [(0.0, "red ball from a bag of blue balls"), (0.5, "heads on a fair coin"), (1.0, "a number less than 7 on a dice")]:
    x = x0 + t * (x1 - x0)
    f.text(min(max(x, 200), 740), 50, s, 15, GREY, "middle")
    f.add('<line x1="%.0f" y1="60" x2="%.0f" y2="%d" stroke="%s" stroke-width="1.5" stroke-dasharray="4,4"/>' % (min(max(x, 200), 740), x, y - 52, GREY))
f.save(os.path.join(OUT, "fig61-1-probability-scale.png"))

# 61.2 Venn diagram
f = Fig(940, 400)
f.add('<rect x="170" y="30" width="600" height="330" fill="none" stroke="%s" stroke-width="3"/>' % NAVY)
f.text(190, 62, "U", 20, NAVY, "start"); f.text(750, 345, "30 students", 15, GREY, "end")
f.add('<circle cx="390" cy="195" r="125" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="3"/>' % (BLUE, BLUE))
f.add('<circle cx="550" cy="195" r="125" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="3"/>' % (ORANGE, ORANGE))
f.text(300, 75, "F (football)", 18, BLUE, "middle"); f.text(650, 75, "B (basketball)", 18, ORANGE, "middle")
f.text(340, 205, "12", 26, NAVY, "middle"); f.text(470, 205, "5", 26, NAVY, "middle"); f.text(600, 205, "8", 26, NAVY, "middle")
f.text(230, 335, "5", 26, NAVY, "middle")
f.save(os.path.join(OUT, "fig61-2-venn.png"))
print("ok")
