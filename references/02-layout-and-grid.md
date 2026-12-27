# 02. Layout and grid

A page is a rectangle with a text area, a margin, and a set of repeating elements. Get the rectangle and the text area right and the document looks professional before a word is set.

## 1. Page sizes

| Series | Size (mm) | Ratio | Use |
|---|---|---|---|
| A4 | 210 x 297 | 1:1.414 | Default for reports, papers, briefs, most office PDFs |
| A5 | 148 x 210 | 1:1.414 | Books, manuals, pocket guides |
| A3 | 297 x 420 | 1:1.414 | Posters, large tables, wall charts |
| A4 landscape | 297 x 210 | 1.414:1 | Wide tables, timelines, slide-like one-pagers |
| B5 | 176 x 250 | 1:1.42 | Books (common in Asia and Europe) |
| US Letter | 215.9 x 279.4 | 1:1.294 | Only when the audience is US-based and expects it |

The A series is defined by ISO 216: each size is half the previous one and all share the ratio 1 to the square root of 2, so folding or scaling never changes the proportions. *Source: ISO 216, as described at https://en.wikipedia.org/wiki/ISO_216.*

**Choose A4 unless there is a reason not to.** A US audience reading a Letter document printed on A4 paper (or the reverse) gets a rescaled page with margins that no longer hold. For screen-only PDFs, A4 is still the safest default because every viewer and printer knows it.

## 2. Margins

Margins are the most visible decision after the typeface, and the one agents most often leave at a default.

Rules:
- **Side margins at 15 percent of the page width or more.** On A4 that is 31.5mm each side. For a single column of 10pt text, 20mm to 26mm is the practical range because the measure, not the margin, is the real constraint (see 01-typography, section 4).
- **Bottom margin never smaller than the top.** The optical centre sits above the geometric centre, so a page with equal top and bottom margins looks bottom-heavy.
- **Inner margin carries the binding.** Duplex documents add a gutter of 5mm to 10mm to the inner edge, which means mirrored margins: `@page :left` and `@page :right` in CSS.
- **Nothing is printed in the margin** except running heads, folios and deliberate marginalia. The verification gate checks this by rasterising the page.

| Style | Top | Outer | Inner | Bottom | Notes |
|---|---|---|---|---|---|
| Monograph (A4) | 24 | 26 | 22 (+8 gutter) | 30 | Generous, book-like |
| Corporate report (A4) | 22 | 20 | 20 | 26 | Tight enough for tables |
| Research paper (A4) | 20 | 18 | 18 | 22 | Two columns, 7mm gutter |
| Magazine (A4) | 18 | 16 | 16 | 22 | 3 columns, 3mm bleed |
| Policy brief (A4) | 16 | 18 | 18 | 18 | Two pages, dense |
| Manual (A5) | 16 | 14 | 16 (+6 gutter) | 18 | Step numbering in the margin |

Values in millimetres. These are the defaults in `assets/themes/*.json`; change them there, not in the CSS.

## 3. The classical canon, if you want a defensible geometry

The Van de Graaf canon divides a page into ninths to place the text block. Construction:

1. Draw the page rectangle.
2. Draw both diagonals.
3. From each top corner, draw a line to the opposite bottom corner of the other half, giving two long diagonals that cross the centre.
4. From the top-left corner, draw a line to the point where the right-hand long diagonal meets the bottom edge, and mirror it on the other side.
5. The intersections with the page diagonals give the top of the text block and the inner margin.
6. Drop verticals and horizontals from those intersections to complete the text block.
7. The result: the text block has the same proportion as the page, and the margins sit in the ratio 2:3:4:6 (inner:top:outer:bottom).
8. Check: the text block should not exceed 75 percent of the page width.
9. If it does, increase the outer margin rather than shrinking the type.

This is a construction aid, not a law. It gives an asymmetric page with a larger bottom and outer margin, which is the visual signature of professionally set books. *Judgement, following Bringhurst's account of the canon.*

## 4. The baseline grid

Set one vertical unit and put everything on it. In print, the baseline is the body leading: 10pt type at 1.45 leading gives a 14.5pt baseline. In CSS, express it in millimetres or points and use it for every vertical gap.

```css
:root {
  --baseline: 4.2mm;          /* 14.5pt at 10pt/1.45 */
  --space-1: calc(var(--baseline) * 1);
  --space-2: calc(var(--baseline) * 2);
  --space-3: calc(var(--baseline) * 3);
  --space-4: calc(var(--baseline) * 4);
}
```

Spacing between blocks is 1, 2, 3 or 4 baselines, never an arbitrary number. Headings take more space above than below: an H2 gets 3 baselines above and 1 below. This single rule removes most of the "floating text" feel in agent-made documents.

## 5. Columns

| Columns | When | Gutter |
|---|---|---|
| 1 | Reports, briefs, books, anything with long prose | n/a |
| 2 | Papers, manuals, long reports with figures | 6 to 8mm |
| 3 | Magazine, editorial, image-led pages | 4 to 6mm |
| 12 | Only as a mental model for aligning blocks, not as visible columns | 4mm |

- **Never use two columns for a document under 4 pages.** Columns fragment short text.
- **Never use a single column of 10pt text across a full A4 landscape page.** At 257mm of measure you get about 120 characters. Landscape needs two or three columns, or bigger type.
- **Figures may cross columns** (a full-width figure in a two-column paper). Mark it as a full-width block and place it at the top of a page, never mid-column.

```css
.cols-2 { column-count: 2; column-gap: 7mm; column-rule: 0.3pt solid var(--rule); }
.figure--full { column-span: all; }
```

## 6. Page furniture

Furniture is what repeats: running head, folio, section marker, rules. It is what makes a 20-page document feel navigable.

- **Running head**: verso (left page) carries the document title, recto (right page) carries the current section. Set in the label face, 8pt to 9pt, uppercase or small caps, tracked 0.05em, in `ink3`.
- **Folio (page number)**: outer bottom corner for books and reports; bottom centre for papers and manuals. 9pt, same colour as the running head. Never on the cover, never on a full-page image.
- **Rules**: a hairline (0.3pt to 0.5pt) under the running head separates furniture from content. It is decorative, so it does not need 3:1 contrast, but it must not be so light it disappears in print (below about 15 percent black it will).
- **Section markers**: in long documents, a running section name in the outer margin, aligned to the top of the text block.
- **Numbering**: folios start at 1 on the first content page, not on the cover. Front matter uses roman numerals if the document is book-length.

In CSS, page furniture lives in `@page` margin boxes, which Chromium supports:

```css
@page {
  size: A4;
  margin: 22mm 20mm 26mm 20mm;
  @top-left  { content: string(doctitle); font: 500 8pt "Inter"; letter-spacing: .05em; color: #5B656D; }
  @top-right { content: string(section);  font: 500 8pt "Inter"; letter-spacing: .05em; color: #5B656D; }
  @bottom-right { content: counter(page); font: 500 9pt "Inter"; color: #5B656D; }
}
h1 { string-set: section content(); }
```

Verified on Chromium 159 headless: margin boxes render and `counter(page)` works, but `string-set` is **not** supported, so running section names must be set per chapter with a class. See `07-engines.md` for the measured capability table.

## 7. Front matter and back matter

| Part | Contents | Folio |
|---|---|---|
| Cover | Title, subtitle, author, date, one image or none | none |
| Inside cover | Version, audience, document ID, licence | none |
| Contents | Section titles with page numbers, one level or two | roman or none |
| Summary | One page, the decision or finding first | 1 |
| Body | Sections per the template | arabic |
| Appendix | Raw data, checklists, long tables | continues |
| Colophon | Build date, tools, fonts, licence | last page |

Contents pages are generated, never hand-written. In Chromium, use a two-pass build: render once, read the page numbers of each heading from the DOM audit, then write them into the contents and render again. `scripts/build.py --toc` does this.

## 8. Covers

A cover has four jobs: identify the document, identify the author, date it, and set the tone. Rules:

- **One image or none.** A cover with three images is a collage.
- **Title at 3 to 5 times body size.** If the title is under 24pt it is not a cover, it is a title block.
- **No more than three text elements** (title, subtitle, author/date).
- **Full-bleed colour or white.** A colour block that stops 10mm short of the edge looks like a mistake. If the printer trims, extend the block 3mm past the trim line (bleed).
- **The cover is not page 1.** No folio, no running head.

## 9. Break control

- Section openers start on a new page in book style, and simply after 3 baselines in report style.
- Never break inside a figure, table, card, callout or code block.
- Never leave a heading alone at the foot of a page (`break-after: avoid`).
- Never leave a single line of a paragraph at the top or bottom of a page (`orphans: 3; widows: 3`).
- A table that breaks must repeat its header row (`thead { display: table-header-group; }`).
- A list of fewer than 6 items should not break across pages.

## 10. Failure modes to check

| Symptom | Cause | Fix |
|---|---|---|
| Text touches the page edge | margin set to 0, or a wide table forcing overflow | constrain the table, wrap it, or reduce columns |
| Bottom margin smaller than top | default Word margins, or a footer added inside the text area | set the bottom margin explicitly, place the folio in a margin box |
| Content ends mid-page with a big gap | a forced page break before a section | remove the break, use `break-before: auto` for reports |
| Two-column page with a full-width figure mid-page | figure placed in the flow | move to page top with `column-span: all` |
| Running head collides with the first line | top margin too small for the furniture | top margin at least 18mm, furniture inside the margin box |
| Page count balloons | 4 cards per page when 6 fit, or over-generous leading | check the page budget in the template |

## Sources

- ISO 216 paper sizes: https://en.wikipedia.org/wiki/ISO_216
- CSS Paged Media, page and margin boxes: https://developer.mozilla.org/en-US/docs/Web/CSS/@page
- Typst page setup guide: https://typst.app/docs/guides/page-setup/
- Butterick, page margins: https://practicaltypography.com/page-margins.html
- Bringhurst, *The Elements of Typographic Style* (book)
