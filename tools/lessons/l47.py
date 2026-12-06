import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 47
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 47.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="5.2", name="Area and perimeter", page="25 (Core) and 49 (Extended)",
    core=[("Carry out calculations involving the perimeter and area of a rectangle, triangle, parallelogram and trapezium.",
           "Except for area of a triangle, formulas are not given.")],
    ext=[("Same as Core.", "")],
    extra_note="C5.2 and E5.2 have the same wording. You must learn the rectangle, parallelogram and trapezium formulas.")],
    p("You need Lesson 46 (units of length and area) and Lesson 22 (solving linear equations, for working backwards). You should also know:") +
    ul(["the names of the quadrilaterals and their properties (Lesson 38)", "that a perpendicular height meets the base at 90°"]))

intro = card(h2("Introduction") +
    p("How much fencing goes around a field, and how much seed covers it? The first question is about <strong>perimeter</strong>, the total distance around the outside of a shape. The second is about <strong>area</strong>, the amount of surface inside it.") +
    p("In this lesson you will find perimeters, learn the area formulas for rectangles, triangles, parallelograms and trapeziums, see why they work, and use them backwards to find a missing length."))

s1 = card(h2("1. Perimeter") +
    p("To find a perimeter, add the lengths of all the sides. Units are units of length (mm, cm, m, km).") +
    formula("rectangle: P = 2(l + w)") +
    worked(1, p("(a) A rectangle has a length of 8 cm and a width of 5 cm. Find its perimeter. (b) A rectangle has perimeter 30 cm and length 9 cm. Find its width."),
           p("(a) P = 2(8 + 5) = 2 × 13 = <strong>26 cm</strong>.") +
           p("(b) 2(9 + w) = 30, so 9 + w = 15 and w = <strong>6 cm</strong>.") +
           p("Check (b): 9 + 6 + 9 + 6 = 30 ✓.", "color:#4A5568;")) +
    note("Take care", "If some sides are not labelled, work them out from the others before you add. Count every side once."))

s2 = card(h2("2. Area of Rectangles and Triangles") +
    fig("fig47-1-four-shapes.png", 1, "The four area formulas. The height h is always perpendicular to the base.",
        "Four shapes. A rectangle with length 8 cm and width 5 cm: area is l times w. A triangle with base 6 cm and a dashed perpendicular height of 4 cm: area is one half times b times h. A parallelogram with base b and perpendicular height h: area is b times h. A trapezium with parallel sides a and b and perpendicular height h: area is one half times a plus b, times h.", 760) +
    formula("rectangle: A = l × w &nbsp;&nbsp;&nbsp; triangle: A = ½ × b × h", "The triangle formula is given in the exam; the others are not.") +
    worked(2, p("(a) Find the area of the rectangle in Figure 47.1. (b) A triangle has a base of 6 cm and a height of 4 cm. Find its area. (c) A triangle has area 30 cm² and base 12 cm. Find its height."),
           p("(a) A = 8 × 5 = <strong>40 cm²</strong>. &nbsp;(b) A = ½ × 6 × 4 = <strong>12 cm²</strong>.") +
           p("(c) ½ × 12 × h = 30, so 6h = 30 and h = <strong>5 cm</strong>.") +
           p("Check (b): the triangle is half of a 6 cm × 4 cm rectangle, 24 ÷ 2 = 12 ✓.", "color:#4A5568;")) +
    note("Take care", "The height must be <strong>perpendicular</strong> to the base. Do not use a sloping side as the height."))

s3 = card(h2("3. Area of Parallelograms and Trapeziums") +
    fig("fig47-2-why-formulas.png", 2, "Left: cut a triangle off a parallelogram and move it to make a rectangle. Right: a diagonal splits a trapezium into two triangles.",
        "Left: a green parallelogram; an orange triangle at the left end is moved to the right end to make a rectangle with the same base b and height h. Right: a trapezium with parallel sides a on top and b at the bottom is split by a diagonal into an orange triangle with base a and a blue triangle with base b, both with height h.", 720) +
    formula("parallelogram: A = b × h &nbsp;&nbsp;&nbsp; trapezium: A = ½(a + b)h",
            "a and b are the parallel sides; h is the perpendicular distance between them.") +
    worked(3, p("(a) A parallelogram has a base of 10 cm and a height of 7 cm. Find its area. (b) A trapezium has parallel sides of 8 cm and 5 cm, with a perpendicular height of 3 cm. Find its area."),
           p("(a) A = 10 × 7 = <strong>70 cm²</strong>.") +
           p("(b) A = ½ × (8 + 5) × 3 = ½ × 13 × 3 = <strong>19.5 cm²</strong>.") +
           p("Check (b): the trapezium is between a 5 × 3 rectangle (15) and an 8 × 3 rectangle (24) ✓.", "color:#4A5568;")) +
    worked(4, p("A trapezium has area 54 cm², height 6 cm and one parallel side of 7 cm. Find the other parallel side."),
           p("½(7 + b) × 6 = 54, so 3(7 + b) = 54, 7 + b = 18 and b = <strong>11 cm</strong>.") +
           p("Check: ½ × 18 × 6 = 54 ✓.", "color:#4A5568;")))

s4 = card(h2("4. Problems with Units") +
    p("Make sure all lengths are in the <strong>same unit</strong> before multiplying, and give area in square units.") +
    worked(5, p("A rectangular floor is 4.5 m long and 320 cm wide. Tiles cost $18 per m². Find (a) the area in m², (b) the cost of tiling the floor."),
           p("(a) 320 cm = 3.2 m. Area = 4.5 × 3.2 = <strong>14.4 m²</strong>.") +
           p("(b) Cost = 14.4 × 18 = <strong>$259.20</strong>.") +
           p("Check: 450 cm × 320 cm = 144 000 cm² = 14.4 m² ✓ (divide by 10 000).", "color:#4A5568;")) +
    note("Take care", "Area units are squared (cm², m²). A common slip is to multiply 4.5 m by 320 cm and write 1440."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The area of a parallelogram is base × sloping side.&rdquo;",
     "Use the <strong>perpendicular height</strong>, not the sloping side. The sloping side is longer, so it gives an area that is too big."),
    ("&ldquo;Perimeter and area are measured in the same units.&rdquo;",
     "Perimeter is a length (cm, m). Area is measured in <strong>square</strong> units (cm², m²).")])

apps = applications([
    ("Building and decorating", "Painters and tilers find wall and floor areas to buy the right amount of paint or tiles."),
    ("Farming and gardening", "Fencing needs the perimeter of a field; fertiliser and seed depend on its area."),
    ("Land and property", "Plots are often trapeziums or made of triangles; their areas set the price."),
    ("Design and manufacturing", "Material is cut from sheets, so designers minimise wasted area.")])

summ = summary([
    "Perimeter = total length around the outside; rectangle P = 2(l + w).",
    "Rectangle A = l × w; triangle A = ½bh (given in the exam).",
    "Parallelogram A = bh; trapezium A = ½(a + b)h, with a and b the parallel sides.",
    "Height is always perpendicular to the base.",
    "Use the same units throughout; area is in square units. To find a missing length, set up an equation."])

prac = practice([
    (p("A rectangle has a length of 12 cm and a width of 7 cm. Find its perimeter and area."),
     "P = 2(12 + 7) = <strong>38 cm</strong>; A = 12 × 7 = <strong>84 cm²</strong>"),
    (p("A triangle has a base of 8 cm and a height of 5 cm. Calculate its area."),
     "½ × 8 × 5 = <strong>20 cm²</strong>"),
    (p("A parallelogram has a base of 15 cm and a height of 9 cm. Find its area."),
     "15 × 9 = <strong>135 cm²</strong>"),
    (p("A trapezium has parallel sides of 10 cm and 6 cm, with a height of 4 cm. Find its area."),
     "½ × (10 + 6) × 4 = <strong>32 cm²</strong>"),
    (p("A square has the same area as a rectangle 18 cm long and 8 cm wide. Find the perimeter of the square."),
     "Area = 144 cm², side = √144 = 12 cm, perimeter = <strong>48 cm</strong>")])

book = bookrefs([{'section': 'Section 3.1 <em>Area</em>', 'pages': '104&ndash;107', 'examples': 'Worked examples on page 106', 'exercise': 'Section 3.1, Exercises 1 and 2 (pages 104 and 106)'}])
res = resources(book, "C5.2 / E5.2", "25 (Core) and 49 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 48: Circles, Arcs and Sectors",
                     "You will calculate the circumference and area of a circle, and the length of an arc and the area of a sector, including answers in terms of π.")]
HTML = lesson(N, "Area and Perimeter", "Topic 5: Mensuration &middot; Lesson 47", parts)
