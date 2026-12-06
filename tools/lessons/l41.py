import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 41
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 41.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.4", name="Similarity", page="23 (Core) and 47 (Extended)",
    core=[("Calculate lengths of similar shapes.", "")],
    ext=[("Use the relationships between lengths and areas of similar shapes and lengths, surface areas and volumes of similar solids.",
          "Includes use of scale factor, e.g. Volume of A ÷ Volume of B = (Length of A ÷ Length of B)³."),
         ("Solve problems and give simple explanations involving similarity.", "Includes showing that two triangles are similar using geometric reasons.")],
    extra_note="Statement 1 is the same for Core and Extended. Sections 3 and 4 are Extended.")],
    p("You need Lesson 11 (ratio and proportion), Lesson 38 (the meaning of similar and congruent) and Lesson 40 (scale). You should also know:") +
    ul(["angle facts for parallel lines: corresponding and alternate angles are equal (Lesson 43)",
        "for Section 3, squares, cubes, square roots and cube roots (Lesson 3)"]))

intro = card(h2("Introduction") +
    p("A photograph enlarged from 10 cm × 15 cm to 20 cm × 30 cm looks exactly the same, only bigger: every length has been multiplied by 2. Shapes like these are <strong>similar</strong>. Map makers, architects and model makers rely on similarity, and so do surveyors who measure the height of a tree from the length of its shadow.") +
    p("In this lesson you will find the scale factor between similar shapes and use it to calculate missing lengths, including in triangles inside triangles. Extended candidates will also see how areas and volumes change (by k² and k³) and show that two triangles are similar using geometric reasons."))

s1 = card(h2("1. Similar Shapes and the Scale Factor") +
    p("Two shapes are <strong>similar</strong> when one is an enlargement of the other:") +
    ul(["all <strong>corresponding angles are equal</strong>, and",
        "all <strong>corresponding sides are in the same ratio</strong>."]) +
    formula("scale factor k = length on the new shape ÷ corresponding length on the original") +
    p("If k > 1 the new shape is bigger; if 0 < k < 1 it is smaller. Matching angles tell you which sides correspond: in Figure 41.1 the angle marks show A ↔ D, B ↔ E and C ↔ F, so AB ↔ DE and BC ↔ EF.") +
    fig("fig41-1-similar-triangles.png", 1, "Triangles ABC and DEF are similar: equal angles are marked the same way.",
        "Two similar triangles. The smaller blue triangle ABC has AB = 6 cm and BC = 8 cm. The larger orange triangle DEF has DE = 9 cm and EF marked with a question mark. Angles A and D have a single green arc; angles B and E have double red arcs.", 680) +
    worked(1, p("Triangles ABC and DEF in Figure 41.1 are similar, with AB = 6 cm, DE = 9 cm and BC = 8 cm.") +
              p("(a) Find EF. &nbsp;(b) DF = 10.5 cm. Find AC."),
           p("Scale factor from ABC to DEF: k = DE ÷ AB = 9 ÷ 6 = 1.5.") +
           p("(a) EF = 8 × 1.5 = <strong>12 cm</strong>.") +
           p("(b) Going back to the smaller triangle, divide: AC = 10.5 ÷ 1.5 = <strong>7 cm</strong>.") +
           p("Check: AB : BC : AC = 6 : 8 : 7 and DE : EF : DF = 9 : 12 : 10.5, both equal to 6 : 8 : 7 ✓.", "color:#4A5568;")) +
    note("Take care", "Multiply by k to go from small to large; divide by k to go from large to small. Always check your answer is bigger or smaller as expected."))

s2 = card(h2("2. Triangles Inside Triangles") +
    p("Two common exam diagrams contain similar triangles:") +
    ul(["<strong>Nested triangles</strong>: a line DE parallel to BC cuts a triangle ABC. Triangle ADE is similar to triangle ABC.",
        "<strong>Crossed (hourglass) triangles</strong>: lines AE and BD cross at C, with AB parallel to DE. Triangle ABC is similar to triangle EDC."]) +
    p("Draw the two triangles separately, matching the angles, before you work out the scale factor.") +
    fig("fig41-2-nested.png", 2, "DE is parallel to BC, so triangle ADE is similar to triangle ABC.",
        "Triangle ABC with a line DE parallel to BC; D is on AB and E is on AC. AD = 4 cm, DB = 6 cm, DE = 6 cm and BC is unknown. Arrows mark DE and BC as parallel. The small triangle ADE is shaded orange.", 640) +
    worked(2, p("In Figure 41.2, DE is parallel to BC, AD = 4 cm, DB = 6 cm and DE = 6 cm.") +
              p("(a) Find BC. &nbsp;(b) AE = 5 cm. Find EC."),
           p("The big triangle uses the <strong>whole</strong> side: AB = 4 + 6 = 10 cm. Scale factor k = AB ÷ AD = 10 ÷ 4 = 2.5.") +
           p("(a) BC = 6 × 2.5 = <strong>15 cm</strong>.") +
           p("(b) AC = 5 × 2.5 = 12.5 cm, so EC = 12.5 − 5 = <strong>7.5 cm</strong>.") +
           p("Check: AD : DB = 4 : 6 and AE : EC = 5 : 7.5 = 4 : 6 ✓.", "color:#4A5568;")) +
    fig("fig41-3-hourglass.png", 3, "AB is parallel to DE, so triangles ABC and EDC are similar.",
        "Two triangles meeting at the point C. Lines AE and BD cross at C. The upper blue triangle ABC has AB = 5 cm and AC = 4 cm. The lower orange triangle has CE = 6 cm and DE unknown. AB is parallel to DE. The vertically opposite angles at C are marked equal.", 640) +
    worked(3, p("In Figure 41.3, AB is parallel to DE, AB = 5 cm, AC = 4 cm and CE = 6 cm. Find DE."),
           p("Angle ACB = angle ECD (vertically opposite) and angle BAC = angle DEC (alternate, AB ∥ DE). So the triangles are similar with AC ↔ EC and AB ↔ ED.") +
           p("k = CE ÷ AC = 6 ÷ 4 = 1.5. DE = 5 × 1.5 = <strong>7.5 cm</strong>.") +
           p("Check: AB : AC = 5 : 4 and DE : CE = 7.5 : 6 = 5 : 4 ✓.", "color:#4A5568;")) +
    note("Take care", "In nested triangles, the side of the big triangle is the <strong>whole</strong> length AB = AD + DB, not just DB. Using DB is the most common mistake."))

s3 = card(h2("3. Areas and Volumes of Similar Shapes (Extended)") +
    p("If lengths are multiplied by k, then areas are multiplied by <strong>k²</strong> (two lengths multiply to make an area) and volumes by <strong>k³</strong>.") +
    fig("fig41-4-area-volume.png", 4, "Doubling every length of a cube multiplies the area of each face by 4 and the volume by 8.",
        "A small blue cube with side 1 cm and a large orange cube with side 2 cm. A table shows that with scale factor 2, length is multiplied by 2, area by 4 (k squared) and volume by 8 (k cubed).", 680) +
    formula("length ratio k &nbsp;→&nbsp; area ratio k² &nbsp;→&nbsp; volume ratio k³") +
    worked(4, p("Two similar shapes have corresponding lengths 2 cm and 3 cm. The area of the smaller shape is 20 cm². Find the area of the larger shape."),
           p("k = 3 ÷ 2 = 1.5, so the area factor is k² = 2.25.") +
           p("Area = 20 × 2.25 = <strong>45 cm²</strong>.") +
           p("Check: 20 : 45 = 4 : 9 = 2² : 3² ✓.", "color:#4A5568;")) +
    worked(5, p("Two similar bottles have heights 12 cm and 18 cm.") +
              p("(a) The smaller bottle holds 400 cm³. Find the volume of the larger bottle.") +
              p("(b) Two other similar jugs have surface areas 80 cm² and 180 cm². The smaller jug holds 160 cm³. Find the volume of the larger jug."),
           p("(a) k = 18 ÷ 12 = 1.5; volume factor k³ = 3.375. Volume = 400 × 3.375 = <strong>1350 cm³</strong>.") +
           p("(b) Area factor = 180 ÷ 80 = 2.25, so k = √2.25 = 1.5 and the volume factor is 1.5³ = 3.375. Volume = 160 × 3.375 = <strong>540 cm³</strong>.") +
           p("Check (b): go area → length → volume, never straight from area to volume ✓.", "color:#4A5568;")) +
    note("Take care", "Never multiply an area or volume by the length scale factor k. Square it for areas, cube it for volumes; from an area ratio take the square root first."))

s4 = card(h2("4. Showing that Triangles Are Similar (Extended)") +
    p("Two triangles are similar if <strong>two pairs of angles are equal</strong> (then the third pair must be equal too, because angles in a triangle add up to 180°). Give a geometric reason for each pair:") +
    ul(["a <strong>common</strong> angle shared by both triangles;",
        "<strong>vertically opposite</strong> angles;",
        "<strong>corresponding</strong> or <strong>alternate</strong> angles on parallel lines."]) +
    worked(6, p("In Figure 41.2, DE is parallel to BC. Show that triangle ADE is similar to triangle ABC."),
           p("Angle DAE = angle BAC (<strong>common</strong> angle).") +
           p("Angle ADE = angle ABC (<strong>corresponding angles</strong>, DE ∥ BC).") +
           p("Two pairs of angles are equal, so the third pair is equal too, and <strong>triangle ADE is similar to triangle ABC</strong>.") +
           p("Check: angle AED = angle ACB is also a pair of corresponding angles ✓.", "color:#4A5568;")) +
    note("Take care", "&ldquo;They look the same shape&rdquo; is not a reason. Name the angles and give the angle fact for each pair."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;If the lengths are doubled, the area is doubled too.&rdquo;",
     "Area is multiplied by the <strong>square</strong> of the scale factor: doubling lengths makes the area <strong>4 times</strong> larger and the volume <strong>8 times</strong> larger."),
    ("&ldquo;Adding the same amount to each side gives a similar shape.&rdquo;",
     "Similar shapes need sides in the same <strong>ratio</strong>, so you must <strong>multiply</strong> every length by the same scale factor.")])

apps = applications([
    ("Measuring heights", "The height of a tree can be found from its shadow and the shadow of a stick: the two triangles are similar."),
    ("Maps and models", "Every map, scale model and architect&rsquo;s plan is similar to the real thing, with the scale as the scale factor."),
    ("Photography and screens", "Enlarging a photo keeps the shape similar; the area of the print grows by the square of the scale factor."),
    ("Packaging and pricing", "A pizza with double the diameter has four times the area, so it should cost far more than twice as much.")])

summ = summary([
    "Similar shapes: equal corresponding angles, corresponding sides in the same ratio.",
    "Scale factor k = new length ÷ original length. Multiply by k to enlarge, divide by k to go back.",
    "Nested triangles (DE ∥ BC) and crossed triangles (AB ∥ DE) are similar; use whole sides.",
    "Extended: area factor = k², volume factor = k³. From an area ratio, square-root to get k; from a volume ratio, cube-root.",
    "Extended: show triangles similar by giving reasons for two pairs of equal angles."])

prac = practice([
    (p("Two rectangles are similar. The smaller rectangle is 5 cm long and 3 cm wide. The larger rectangle is 15 cm long. Find the width of the larger rectangle."),
     "k = 15 ÷ 5 = 3; width = 3 × 3 = <strong>9 cm</strong>"),
    (p("Triangles PQR and XYZ are similar, with P ↔ X, Q ↔ Y and R ↔ Z. PQ = 4 cm, QR = 6 cm and XY = 8 cm. Find YZ."),
     "k = 8 ÷ 4 = 2; YZ = 6 × 2 = <strong>12 cm</strong>"),
    (p("In triangle ABC, D lies on AB and E lies on AC, with DE parallel to BC. AD = 3 cm, DB = 6 cm and DE = 4 cm. Find BC."),
     "AB = 9 cm, k = 9 ÷ 3 = 3; BC = 4 × 3 = <strong>12 cm</strong>"),
    (p("Two similar triangles have areas 12 cm² and 75 cm². A side of the smaller triangle is 4 cm. Find the corresponding side of the larger triangle."),
     "Area factor 75 ÷ 12 = 6.25, so k = √6.25 = 2.5; side = 4 × 2.5 = <strong>10 cm</strong>"),
    (p("Two similar cones have volumes 54 cm³ and 250 cm³.") +
     p("(a) The height of the smaller cone is 9 cm. Find the height of the larger cone. &nbsp;(b) The curved surface area of the smaller cone is 90 cm². Find the curved surface area of the larger cone."),
     "Volume factor 250 ÷ 54 = 125/27, so k = ∛(125/27) = 5/3. (a) 9 × 5/3 = <strong>15 cm</strong> &nbsp;(b) 90 × (5/3)² = 90 × 25/9 = <strong>250 cm²</strong>")])

book = bookrefs([{'section': 'Section 4.4 <em>Similarity</em>', 'pages': '147&ndash;155', 'examples': 'Worked examples on pages 147, 150 and 154', 'exercise': 'Section 4.4, Exercises 6&ndash;9 (pages 147&ndash;154)'}])
res = resources(book, "C4.4 / E4.4", "23 (Core) and 47 (Extended)")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 42: Symmetry",
                     "You will recognise line symmetry and the order of rotational symmetry of 2D shapes, and (Extended) the symmetry properties of prisms, cylinders, pyramids and cones.")]
HTML = lesson(N, "Similarity", "Topic 4: Geometry &middot; Lesson 41", parts)
