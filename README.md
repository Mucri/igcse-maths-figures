# igcse-maths-figures

Cambridge IGCSE Mathematics 0580 (2025-2027): 70 Canvas lessons, 9 topic quizzes and one Common Cartridge, built for Empiras Global Academy.
The lesson figures are served from this repository (raw.githubusercontent.com), so it must stay **public**.

## Layout

| Path | What it is |
|---|---|
| `tools/plan.py` | The 70-lesson map: syllabus codes, titles, slugs, syllabus pages, topic boundaries, file names |
| `tools/builder.py` | Canvas Lite HTML components and the format checker (`check`) |
| `tools/figs.py` | SVG figure helpers (plotted from computed points), rendered to PNG with `rsvg-convert -z 2` |
| `tools/lessons/lNN.py` | One lesson's content; `fig_lNN.py` draws its figures into `lNN-<slug>/` |
| `tools/videos.py` | Checked videos per lesson (`V[n]`), filled into the `__VIDEOS__` placeholder |
| `tools/render.py N ...` | Writes `out/<file>.html` and runs the checks |
| `tools/shots.py N ...` | Screenshots at 1000 px and 375 px, reports overflow and broken images |
| `tools/quizzes/igcse-quizNN-<slug>-source.md` | text2qti source for the quiz after topic NN |
| `tools/build_cartridge.py OUT.imscc out tools/quizzes` | Builds the Canvas cartridge: one module, topic sub-headers, lessons, then each topic's quiz |
| (private repo `Mucri/igcse-maths-wix`) | Saved copy of every Wix article (text, links, textbook pages), so runs never need the Wix dashboard |
| `out/` | Rendered Canvas-ready lesson HTML (one file per lesson) |
| `PROGRESS.md` | Which lessons, quizzes and checks are done |

## Lesson brief

- **Look:** the card/frame appearance of the AS Maths 9709 Lesson 11 reference page (set 5 Dec 2026): navy rounded header; framed objectives card (orange left border); section headings and text directly on the page background; worked examples framed with a navy top border; figures in white framed boxes with captions below; tables with navy header rows; videos in white boxes; misconceptions as red/green strips; 2 x 2 application cards; practice questions in white boxes with a green "See the answer" button; resources in light boxes with an orange left border; green end pill; navy Coming Next box; navy rounded footer. All of this is built into `tools/builder.py`: use its components, do not hand-style.
- **No Wix in lessons:** lesson pages never mention Wix, the Wix course or anything copied from it as a source (the checker rejects "wix" and outside revision sites). The Wix copy is only a build source and may be mentioned in commit messages and reports.
- **Additional Resources:** cite the textbook (chapter or section, pages, and worked examples and exercises when known) and the syllabus only.

- Canvas Lite HTML: inline styles only; no `<style>`, `class`, `<script>`, `<svg>`, grid or flex; pure ASCII output (the builder converts symbols to entities); answers in `<details>` "See the answer" buttons.
- Section order: Learning Objectives (Core C and Extended E rows, quoted from the syllabus, with prior knowledge) > Introduction > 2-4 numbered teaching sections with worked examples, figures and "Take care" notes > Watch and Learn (videos) > Common Misconceptions (exactly 2 pairs) > Real-World Applications (4) > Summary > Key Terms (last lesson of each topic only) > Practice Questions > Additional Resources > End badge > Coming Next.
- Content: cover everything in the matching Wix article (private repo `Mucri/igcse-maths-wix`, `articles/`), checked against the 0580 syllabus (Extended tier, all Core content included) and the textbook: Rayner, Bettison and Taylor, *Complete Mathematics for Cambridge IGCSE Extended*, 5th edition, OUP 2018 (use the textbook page numbers noted in the Wix article or the book itself; in the lesson, cite them as the textbook's pages, never as Wix's).
- Practice questions: exactly 5, Cambridge 0580 exam style (Paper 2 and Paper 4 wording: "Work out", "Show that", "Give your answer in standard form", "correct to 3 significant figures"), graded easy to challenging, no mark allocations, every answer worked out and checked in code where it is numerical.
- Videos: at most 3 per lesson, each 10 minutes or shorter with length confirmed and embedding allowed. Check the video already linked in the Wix article first. Never open or play videos in the user's browser to check them.
- Figures: drawn with `figs.py`, PNG in `lNN-<slug>/`, numbered Figure N.k, with alt text.
- Quizzes: after the last lesson of each topic, one Canvas quiz (text2qti), 15 questions, 1 point each, mixed multiple choice and numerical, exam style, covering every lesson of the topic.
