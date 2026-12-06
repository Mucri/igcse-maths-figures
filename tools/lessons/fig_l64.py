"""Figures for Lesson 64 (Conditional Probability). Run: python3 fig_l64.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
from fig_l63 import tree
OUT = os.path.join(HERE, "..", "..", folder(64))
os.makedirs(OUT, exist_ok=True)

# 64.1 Venn diagram, B shaded
f = Fig(940, 400)
f.add('<rect x="170" y="30" width="600" height="330" fill="none" stroke="%s" stroke-width="3"/>' % NAVY)
f.text(190, 62, "U", 20, NAVY, "start"); f.text(750, 345, "50 students", 15, GREY, "end")
f.add('<circle cx="550" cy="195" r="125" fill="%s" fill-opacity="0.35" stroke="%s" stroke-width="3"/>' % (ORANGE, ORANGE))
f.add('<circle cx="390" cy="195" r="125" fill="none" stroke="%s" stroke-width="3"/>' % BLUE)
f.text(300, 75, "F (football)", 18, BLUE, "middle"); f.text(650, 75, "B (basketball)", 18, ORANGE, "middle")
f.text(340, 205, "10", 26, NAVY, "middle"); f.text(470, 205, "10", 26, NAVY, "middle"); f.text(610, 205, "20", 26, NAVY, "middle")
f.text(230, 335, "10", 26, NAVY, "middle")
f.text(470, 390, "Given B: only the 30 students in the shaded circle count", 16, ORANGE, "middle")
f.save(os.path.join(OUT, "fig64-1-venn-given.png"))

# 64.2 tree, apples without replacement
f = Fig(860, 400)
tree(f, 40, 50, 320, ("R", "G"), ("5/8", "3/8"), (("4/7", "3/7"), ("5/7", "2/7")),
     ["RR: 5/8 × 4/7 = 20/56", "RG: 5/8 × 3/7 = 15/56", "GR: 3/8 × 5/7 = 15/56", "GG: 3/8 × 2/7 = 6/56"], "First apple", "Second apple", (RED, GREEN))
f.text(430, 392, "5 red and 3 green apples, without replacement", 17, NAVY, "middle")
f.save(os.path.join(OUT, "fig64-2-tree.png"))
print("ok")
