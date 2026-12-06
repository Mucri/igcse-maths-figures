import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 49
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 49.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="5.4", name="Surface area and volume", page="25 (Core) and 49 (Extended)",
    core=[("Carry out calculations and solve problems involving the surface area and volume of a: cuboid, prism, cylinder, sphere, pyramid, cone.",
           "Answers may be asked for in terms of π. The following formulas are given in the List of formulas: curved surface area of a cylinder, curved surface area of a cone, surface area of a sphere, volume of a prism, volume of a pyramid, volume of a cylinder, volume of a cone, volume of a sphere. The term prism refers to any solid with a uniform cross-section, e.g. a cylindrical sector.")],
    ext=[("Same as Core.", "")],
    extra_note="C5.4 and E5.4 have the same wording. The cuboid formulas are not given: learn them.")],
    p("You need Lesson 46 (units of area and volume), Lesson 47 (areas of 2D shapes) and Lesson 48 (circles and sectors). You should also know:") +
    ul(["the names of solids and their nets (Lesson 39)", "Pythagoras&rsquo; theorem for a cone&rsquo;s slant height (taught fully in Lesson 51): l² = r² + h²"]))

intro = card(h2("Introduction") +
    p("How much paint covers a water tank, and how much water does it hold? The paint depends on the <strong>surface area</strong>, the total area of all the faces. The water depends on the <strong>volume</strong>, the space inside.") +
    p("In this lesson you will find surface areas and volumes of cuboids, prisms and cylinders, then of pyramids, cones and spheres. Most of the formulas are given in the exam, so the skill is choosing the right one and putting in the right lengths."))

s1 = card(h2("1. Cuboids and Prisms") +
    fig("fig49-1-prisms.png", 1, "A cuboid, a triangular prism with its cross-section shaded, and a cylinder with its net.",
        "Left: a cuboid with length 5 cm, width 4 cm and height 3 cm. Middle: a triangular prism with its triangular cross-section shaded orange; volume equals area of cross-section times length. Right: a cylinder with radius r and height h, and its net: a rectangle 2 pi r by h with a circle above and below.", 760) +
    formula("cuboid: V = lwh &nbsp;&nbsp; SA = 2(lw + lh + wh) &nbsp;&nbsp;&nbsp; prism: V = area of cross-section × length",
            "A prism has the same cross-section all the way through. A cuboid and a cylinder are prisms too.") +
    worked(1, p("(a) A cuboid measures 5 cm by 4 cm by 3 cm. Find its volume and surface area. (b) A triangular prism has a cross-section of area 12 cm² and length 8 cm. Find its volume."),
           p("(a) V = 5 × 4 × 3 = <strong>60 cm³</strong>. SA = 2(5 × 4 + 5 × 3 + 4 × 3) = 2(20 + 15 + 12) = <strong>94 cm²</strong>.") +
           p("(b) V = 12 × 8 = <strong>96 cm³</strong>.") +
           p("Check (a): the six faces are two of 20, two of 15 and two of 12: 40 + 30 + 24 = 94 ✓.", "color:#4A5568;")) +
    note("Take care", "Surface area is in square units (cm²) and volume in cubic units (cm³). For surface area, list every face: a cuboid has 6, a triangular prism has 5."))

s2 = card(h2("2. Cylinders") +
    p("Unroll the curved surface of a cylinder and it becomes a rectangle, 2πr long and h high (Figure 49.1).") +
    formula("V = πr²h &nbsp;&nbsp;&nbsp; curved surface area = 2πrh &nbsp;&nbsp;&nbsp; total surface area = 2πrh + 2πr²") +
    worked(2, p("A cylinder has radius 3 cm and height 8 cm. Find (a) its curved surface area, (b) its total surface area, (c) its volume. Give answers to 3 s.f."),
           p("(a) 2π × 3 × 8 = 48π = <strong>151 cm²</strong>.") +
           p("(b) 48π + 2 × π × 3² = 48π + 18π = 66π = <strong>207 cm²</strong>.") +
           p("(c) π × 3² × 8 = 72π = <strong>226 cm³</strong>.") +
           p("Check (b): 2πr(r + h) = 6π × 11 = 66π ✓.", "color:#4A5568;")) +
    note("Take care", "If you are given the diameter, halve it first. A can with diameter 8 cm has r = 4 cm."))

s3 = card(h2("3. Pyramids and Cones") +
    fig("fig49-2-pyramid-cone-sphere.png", 2, "A pyramid and a cone with perpendicular height h, the slant height l of the cone, and a sphere of radius r.",
        "Left: a square-based pyramid with a red dashed perpendicular height h from the apex to the centre of the base. Middle: a cone with perpendicular height h, base radius r and green slant height l along the side; l squared equals r squared plus h squared. Right: a sphere with radius r.", 760) +
    formula("pyramid: V = ⅓ × base area × h &nbsp;&nbsp;&nbsp; cone: V = ⅓πr²h, curved surface area = πrl",
            "h is the perpendicular height; l is the slant height. These formulas are given in the exam.") +
    worked(3, p("(a) A square-based pyramid has base 6 cm and height 8 cm. Find its volume. (b) A cone has radius 4 cm and slant height 7 cm. Find its curved surface area, total surface area and volume, to 3 s.f."),
           p("(a) V = ⅓ × 6² × 8 = ⅓ × 288 = <strong>96 cm³</strong>.") +
           p("(b) Curved SA = π × 4 × 7 = 28π = <strong>88.0 cm²</strong>. Total SA = 28π + π × 4² = 44π = <strong>138 cm²</strong>.") +
           p("For the volume we need h: h² = 7² − 4² = 33, h = 5.744… cm. V = ⅓ × π × 4² × 5.744… = <strong>96.3 cm³</strong>.") +
           p("Check: h must be shorter than the slant height 7 cm ✓.", "color:#4A5568;")) +
    note("Take care", "Use the <strong>perpendicular</strong> height for volume and the <strong>slant</strong> height for the curved surface area of a cone."))

s4 = card(h2("4. Spheres") +
    formula("V = ⁴⁄₃πr³ &nbsp;&nbsp;&nbsp; surface area = 4πr²") +
    worked(4, p("(a) A sphere has radius 5 cm. Find its surface area and volume, to 3 s.f. (b) A sphere has volume 288π cm³. Find its radius."),
           p("(a) SA = 4π × 5² = 100π = <strong>314 cm²</strong>. V = ⁴⁄₃ × π × 5³ = 500π/3 = <strong>524 cm³</strong>.") +
           p("(b) ⁴⁄₃πr³ = 288π, so r³ = 288 × 3 ÷ 4 = 216 and r = ∛216 = <strong>6 cm</strong>.") +
           p("Check (b): ⁴⁄₃ × 216 = 288 ✓.", "color:#4A5568;")) +
    worked(5, p("A cylindrical sector (a prism whose cross-section is a sector) has radius 5 cm, sector angle 90° and length 12 cm. Find its volume in terms of π."),
           p("Cross-section = (90/360) × π × 5² = 25π/4 cm².") +
           p("V = 25π/4 × 12 = <strong>75π cm³</strong> (≈ 236 cm³).") +
           p("Check: it is a quarter of a cylinder with V = π × 25 × 12 = 300π ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The volume of a cone is πr²h, like a cylinder.&rdquo;",
     "A cone (or pyramid) holds exactly <strong>one third</strong> of the cylinder (or prism) with the same base and height: V = ⅓πr²h."),
    ("&ldquo;Use the slant height in the volume of a cone.&rdquo;",
     "Volume uses the <strong>perpendicular</strong> height h. The slant height l is only for the curved surface area πrl.")])

apps = applications([
    ("Packaging", "Manufacturers choose box and can sizes to hold a set volume using the least surface area of card or metal."),
    ("Construction", "Concrete for a column (a cylinder) or a foundation (a cuboid) is ordered by volume in m³."),
    ("Sport", "The amount of leather for a ball is its surface area 4πr²; the air inside is its volume."),
    ("Engineering", "Tanks, silos and funnels are cylinders and cones; their capacity decides how much they store.")])

summ = summary([
    "Cuboid V = lwh, SA = 2(lw + lh + wh); prism V = area of cross-section × length.",
    "Cylinder V = πr²h; curved SA = 2πrh; add 2πr² for the ends.",
    "Pyramid V = ⅓ × base area × h; cone V = ⅓πr²h, curved SA = πrl, with l² = r² + h².",
    "Sphere V = ⁴⁄₃πr³; SA = 4πr².",
    "Halve a diameter first; answers may be in terms of π; area in square units, volume in cubic units."])

prac = practice([
    (p("A rectangular box has a square base of side 6 cm and a height of 10 cm. Find the total surface area of the box."),
     "2 × 36 + 4 × 60 = <strong>312 cm²</strong>"),
    (p("A cylindrical can has a diameter of 8 cm and a height of 15 cm. Find the volume of the can, to 3 s.f."),
     "r = 4: π × 16 × 15 = 240π = <strong>754 cm³</strong>"),
    (p("A ball has a diameter of 12 cm. Find the surface area of the ball, in terms of π."),
     "r = 6: 4π × 36 = <strong>144π cm²</strong> (452 cm²)"),
    (p("A triangular pyramid has a base area of 15 cm² and a height of 10 cm. Find its volume."),
     "⅓ × 15 × 10 = <strong>50 cm³</strong>"),
    (p("A conical ice cream cone has a radius of 3 cm and a height of 8 cm. Find its volume, in terms of π."),
     "⅓ × π × 9 × 8 = <strong>24π cm³</strong> (75.4 cm³)")])

book = bookrefs([{'section': 'Section 3.5 <em>Volume</em>', 'pages': '118&ndash;124', 'examples': 'Worked examples on pages 118 and 121', 'exercise': 'Section 3.5, Exercises 7 and 8 (pages 118 and 121)'},
                 {'section': 'Section 3.6 <em>Surface area</em>', 'pages': '125&ndash;127', 'examples': 'Worked examples on page 125', 'exercise': 'Section 3.6, Exercise 9 (page 126)'}])
res = resources(book, "C5.4 / E5.4", "25 (Core) and 49 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 50: Compound Shapes and Parts of Shapes",
                     "You will find perimeters, areas, surface areas and volumes of shapes made from simpler shapes, and of parts of shapes such as hemispheres and (Extended) frustums.")]
HTML = lesson(N, "Surface Area and Volume", "Topic 5: Mensuration &middot; Lesson 49", parts)
