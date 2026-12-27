# 09. Verification: the ten gates

A document is finished when the gates pass, not when the page looks right in a preview. Preview size hides the three defects that matter most: overflow into the margin, a heading stranded at a page foot, and a font that silently fell back.

Run:

```bash
python3 scripts/build.py document.html --out out.pdf --theme assets/themes/report.json \
        --toc --bookmarks --check
```

`--check` runs every gate and prints a table. Any FAIL exits non-zero.

## Gate 1. Page geometry

- Page size and orientation match the theme, to within 0.5pt.
- Page count is within the template's budget (a 2-page brief that renders 5 pages fails).
- No blank page, no page with a single line on it.

```bash
pdfinfo out.pdf | grep -E 'Pages|Page size'
```

## Gate 2. Fonts

- Every font is embedded and subset: `pdffonts` shows `emb = yes` for every row.
- No Type 3 fonts (bitmap glyphs, which print badly).
- The intended families are present. A document that asked for Source Serif 4 and shipped Liberation Serif has a font loading bug.

```bash
pdffonts out.pdf
```

## Gate 3. Text integrity

- Every required string appears in the extracted text. Supply a `--expect strings.txt`, one per line.
- Normalise before comparing: ligatures (`ﬁ` to `fi`), curly quotes, and whitespace runs. Chromium emits real ligature glyphs, so a naive `"fi"` match fails against `"ﬁ"`.
- No tofu: the extracted text contains no `□`, `\ufffd`, or missing-glyph markers.
- Word count is within 5 percent of the source content.

```python
text = page.get_text()
text = text.replace("\ufb01", "fi").replace("\ufb02", "fl")
```

## Gate 4. Margins and bleed

- Rasterise every page at 100dpi.
- The margin band (outside the text block, inside the trim) must contain no ink, except inside the running-head and folio margin boxes.
- If the theme declares bleed, allow ink in the 3mm bleed band but flag anything within 2mm of the trim line that is not a deliberate full-bleed element.

```python
from PIL import Image
im = Image.open(png).convert("L")
band = im.crop((0, 0, left_px, im.height))
ink = sum(1 for p in band.getdata() if p < 245)
```

This gate catches the failure that visual review at 40 percent zoom always misses: a table 4mm too wide, a figure whose caption runs into the gutter.

## Gate 5. Overflow and collision

Measured on the rendered PDF by `scripts/check_pdf.py` (and on the source HTML by the same script):

- Every element's bounding box sits inside the page content box.
- No two text blocks overlap.
- No text sits on a filled shape it cannot be read against (below 3:1), which is how an SVG label on a swatch gets caught.
- No element has `scrollWidth > clientWidth` (clipped text).
- No heading is the last element on a page (`break-after: avoid` plus a position check).
- Every table has a `thead` if it breaks.
- Every `<img>` has a non-empty `alt`, unless marked decorative.
- No `<a>` without an `href`.

## Gate 6. Colour

```bash
python3 scripts/contrast.py --theme assets/themes/report.json
```

- Every declared text pair clears 4.5:1 WCAG and its APCA minimum.
- Bands and status colours clear 4.5:1 on paper.
- No colour is used in the document that is not in the theme (the audit collects computed colours from the DOM and diffs them against the theme).

## Gate 7. Links, contents and navigation

- The number of link annotations in the PDF matches the number of `<a href>` in the HTML.
- Internal links resolve to a page inside the document.
- Bookmarks exist for every H1 and H2, and point to the right page.
- A contents page exists when the document is over 8 pages, and **every number on it equals the page its heading is really set on**. The gate reads the contents page out of the built PDF, locates each entry's heading by text and type size (not text alone, because the contents page repeats every title at body size), and fails on any mismatch. It also fails when a heading appears at heading size on more than one page, because then no single number can be right.

```python
len(pypdf.PdfReader("out.pdf").pages[i]["/Annots"])
```

## Gate 8. Images

- Every raster is at least 200dpi at its placed size for print, 120dpi for screen.
- No image is upscaled (pixel width below placed width in points at 72dpi).
- Every image has a caption.
- Colour space is declared.

## Gate 9. Metadata and tagging

- Title, author, subject, language set.
- `Tagged: yes` when the document claims accessibility.
- PDF version compatible with the audience (1.7 is safe; 2.0 only if the reader's tooling supports it).

## Gate 10. File validity

```bash
qpdf --check out.pdf
```

- No structural errors, no broken xref.
- For archival or accessibility claims, validate with veraPDF: `verapdf --format text out.pdf` must report compliant for the claimed profile (PDF/A-2b, PDF/UA-1).

## The visual gate

The tenth gate is mechanical; the eleventh is your eyes.

Render every page to an image at 100 to 150dpi and look at each one. Not a contact sheet at thumbnail size: full pages, in order, at a size where you can read the text. Check:

1. Nothing overflows or collides.
2. No heading is stranded at the foot of a page.
3. No table or figure is split badly.
4. The heading ladder is visibly consistent.
5. The running heads and folios are on every content page and absent from the cover.
6. Nothing in the margin.
7. Widows and orphans.
8. The last page is not a stub.

Two of these checks (overflow and margin ink) are also automated, because the eye at 100 percent still misses a 2mm overrun on a dense page. Automate what can be measured, then look at what cannot.

## Recording the result

`build.py --check` writes `out.check.json` with every gate's result, the engine version, the theme hash, the font list and the page count. Ship it next to the PDF when the document matters. It is the difference between "it looks fine" and "here is the evidence that it is correct".

## Sources

- qpdf: https://qpdf.readthedocs.io/
- veraPDF (PDF/A and PDF/UA validation): https://verapdf.org/
- WCAG 2.2, SC 1.4.10 Reflow and 1.4.12 Text Spacing: https://www.w3.org/WAI/WCAG22/Understanding/reflow.html
- PDF/UA (ISO 14289): https://en.wikipedia.org/wiki/PDF/UA
- PDF/A (ISO 19005): https://en.wikipedia.org/wiki/PDF/A
