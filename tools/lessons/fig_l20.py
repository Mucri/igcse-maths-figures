"""Figures for Lesson 20 (Algebraic Fractions). Run: python3 fig_l20.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(20))

from PIL import ImageFont
_FONTS = {}
def tw(s, size, bold=True):
    """Text width in pixels (Liberation Sans, measured with PIL)."""
    key = (size, bold)
    if key not in _FONTS:
        _FONTS[key] = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf" % ("Bold" if bold else "Regular"), size)
    return _FONTS[key].getlength(s)

def frac_w(num, den, size):
    return max(tw(num, size), tw(den, size)) + 16

def frac(f, x, y, num, den, size=26, color=NAVY, strike_num=None, strike_den=None):
    """Stacked fraction centred at x; the fraction bar is at height y. strike_*: substring crossed out in red."""
    w = frac_w(num, den, size)
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.5"/>' % (x - w / 2, y, x + w / 2, y, color))
    yn, yd = y - 10, y + size + 2
    f.text(x, yn, num, size, color)
    f.text(x, yd, den, size, color)
    for s, txt, base in ((strike_num, num, yn), (strike_den, den, yd)):
        if s:
            i = txt.index(s)
            x0 = x - tw(txt, size) / 2 + tw(txt[:i], size)
            mid = base - size * 0.36
            f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3.5"/>' % (x0 - 2, mid + size * 0.38, x0 + tw(s, size) + 2, mid - size * 0.38, RED))
    return w

def row(f, cx, y, items, gap=16, anchor="middle"):
    """Lay out items left to right; y is the fraction-bar height. Items: ("t", text, size, color) or
    ("f", num, den, size, color[, strike_num, strike_den]). Returns the list of item centre x positions."""
    ws = [tw(it[1], it[2]) if it[0] == "t" else frac_w(it[1], it[2], it[3]) for it in items]
    total = sum(ws) + gap * (len(items) - 1)
    x = cx - total / 2 if anchor == "middle" else cx
    centres = []
    for it, w in zip(items, ws):
        c = x + w / 2
        if it[0] == "t":
            f.text(c, y + it[2] * 0.36, it[1], it[2], it[3])
        else:
            frac(f, c, y, *it[1:])
        centres.append(c)
        x += w + gap
    return centres

# Figure 20.1: cancel factors, not terms
f = Fig(900, 380)
f.add('<rect x="15" y="15" width="545" height="350" rx="14" fill="#EAF7EF" stroke="%s" stroke-width="2.5"/>' % GREEN)
f.add('<rect x="575" y="15" width="310" height="350" rx="14" fill="#FDECEA" stroke="%s" stroke-width="2.5"/>' % RED)
f.text(287, 52, "Right: factorise, then cancel a common FACTOR", 20, GREEN)
row(f, 287, 160, [("f", "x² − 2x", "x² − 5x + 6", 24, NAVY), ("t", "=", 26, NAVY),
                  ("f", "x(x − 2)", "(x − 2)(x − 3)", 24, NAVY, "(x − 2)", "(x − 2)"), ("t", "=", 26, NAVY),
                  ("f", "x", "x − 3", 24, GREEN)], gap=12)
f.text(287, 270, "(x − 2) multiplies the whole top and the", 19, NAVY, bold=False)
f.text(287, 298, "whole bottom, so it can be divided out.", 19, NAVY, bold=False)
f.text(287, 340, "Check with x = 5:  15/6 = 2.5  and  5/2 = 2.5 ✓", 19, GREEN)
f.text(730, 52, "Wrong: cancelling a TERM", 20, RED)
row(f, 730, 160, [("f", "x + 3", "x", 28, NAVY, "x", "x"), ("t", "≠", 30, RED), ("t", "3", 30, RED)], gap=22)
f.text(730, 270, "x is added in the top; it is", 19, NAVY, bold=False)
f.text(730, 298, "not a factor of the top.", 19, NAVY, bold=False)
f.text(730, 340, "x = 1:  4/1 = 4, not 3 ✗", 19, RED)
f.save(os.path.join(OUT, "fig20-1-cancel-factors.png"))

# Figure 20.2: dividing algebraic fractions
f = Fig(900, 300)
f.text(450, 40, "To divide, multiply by the reciprocal of the second fraction", 22, NAVY)
c = row(f, 450, 140, [("f", "3a", "4", 30, NAVY), ("t", "÷", 30, NAVY), ("f", "9a", "10", 30, NAVY), ("t", "=", 30, NAVY),
                      ("f", "3a", "4", 30, NAVY), ("t", "×", 30, NAVY), ("f", "10", "9a", 30, ORANGE), ("t", "=", 30, NAVY),
                      ("f", "30a", "36a", 30, NAVY), ("t", "=", 30, NAVY), ("f", "5", "6", 32, GREEN)], gap=22)
f.text(c[6], 232, "flip the", 18, ORANGE, bold=False); f.text(c[6], 255, "second fraction", 18, ORANGE, bold=False)
f.text(c[8], 232, "multiply", 18, GREY, bold=False); f.text(c[8], 255, "across", 18, GREY, bold=False)
f.text(c[10], 232, "cancel the", 18, GREEN, bold=False); f.text(c[10], 255, "factor 6a", 18, GREEN, bold=False)
f.save(os.path.join(OUT, "fig20-2-dividing.png"))

# Figure 20.3: adding over a common denominator
f = Fig(900, 500)
f.text(450, 40, "Adding: write both fractions over the common denominator (x − 2)(x − 3)", 21, NAVY)
c = row(f, 40, 130, [("f", "1", "x − 2", 26, NAVY), ("t", "+", 28, NAVY), ("f", "x + 1", "x − 3", 26, NAVY), ("t", "=", 28, NAVY),
                     ("f", "1 × (x − 3)", "(x − 2)(x − 3)", 26, BLUE), ("t", "+", 28, NAVY),
                     ("f", "(x + 1)(x − 2)", "(x − 3)(x − 2)", 26, ORANGE)], gap=16, anchor="start")
f.text(c[4], 215, "× (x − 3) top and bottom", 17, BLUE, bold=False)
f.text(c[6], 215, "× (x − 2) top and bottom", 17, ORANGE, bold=False)
row(f, 40, 290, [("t", "=", 28, NAVY), ("f", "(x − 3) + (x + 1)(x − 2)", "(x − 2)(x − 3)", 26, NAVY), ("t", "=", 28, NAVY),
                 ("f", "x − 3 + x² − x − 2", "(x − 2)(x − 3)", 26, NAVY)], gap=16, anchor="start")
row(f, 40, 420, [("t", "=", 28, NAVY), ("f", "x² − 5", "(x − 2)(x − 3)", 28, GREEN)], gap=16, anchor="start")
f.text(600, 415, "x² − 5 has no factor (x − 2) or (x − 3),", 19, NAVY, bold=False)
f.text(600, 443, "so this is the simplest form.", 19, NAVY, bold=False)
f.save(os.path.join(OUT, "fig20-3-adding.png"))
print("figures written to", OUT)
