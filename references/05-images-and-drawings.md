# 05. Images and drawings

An image in a document has one of four jobs: evidence (a photograph of the thing), explanation (a diagram), decoration (a texture or colour field), or identity (a logo). Each has different rules, and decoration is the one that gets documents into trouble.

## 1. Resolution

| Job | Print (300dpi) | Screen |
|---|---|---|
| Photograph, full width (170mm) | 2000px wide | 1400px wide |
| Photograph, half width (85mm) | 1000px wide | 800px wide |
| Screenshot in a figure | capture at 2x, place at 1x | 1x |
| Line art, logo, icon | SVG, or PNG at 600dpi | SVG |
| Diagram | SVG | SVG |

The rule: **the image's pixel width divided by its placed width in inches must be 300 or more** for print. A 1000px image placed 170mm (6.7in) wide is 149dpi and will look soft. The gate in `09-verification.md` reads the image list from the PDF and reports the effective dpi of every raster.

Never upscale a raster. If the only source is small, either place it smaller or redraw it as a vector.

## 2. Formats

| Format | Use | Avoid |
|---|---|---|
| SVG | Diagrams, charts, line art, icons | Text-heavy artwork (font substitution), filters |
| PNG | Screenshots, transparency, flat colour | Photographs (large files) |
| JPEG | Photographs | Text, line art, logos (artefacts) |
| WebP, AVIF | Not for print PDFs | Anything a printer will open |
| PDF (vector) | Imported artwork from Illustrator or Inkscape | Never nest a PDF page as a raster when you can embed it vector |

For a print PDF, flatten transparency or let the PDF/X-4 workflow handle it. For a screen PDF, transparency is fine.

## 3. Colour and profiles

- Convert photographs to the output space once, at export, and embed the profile. For screen, sRGB (IEC 61966-2.1). For press, the printer's CMYK profile (FOGRA39 for coated in Europe, GRACoL in the US). *Judgement plus ISO 12647 practice; confirm the profile with the printer.*
- Keep screenshots in sRGB. A screenshot converted to CMYK looks muddy.
- Never mix an untagged image with a tagged one in the same document; the viewer guesses.

## 4. Placing images

- **One image per idea.** Two images side by side must be compared, and if they are, they get a shared caption that says what to compare.
- **Align the image to the text block**, not to the page edge, unless it bleeds deliberately.
- **Full width or column width.** An image at 87 percent of the column looks like a mistake.
- **Crop to a stated ratio** (3:2, 16:9, 1:1) and keep the same ratio through the document.
- **No frames** unless the image needs separation from the page (a screenshot on white does; a photograph does not). A 0.5pt `rule_strong` border is enough.
- **Never place text inside an image** when the text can be live type. It cannot be searched, selected, translated or read by a screen reader.

```html
<figure>
  <img src="assets/fig-01.png" alt="Measured stroke width by export size, Rime mark">
  <figcaption><b>Figure 1.</b> Stroke width at eight export sizes. The 16px row is the failure point.</figcaption>
</figure>
```

## 5. Captions and credits

- Caption **below** the figure, above the table. One convention per document.
- Number figures and tables separately: Figure 1, Table 1.
- The caption says what the reader should see, not what the image is. "Stroke width falls below 1.5px at 16px" beats "a chart of stroke widths".
- Credit the source in the caption or in a separate credits block: "Source: company filings, 2025."
- Keep the caption at 9pt, `ink3`, measure no wider than the figure, 1.35 leading.

## 6. Alt text and accessibility

Every image needs `alt`. For a PDF that claims accessibility (PDF/UA), the alt text must reach the tag tree, which Chromium does when the image has `alt` and the document is tagged.

- Describe the content and the point, in one sentence. "Bar chart: latency falls from 480ms to 120ms between January and June" not "chart".
- Decorative images get `alt=""`, so assistive technology skips them.
- A complex diagram gets a short alt plus a longer description in the body text.

## 7. Drawings and line art

If you must draw (a schematic, a mark, an annotated screenshot):

- **Stroke weights**: 1pt for outlines at final size, 0.5pt for internal detail, 2pt for emphasis. Never below 0.25pt, which disappears in print.
- **One line weight per meaning.** If everything is 1pt, nothing is emphasised.
- **Snap to an 8px grid** in the source, so curves and corners align when scaled.
- **Text in drawings** should be live SVG text where possible, at the same size as the document's label style.
- **Colour**: one accent plus ink plus a grey. Drawings that use five colours look like clip art.
- **Annotate with leaders**, not arrows crossing the artwork. A leader is a 0.5pt line with a 2px dot at the end.

## 8. Decoration

Allowed, sparingly:
- A full-bleed colour field on a cover or section opener.
- A hairline rule.
- A large numeral or letter as a watermark at 4 percent ink.

Not allowed:
- Stock icons next to headings.
- Gradients as backgrounds.
- Shadows on boxes.
- Emoji as bullets.
- A "hero image" on a report cover that has nothing to do with the report.

## 9. Verification

The image gate reports, for every raster in the PDF: placed size, pixel size, effective dpi, colour space, and whether it is interpolated. It fails if any raster is under 200dpi at its placed size for print output, or under 120dpi for screen.

## Sources

- WCAG 2.2 SC 1.1.1 Non-text Content: https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html
- PDF/UA (ISO 14289), as described at https://en.wikipedia.org/wiki/PDF/UA
- ISO 12647 colour management for print (standard; confirm the profile with the printer)
- PDF/X (ISO 15930): https://en.wikipedia.org/wiki/PDF/X
