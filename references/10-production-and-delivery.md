# 10. Production and delivery

The same document goes to five different places, and each has its own requirements. Decide the target before the build, because two of them change the file after the fact.

## 1. The five targets

| Target | Needs | How |
|---|---|---|
| **Screen** (email, web, chat) | sRGB, tagged, bookmarks, under 5MB | Chromium output, optimise with Ghostscript `/ebook` |
| **Office print** (desktop printer) | A4, no bleed, 200dpi images | Chromium output as is |
| **Commercial print** | 3mm bleed, crop marks, CMYK or PDF/X-4, 300dpi, fonts embedded | Chromium with an oversized page, then preflight and conversion |
| **Archive** | PDF/A-2b or PDF/A-3, embedded fonts, no encryption, output intent | Ghostscript PDF/A conversion, validate with veraPDF |
| **Accessible** | PDF/UA-1: tagged, alt text, language, reading order, bookmarks | Chromium tagged output, then validate with veraPDF |

## 2. Screen

- Compress with `gs -sDEVICE=pdfwrite -dPDFSETTINGS=/ebook -dCompatibilityLevel=1.7`.
- Keep images at 150dpi, downsample anything above 200dpi.
- Target: under 2MB for 20 pages, under 8MB for 100.
- Check that links still work after compression (Ghostscript preserves annotations but can drop named destinations).

## 3. Commercial print

### Bleed and crop marks

Set the page to the trim size plus 6mm in each dimension (A4 becomes 216 x 303mm), place the content 3mm in from every edge, and draw trim marks in the corners. Everything that should bleed extends to the page edge, not to the trim line.

```css
@page { size: 216mm 303mm; margin: 0; }    /* A4 + 3mm bleed all round */
.sheet { position: absolute; inset: 3mm; } /* the trim box */
.bleed-art { position: absolute; inset: 0; }
```

```html
<!-- trim marks: 0.25pt lines, 5mm long, offset 3mm from the trim line -->
<div class="marks">
  <span class="m m-tl"></span><span class="m m-tr"></span>
  <span class="m m-bl"></span><span class="m m-br"></span>
</div>
```

### Colour

- Convert photographs to the printer's CMYK profile and embed it.
- Body text in 100K. Large solids in rich black only if the printer asks.
- Total ink under 300 percent.
- Check that no meaning depends on a colour that clips in CMYK (bright greens and oranges are the usual casualties).

### PDF/X

PDF/X-1a: all fonts embedded, all colour CMYK or spot, no transparency, no layers.
PDF/X-4: allows RGB and transparency with an output intent, which is what modern print workflows expect.

```bash
# PDF/X-3 with an output intent (verify with the printer's preflight)
gs -dPDFX -dBATCH -dNOPAUSE -sDEVICE=pdfwrite \
   -sColorConversionStrategy=CMYK \
   -sOutputFile=out_x3.pdf out.pdf
```

Ghostscript's PDF/X support is real but conservative. For PDF/X-4, use the printer's preflight tool or Acrobat. **Never claim a PDF/X conformance you have not validated.** *Source: ISO 15930.*

## 4. Archive (PDF/A)

```bash
gs -dPDFA=2 -dBATCH -dNOPAUSE -sColorConversionStrategy=RGB \
   -sDEVICE=pdfwrite -dPDFACompatibilityPolicy=1 \
   -sOutputFile=out_pdfa.pdf out.pdf
verapdf --format text out_pdfa.pdf | head -20
```

PDF/A forbids font linking (fonts must be embedded), encryption, JavaScript and audio/video; PDF/A-1 forbids transparency, which PDF/A-2 allows. It requires an output intent and documented colour spaces. *Source: ISO 19005.*

Validate. A file that says "PDF/A" in its metadata and fails veraPDF is worse than a file that never claimed it.

## 5. Accessible (PDF/UA)

- Tag the document: Chromium does this by default, and it needs a correct heading hierarchy, `alt` on images, and a `lang` attribute.
- Add bookmarks for every section.
- Set the document title in the metadata, not the file name.
- Check the reading order: a two-column layout built with absolute positioning can produce a nonsense order.
- Validate with veraPDF, profile PDF/UA-1.

*Source: ISO 14289. Note the PDF Association's own warning that a file can pass every automated check and still fail a screen reader user; test with a real reader when accessibility is a requirement.*

## 6. Metadata

```python
import pypdf
r = pypdf.PdfReader("out.pdf"); w = pypdf.PdfWriter(clone_from=r)
w.add_metadata({
    "/Title": "Q4 infrastructure review",
    "/Author": "Operations",
    "/Subject": "Capacity, cost and risk for the next two quarters",
    "/Keywords": "capacity, cost, risk",
    "/Lang": "en-GB",
})
w.write("final.pdf")
```

Chrome sets the title from `<title>` and leaves the rest empty. Set them.

## 7. File naming

```
2026-12-28_acme_q4-infrastructure-review_v3.pdf
```

- Date first (sorts chronologically), then client or project, then document, then version.
- No spaces, no "final", no "final2", no "copy".
- The version number increments on every delivery, never resets.
- The colophon inside the document carries the same version and the build date.

## 8. Delivery checklist

Before the file leaves your hands:

1. Open the PDF in a viewer and scroll every page.
2. Check the first page and the last page specifically; that is where defects hide.
3. Click two links.
4. Check the file size against the channel (email limits are typically 10 to 25MB).
5. Check the file name.
6. Say what the document is, how many pages, and what changed since the last version.
7. If it goes to a printer, send the print file and the screen file separately, and name them so.

## 9. Compression settings

| Preset | Use | Effect |
|---|---|---|
| `/screen` | 72dpi, smallest | Preview only, never for reading |
| `/ebook` | 150dpi | Email and web delivery |
| `/printer` | 300dpi | Office print |
| `/prepress` | 300dpi, colour preserved | Commercial print, before PDF/X conversion |

```bash
gs -sDEVICE=pdfwrite -dPDFSETTINGS=/ebook -dCompatibilityLevel=1.7 \
   -dNOPAUSE -dBATCH -sOutputFile=out_small.pdf out.pdf
```

## 10. What never to ship

- A PDF whose only page numbers are Chrome's default header and footer.
- A PDF with a URL printed in the margin on every page.
- A PDF with the browser's file path in the metadata title.
- A PDF with a missing font that fell back to Liberation or DejaVu.
- A "PDF/A" that was never validated.
- A print file with no bleed and a colour block that stops at the trim line.

## Sources

- PDF/A (ISO 19005): https://en.wikipedia.org/wiki/PDF/A
- PDF/UA (ISO 14289): https://en.wikipedia.org/wiki/PDF/UA
- PDF/X (ISO 15930): https://en.wikipedia.org/wiki/PDF/X
- ISO 32000-2 (PDF 2.0): https://www.iso.org/standard/75839.html
- veraPDF: https://verapdf.org/
- PDF Association: https://pdfa.org/
- Ghent Workgroup: https://gwg.org/
