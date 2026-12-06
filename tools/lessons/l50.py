import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 50
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 50.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="5.5", name="Compound shapes and parts of shapes", page="26 (Core) and 50 (Extended)",
    core=[("Carry out calculations and solve problems involving perimeters and areas of: compound shapes; parts of shapes.", "Answers may be asked for in terms of π."),
          ("Carry out calculations and solve problems involving surface areas and volumes of: compound solids; parts of solids.", "e.g. find the volume of half of a sphere.")],
    ext=[("Same statements as Core.", "Answers may be asked for in terms of π. e.g. find the surface area and volume of a frustum.")],
    extra_note="The Extended example adds the frustum (Section 4, Worked Example 6).")],
    p("You need Lessons 46 to 49: units, areas of 2D shapes, circles and sectors, and surface areas and volumes of solids. You should also know:") +
    ul(["how to read missing lengths from a diagram by adding or subtracting given lengths", "the similar-solids scale factors from Lesson 41 (useful for Section 4)"]))

intro = card(h2("Introduction") +
    p("Real objects are rarely a single simple shape. A garden may be a rectangle with a semicircular end; a grain silo is a cylinder with a cone on top; a lampshade is a cone with its top cut off.") +
    p("In this lesson you will split compound shapes and solids into parts you already know, then <strong>add</strong> or <strong>subtract</strong> their areas and volumes. You will also work with parts of shapes such as semicircles, segments, hemispheres and frustums."))

s1 = card(h2("1. Compound Shapes: Area and Perimeter") +
    fig("fig50-1-compound-2d.png", 1, "Left: an L-shape split into two rectangles. Middle: a garden made of a rectangle and a semicircle. Right: a segment is a sector minus a triangle.",
        "Left: an L-shaped region 10 m wide and 8 m tall, with a 4 m by 4 m part on top; a dashed line splits it into rectangle A (4 by 4) and rectangle B (10 by 4). Middle: a green rectangle 10 m by 6 m with an orange semicircle of diameter 6 m on its right end. Right: a quarter circle of radius 6 cm with a right-angled triangle inside; the orange region between the chord and the arc is the segment.", 760) +
    p("<strong>Area</strong>: split the shape into rectangles, triangles and parts of circles; add their areas (or subtract a hole). <strong>Perimeter</strong>: go round the outside only; inside dividing lines are not part of the perimeter.") +
    worked(1, p("Find (a) the area and (b) the perimeter of the L-shape in Figure 50.1."),
           p("(a) A = 4 × 4 = 16 m²; B = 10 × 4 = 40 m². Total area = <strong>56 m²</strong>.") +
           p("(b) The missing sides are 10 − 4 = 6 m and 8 − 4 = 4 m. Perimeter = 10 + 4 + 6 + 4 + 4 + 8 = <strong>36 m</strong>.") +
           p("Check (a): 10 × 8 rectangle minus the 6 × 4 corner = 80 − 24 = 56 ✓.", "color:#4A5568;")) +
    worked(2, p("A garden is a rectangle 10 m long and 6 m wide with a semicircle on one 6 m end (Figure 50.1). Find its area and perimeter, to 3 s.f."),
           p("Semicircle radius = 3 m. Area = 10 × 6 + ½ × π × 3² = 60 + 4.5π = <strong>74.1 m²</strong>.") +
           p("Perimeter = 10 + 6 + 10 + ½ × 2π × 3 = 26 + 3π = <strong>35.4 m</strong> (the 6 m side joined to the semicircle is inside, so it is not counted).") +
           p("Check: area is between 60 (rectangle) and 60 + 28.3 (a whole circle) ✓.", "color:#4A5568;")))

s2 = card(h2("2. Parts of Shapes") +
    p("A semicircle is ½ of a circle, a quarter circle is ¼, and a sector is θ/360 (Lesson 48). A <strong>segment</strong> is the region between a chord and an arc.") +
    formula("segment area = sector area − triangle area") +
    worked(3, p("(a) A pizza with diameter 30 cm is cut into 8 equal slices. Find the area of one slice. (b) Find the area of the segment in Figure 50.1 (quarter circle, radius 6 cm), to 3 s.f."),
           p("(a) Whole pizza = π × 15² = 225π. One slice = 225π ÷ 8 = <strong>88.4 cm²</strong>.") +
           p("(b) Sector = ¼ × π × 6² = 9π = 28.27… cm². Triangle = ½ × 6 × 6 = 18 cm². Segment = 9π − 18 = <strong>10.3 cm²</strong>.") +
           p("Check (b): the segment is a small part of the quarter circle, about a third of it ✓.", "color:#4A5568;")))

s3 = card(h2("3. Compound Solids") +
    fig("fig50-2-compound-solids.png", 2, "A cylinder with a cone on top, a hemisphere, and a frustum made by cutting the top off a cone.",
        "Left: a blue cylinder of radius 3 cm and height 10 cm with an orange cone of height 4 cm on top. Middle: a green hemisphere with radius r. Right: an orange frustum, the bottom part of a cone; the removed small cone at the top is dashed.", 760) +
    p("<strong>Volume</strong>: add the volumes of the parts. <strong>Surface area</strong>: add only the faces you can see on the outside; faces that are joined together are hidden and must be left out.") +
    worked(4, p("A solid is a cylinder (radius 3 cm, height 10 cm) with a cone (radius 3 cm, height 4 cm) on top. Find (a) its volume, (b) its total surface area, in terms of π."),
           p("(a) V = π × 3² × 10 + ⅓ × π × 3² × 4 = 90π + 12π = <strong>102π cm³</strong> (320 cm³).") +
           p("(b) Slant height of cone l = √(3² + 4²) = 5 cm. Outside faces: base circle 9π, cylinder curved surface 2π × 3 × 10 = 60π, cone curved surface π × 3 × 5 = 15π. Total = <strong>84π cm²</strong> (264 cm²).") +
           p("Check (b): the top of the cylinder and the base of the cone are joined, so neither is counted ✓.", "color:#4A5568;")) +
    note("Take care", "For surface area, picture painting the solid. Only the faces you could paint count."))

s4 = card(h2("4. Parts of Solids: Hemispheres and Frustums") +
    formula("hemisphere: V = ⅔πr³ &nbsp;&nbsp; curved SA = 2πr², total SA = 3πr² &nbsp;&nbsp;&nbsp; frustum: V = big cone − small cone") +
    worked(5, p("(a) Find the volume of half of a sphere with radius 6 cm, in terms of π. (b) A solid is a cube of side 5 cm with a hemisphere of radius 2.5 cm on one face. Find its total surface area, to 3 s.f."),
           p("(a) V = ½ × ⁴⁄₃ × π × 6³ = <strong>144π cm³</strong> (452 cm³).") +
           p("(b) Cube faces 6 × 25 = 150; subtract the circle covered by the hemisphere π × 2.5² and add the curved surface 2π × 2.5². Total = 150 + π × 2.5² = 150 + 6.25π = <strong>170 cm²</strong>.") +
           p("Check (b): the hemisphere&rsquo;s diameter 5 cm fits exactly on a 5 cm face ✓.", "color:#4A5568;")) +
    worked(6, p("(Extended) A cone has radius 6 cm and height 12 cm. The top is cut off parallel to the base, 8 cm above the base, leaving a frustum. Find the volume of the frustum, to 3 s.f."),
           p("The small cone removed has height 4 cm; by similar triangles its radius is 6 × 4/12 = 2 cm.") +
           p("V = ⅓π × 6² × 12 − ⅓π × 2² × 4 = 144π − 16π/3 = 416π/3 = <strong>436 cm³</strong>.") +
           p("Check: the small cone is (1/3)³ = 1/27 of the big cone: 144π × 26/27 = 416π/3 ✓.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The surface area of a compound solid is the sum of the surface areas of its parts.&rdquo;",
     "Faces that are joined together are <strong>hidden</strong>. Leave them out of the total."),
    ("&ldquo;Half a cone (by height) has half the volume.&rdquo;",
     "The top half of a cone is a similar cone with scale factor ½, so its volume is (½)³ = <strong>⅛</strong> of the whole. The bottom half (a frustum) has ⅞.")])

apps = applications([
    ("Architecture", "Floor plans are compound shapes; carpet and tiles are ordered from their total area."),
    ("Storage", "Grain silos are cylinders with conical roofs; their capacity is the sum of two volumes."),
    ("Manufacturing", "Buckets, lampshades and plant pots are frustums; their volume sets how much they hold."),
    ("Sport and leisure", "Running tracks are rectangles with semicircular ends; their length and area use the same method.")])

summ = summary([
    "Split compound shapes into simple parts; add areas or volumes, subtract any holes.",
    "Perimeter: outside edges only. Surface area: outside faces only (leave out joined faces).",
    "Segment = sector − triangle; semicircle and quarter circle are ½ and ¼ of a circle.",
    "Hemisphere: V = ⅔πr³, curved SA = 2πr², total SA = 3πr².",
    "Frustum = big cone − small cone; use similar triangles to find the small cone."])

terms = key_terms(5, [
    ["Perimeter", "The total distance around the outside of a 2D shape"],
    ["Area", "The amount of surface inside a 2D shape, in square units"],
    ["Volume", "The amount of space inside a 3D solid, in cubic units"],
    ["Capacity", "The amount a container holds, in ml or litres; 1 cm³ = 1 ml"],
    ["Circumference", "The distance around a circle: C = 2πr = πd"],
    ["Arc and sector", "Part of the circumference, and the region between two radii and an arc"],
    ["Segment", "The region between a chord and an arc of a circle"],
    ["Prism", "A solid with the same cross-section all the way through"],
    ["Surface area", "The total area of all the faces of a solid"],
    ["Slant height", "The distance from the apex of a cone to the edge of its base, l = √(r² + h²)"],
    ["Hemisphere", "Half of a sphere"],
    ["Frustum", "The part of a cone or pyramid left when the top is cut off parallel to the base"]])

prac = practice([
    (p("A garden is a rectangle 10 m long and 6 m wide with a semicircle on one 6 m end. Find the perimeter and the area of the garden, to 3 s.f."),
     "Perimeter = 26 + 3π = <strong>35.4 m</strong>; area = 60 + 4.5π = <strong>74.1 m²</strong>"),
    (p("A pizza is cut into 8 equal slices. Find the area of one slice if the diameter of the pizza is 30 cm."),
     "225π ÷ 8 = <strong>88.4 cm²</strong>"),
    (p("Find the area of a sector of a circle with radius 5 cm and central angle 60°, in terms of π."),
     "(60/360) × 25π = <strong>25π/6 cm²</strong> (13.1 cm²)"),
    (p("A solid is made by joining a cube of side 5 cm to a hemisphere of radius 2.5 cm on one face. Find the total surface area of the solid, to 3 s.f."),
     "150 − 6.25π + 12.5π = 150 + 6.25π = <strong>170 cm²</strong>"),
    (p("A cone has a base radius of 4 cm and a height of 10 cm. Find the volume of the top half of the cone (the small cone 5 cm high), in terms of π."),
     "Small cone radius 2 cm: ⅓ × π × 2² × 5 = <strong>20π/3 cm³</strong> (20.9 cm³), which is ⅛ of 160π/3")])

book = bookrefs([{'section': 'Section 3.1 <em>Area</em> and Section 3.3 <em>Arc length and sector area</em>', 'pages': '104&ndash;107 and 112&ndash;114', 'examples': 'Worked examples on pages 106 and 113', 'exercise': 'Section 3.3, Exercise 5 (page 113)'},
                 {'section': 'Section 3.5 <em>Volume</em> and Section 3.6 <em>Surface area</em>', 'pages': '118&ndash;127', 'examples': 'Worked examples on pages 121, 125 and 128', 'exercise': 'Section 3.5, Exercise 8 (page 121); Section 3.6, Exercise 10 (page 128); Revision exercise 3A (page 128)'}])
res = resources(book, "C5.5 / E5.5", "26 (Core) and 50 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Lesson 51: Pythagoras' Theorem",
                     "This lesson ends Topic 5: Mensuration, and the Topic 5 quiz comes before Lesson 51. Topic 6 begins with Pythagoras&rsquo; theorem for right-angled triangles.")]
HTML = lesson(N, "Compound Shapes and Parts of Shapes", "Topic 5: Mensuration &middot; Lesson 50", parts)
