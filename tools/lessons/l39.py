import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 39
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 39.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.2", name="Geometrical constructions", page="22 (Core) and 47 (Extended)",
    core=[("Measure and draw lines and angles.", "A ruler should be used for all straight edges. Constructions of perpendicular bisectors and angle bisectors are not required."),
          ("Construct a triangle, given the lengths of all sides, using a ruler and pair of compasses only.", "e.g. construct a rhombus by drawing two triangles. Construction arcs must be shown."),
          ("Draw, use and interpret nets.", "Examples include: draw nets of cubes, cuboids, prisms and pyramids; use measurements from nets to calculate volumes and surface areas.")],
    ext=[],
    extra_note="E4.2 has exactly the same wording as C4.2, so this lesson is the same for Core and Extended candidates.")],
    p("You need Lesson 38 (geometrical terms). For Section 4 you need the area of a rectangle and a triangle; the full formulas for volume and surface area come in Lessons 47 and 49. Bring:") +
    ul(["a ruler marked in centimetres and millimetres, a protractor and a pair of compasses",
        "a sharp pencil: construction lines and arcs should be thin and clear"]))

intro = card(h2("Introduction") +
    p("Before computers, every bridge, ship and building began as an accurate drawing made with a ruler, a protractor and a pair of compasses. Those tools still matter: an accurate drawing lets you check an answer, find a length you cannot calculate yet, and see how a flat sheet of card folds into a box.") +
    p("In this lesson you will measure and draw lines and angles accurately, construct a triangle from its three sides using compasses (showing your arcs), build a rhombus from two triangles, and draw and use <strong>nets</strong> of cubes, cuboids, prisms and pyramids to find surface areas and volumes."))

s1 = card(h2("1. Measuring and Drawing Lines and Angles") +
    p("Measure lines to the nearest millimetre: 6.4 cm, not &ldquo;about 6 cm&rdquo;. Cambridge usually allows ±2 mm on a length and ±2° on an angle.") +
    p("To <strong>measure an angle</strong> with a protractor: put the centre point on the vertex, line up the zero line with one arm, and read the scale that starts at 0 on that arm. Then ask: is the angle acute or obtuse? This tells you whether your reading is sensible.") +
    fig("fig39-1-protractor.png", 1, "The angle is 50°. It is acute, so the reading 130° on the other scale cannot be right.",
        "A semicircular protractor with two scales. Its centre is on the vertex of an angle whose lower arm lies along the zero line on the right. The upper arm passes through 50 on the scale that starts at 0 on the right, and through 130 on the other scale. The angle is marked 50 degrees.", 640) +
    worked(1, p("Describe how to draw (a) an angle of 70° at A on the line AB &nbsp;(b) a reflex angle of 230°."),
           p("(a) Draw AB with a ruler. Put the protractor centre on A with the zero line along AB. Using the scale that starts at 0 on AB, mark a dot at 70°. Join A to the dot with a ruler and label the angle 70°.") +
           p("(b) A protractor only goes to 180°. Since 360° − 230° = 130°, draw an angle of 130°, then mark the <strong>outside</strong> angle as 230°.") +
           p("Check (b): 130° + 230° = 360° ✓.", "color:#4A5568;")) +
    note("Take care", "The most common error is reading the wrong scale. Always decide first whether the angle is acute or obtuse."))

s2 = card(h2("2. Constructing a Triangle from Three Sides") +
    p("When you know all three sides, you need only a ruler and a pair of compasses. <strong>Leave the arcs showing</strong>: they are the evidence that you constructed the triangle rather than guessing.") +
    ul(["Draw the longest side with a ruler, e.g. AB = 7 cm, and label the ends.",
        "Set the compasses to the second length, 5 cm. With the point on A, draw an arc above AB.",
        "Set the compasses to the third length, 6 cm. With the point on B, draw an arc crossing the first arc.",
        "The arcs cross at C. Join AC and BC with a ruler."]) +
    fig("fig39-2-construct-triangle.png", 2, "Constructing triangle ABC with AB = 7 cm, AC = 5 cm and BC = 6 cm. The arcs from A and B cross at C.",
        "Triangle ABC with base AB = 7 cm. An orange arc of radius 5 cm centred at A and a green arc of radius 6 cm centred at B cross at C. AC is labelled 5 cm and BC 6 cm.", 640) +
    worked(2, p("Construct triangle ABC with AB = 7 cm, AC = 5 cm and BC = 6 cm. Measure angle ACB."),
           p("Follow the steps above (Figure 39.2).") +
           p("Angle ACB, opposite the longest side, measures <strong>78°</strong> (to the nearest degree).") +
           p("Check: the cosine rule (Lesson 55) gives cos C = (5² + 6² − 7²) ÷ (2 × 5 × 6) = 0.2, so C = 78.5° ✓.", "color:#4A5568;")) +
    p("<strong>A rhombus from two triangles.</strong> A rhombus has four equal sides, so a diagonal splits it into two isosceles triangles. Draw the diagonal, then construct one triangle above it and one below it.") +
    fig("fig39-4-rhombus.png", 4, "Rhombus ABCD with sides 5 cm and diagonal AC = 8 cm, made from two triangles. Arcs of radius 5 cm from A and C cross at B and at D.",
        "Rhombus ABCD with a dashed horizontal diagonal AC of 8 cm. Arcs of radius 5 cm drawn from A (orange) and from C (green) cross above the diagonal at B and below it at D. The sides are 5 cm.", 640) +
    worked(3, p("Construct the rhombus ABCD with sides 5 cm and diagonal AC = 8 cm. Measure the other diagonal BD."),
           p("Draw AC = 8 cm. With the compasses set to 5 cm, draw arcs from A and from C above AC; they cross at B. Repeat below AC to find D. Join AB, BC, CD and DA.") +
           p("BD measures <strong>6.0 cm</strong>.") +
           p("Check: the diagonals of a rhombus bisect each other at right angles, so half of BD = √(5² − 4²) = 3 cm, and BD = 6 cm ✓.", "color:#4A5568;")) +
    note("Take care", "Do not rub out your arcs. In the exam, &ldquo;construction arcs must be shown&rdquo;; a triangle without arcs may get no marks even if it is accurate."))

s3 = card(h2("3. Nets of Solids") +
    p("A <strong>net</strong> is a flat pattern that folds to make a solid. Each face of the solid appears once in the net, and edges that meet when folded must be the same length.") +
    fig("fig39-3-nets.png", 3, "Nets of a cube, a cuboid, a triangular prism and a square-based pyramid.",
        "Four nets. A cube net of six squares in a cross shape. A cuboid net of six rectangles: two 5 by 4, two 5 by 3 and two 3 by 4. A triangular prism net of three rectangles 10 by 3, 10 by 4 and 10 by 5 with a right-angled triangle on each side. A square-based pyramid net: a square with a triangle on each side.", 700) +
    ul(["A <strong>cube</strong> has 6 equal square faces. There are 11 different nets of a cube; the cross shape is the most common.",
        "A <strong>cuboid</strong> has 3 pairs of equal rectangular faces.",
        "A <strong>prism</strong> has two identical end faces (its cross-section) joined by rectangles, one for each side of the cross-section.",
        "A <strong>pyramid</strong> has a base and one triangle for each side of the base, all meeting at the apex."]) +
    worked(4, p("The net in Figure 39.3 folds into a cuboid 5 cm by 4 cm by 3 cm. Use it to find (a) the surface area &nbsp;(b) the volume."),
           p("(a) The net has two of each rectangle: 2 × (5 × 4) + 2 × (5 × 3) + 2 × (3 × 4) = 40 + 30 + 24 = <strong>94 cm²</strong>.") +
           p("(b) Volume = length × width × height = 5 × 4 × 3 = <strong>60 cm³</strong>.") +
           p("Check: surface area is in cm² (a flat area); volume in cm³ ✓.", "color:#4A5568;")) +
    note("Take care", "Before calculating, check the net would really fold up: opposite faces must not be next to each other, and no two faces may overlap when folded."))

s4 = card(h2("4. Using Nets to Find Surface Area and Volume") +
    p("The <strong>surface area</strong> of a solid is the total area of its net. For volume you need the dimensions of the solid, which you can read from the net.") +
    worked(5, p("The triangular prism in Figure 39.3 has a right-angled triangle with sides 3 cm, 4 cm and 5 cm as its cross-section, and is 10 cm long.") +
              p("(a) Find its surface area. &nbsp;(b) Find its volume."),
           p("(a) Two triangles: 2 × ½ × 3 × 4 = 12 cm². Three rectangles: 10 × 3 + 10 × 4 + 10 × 5 = 120 cm². Total = <strong>132 cm²</strong>.") +
           p("(b) Volume of a prism = area of cross-section × length = 6 × 10 = <strong>60 cm³</strong>.") +
           p("Check: the rectangles together are 10 × (3 + 4 + 5) = 10 × 12 = 120 cm² ✓.", "color:#4A5568;")) +
    worked(6, p("A square-based pyramid has a base of side 10 cm. Each triangular face has height 13 cm (measured on the face).") +
              p("(a) Find the surface area. &nbsp;(b) The vertical height of the pyramid is 12 cm. Find its volume, using volume = ⅓ × base area × height."),
           p("(a) Base 10 × 10 = 100 cm². Four triangles: 4 × ½ × 10 × 13 = 260 cm². Total = <strong>360 cm²</strong>.") +
           p("(b) Volume = ⅓ × 100 × 12 = <strong>400 cm³</strong>.") +
           p("Check: the vertical height is less than the height of a face, since √(13² − 5²) = 12 ✓.", "color:#4A5568;")) +
    note("Take care", "Count every face. A common mistake is to leave out the base of a pyramid, or one of the two ends of a prism."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;If my angle reads 130° on the protractor, the answer is 130°.&rdquo;",
     "A protractor has <strong>two scales</strong>. Decide first whether the angle is acute or obtuse; a 50° angle also passes through 130° on the other scale."),
    ("&ldquo;Once the triangle is drawn, I should rub out the arcs to make it neat.&rdquo;",
     "The <strong>arcs must be shown</strong>: they prove the triangle was constructed with compasses.")])

apps = applications([
    ("Architecture and engineering", "Technical drawings must be accurate to the millimetre and degree so parts fit together."),
    ("Packaging design", "Cartons are printed as flat nets on card, cut out, then folded and glued into boxes."),
    ("Surveying", "Surveyors fix a point from its distances to two known points, exactly as compass arcs fix the third vertex of a triangle."),
    ("Craft and fashion", "Patterns for clothes, tents and lampshades are nets: flat shapes that make a 3D form.")])

summ = summary([
    "Measure lengths to the nearest millimetre and angles to the nearest degree; use a ruler for every straight edge.",
    "On a protractor, use the scale that starts at 0 on one arm; check whether the angle is acute or obtuse.",
    "Reflex angle: draw 360° minus the angle and mark the outside.",
    "Triangle from three sides: draw one side, then arcs from each end with the other two lengths; join to where they cross. Show the arcs.",
    "A rhombus is two isosceles triangles on a diagonal.",
    "A net folds into a solid; its total area is the surface area. Volume of a prism = cross-section area × length."])

prac = practice([
    (p("Leila measures an angle with a protractor and reads 65° on one scale and 115° on the other. The angle is obtuse. What is its size?"),
     "<strong>115°</strong> (an obtuse angle is between 90° and 180°)"),
    (p("Describe how to construct an equilateral triangle with sides of 4 cm using a ruler and compasses only. What size is each angle?"),
     "Draw AB = 4 cm; set the compasses to 4 cm; draw arcs from A and from B; join A and B to where the arcs cross. Each angle is <strong>60°</strong>."),
    (p("A cube has edges of 2 cm. Use its net to find (a) the surface area &nbsp;(b) the volume."),
     "(a) 6 × 2 × 2 = <strong>24 cm²</strong> &nbsp;(b) 2 × 2 × 2 = <strong>8 cm³</strong>"),
    (p("A cuboid measures 2 cm by 3 cm by 4 cm.") +
     p("(a) Write down the dimensions of the six rectangles in its net. &nbsp;(b) Calculate the surface area. &nbsp;(c) Calculate the volume."),
     "(a) two 2 × 3, two 2 × 4, two 3 × 4 &nbsp;(b) 2(6 + 8 + 12) = <strong>52 cm²</strong> &nbsp;(c) <strong>24 cm³</strong>"),
    (p("A triangular prism has length 8 cm. Its cross-section is an isosceles triangle with sides 5 cm, 5 cm and 6 cm and height 4 cm.") +
     p("(a) Sketch its net and label the dimensions. &nbsp;(b) Calculate the surface area of the prism. &nbsp;(c) Calculate its volume."),
     "(a) three rectangles 8 × 5, 8 × 5, 8 × 6 and two triangles with base 6 and height 4 &nbsp;(b) 2 × 12 + 8 × 16 = 24 + 128 = <strong>152 cm²</strong> &nbsp;(c) 12 × 8 = <strong>96 cm³</strong>")])

book = bookrefs([{'section': 'Section 4.7 <em>Constructions</em>', 'pages': '166', 'examples': 'Worked example on page 166', 'exercise': 'Section 4.7, Exercise 15 (page 166)'},
                 {'section': 'Section 4.8 <em>Nets</em>', 'pages': '167', 'exercise': 'Section 4.8, Exercise 16 (page 167)'}])
res = resources(book, "C4.2 / E4.2", "22 (Core) and 47 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 40: Scale Drawings",
                     "You will draw and interpret scale drawings and maps, and use three-figure bearings measured clockwise from north.")]
HTML = lesson(N, "Geometrical Constructions", "Topic 4: Geometry &middot; Lesson 39", parts)
