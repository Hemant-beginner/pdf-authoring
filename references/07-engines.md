# 07. Engines: what to build the PDF with

Five engines matter. Pick by what the document needs, not by what you know best.

| Engine | Best at | Weak at |
|---|---|---|
| **HTML + CSS + headless Chromium** | Everything ordinary: reports, briefs, papers, manuals, books. Full CSS layout, webfonts, SVG, tables, page margin boxes | No `string-set`, no `target-counter`, no generated outline, no PDF/A output. Hyphenation unreliable in headless builds |
| **Typst** | Long documents with maths, references, footnotes, automatic contents, fast builds | Smaller ecosystem; a new syntax to learn; not installed everywhere |
| **LaTeX** | Mathematics, citations, journal templates, anything with an official class file | Heavy install, fragile packages, slow iteration, ugly defaults unless a class is used |
| **WeasyPrint** | Paged media features Chromium lacks: `string-set`, `target-counter`, PDF bookmarks, PDF/A-3 output | CSS support lags Chromium; no JS; some flexbox and grid gaps |
| **ReportLab / pypdf** | Programmatic generation at scale, form filling, stamping, merging, post-processing | You build the layout yourself, in code, with no CSS |

Conversion tools (pandoc, LibreOffice) are for input you did not author (a .docx someone sent you, a Markdown file). They are not a design tool.

## 1. Chromium, the default

```bash
google-chrome --headless --disable-gpu --no-sandbox \
  --no-pdf-header-footer \
  --print-to-pdf=out.pdf \
  --virtual-time-budget=5000 \
  file:///abs/path/document.html
```

Flags that matter:

- `--no-pdf-header-footer` removes Chrome's default header (title, URL) and footer (date, page x of y). Without it every page gets a URL printed at the top, which is the single most common tell in agent-made PDFs.
- `--print-to-pdf-no-header` is the older spelling of the same thing.
- `--virtual-time-budget=5000` lets webfonts, images and scripts settle before printing. Without it a slow font swap can print a fallback face.
- `--disable-gpu --no-sandbox` for containers. Harmless elsewhere.
- Chrome's `--header-footer` template flags are not needed if you use `@page` margin boxes.

CSS requirements:

```css
@page { size: A4; margin: 22mm 20mm 26mm 20mm; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
```

`print-color-adjust: exact` is what keeps background colours and tints in the PDF. Without it Chrome prints white boxes where the design has colour.

### Measured capabilities

Tested 2026-12-28 with Chromium 159 headless on Linux, by building probe documents and inspecting the output with `pdftotext`, `pdfinfo`, `pdffonts` and PyMuPDF. Run `scripts/probe_engine.py` on your machine to reproduce.

| Feature | Result | Note |
|---|---|---|
| `@page { size: A4; margin: ... }` | works | page is exactly 595 x 842pt |
| Named pages `@page wide { size: A4 landscape }` | works | landscape page inside a portrait document |
| `@page :left` / `:right` mirrored margins | works | for duplex |
| Margin boxes `@top-left`, `@bottom-right` | works | running heads and folios without extra tooling |
| `counter(page)` | works | `P1`, `P2` |
| `counter(pages)` | works | total page count |
| `string-set` / `string()` running section names | **not supported** | set the running head per chapter with a class |
| `target-counter()` for contents page numbers | **not supported** | two-pass build, see below |
| PDF outline / bookmarks from headings | **not generated** | add them afterwards with pypdf, see below |
| `print-color-adjust: exact` | works | backgrounds and tints survive |
| `position: fixed` | repeats on every page | useful for a bleed bar, dangerous for anything else |
| `break-inside: avoid` on cards, figures, tables | works | keeps blocks whole |
| `break-after: avoid` on headings | works | no heading stranded at the foot |
| `columns` (multi-column) | works | column balancing is approximate |
| `hyphens: auto` with `lang` | **did not fire** in this build | do not rely on hyphenation; prefer ragged right |
| Tagged PDF | yes, by default | `pdfinfo` reports `Tagged: yes` |
| Fonts embedded and subset | yes | verify with `pdffonts` |
| Ligatures in extracted text | yes (`ﬁ` for `fi`) | normalise before comparing strings |
| PDF/A, PDF/X | no | post-process, see 10-production-and-delivery |

### Two-pass contents pages

Because Chrome cannot compute a page number for a link target, do this:

1. Render the document with placeholder page numbers.
2. Locate each heading's text in the rendered PDF (`page.search_for(text)` in PyMuPDF) and record the page.
3. Write the real numbers into the contents page.
4. Render again, and repeat until the numbers stop changing (the contents page can change the pagination).

`scripts/build.py --toc` implements exactly this loop, and `--bookmarks` writes the PDF outline from the same locations.

### Post-processing with pypdf

```python
import pypdf
r = pypdf.PdfReader("out.pdf"); w = pypdf.PdfWriter(clone_from=r)
w.add_outline_item("1. Introduction", 2)          # page index, zero-based
w.add_metadata({"/Title": "Document title", "/Author": "Author", "/Lang": "en"})
w.write("final.pdf")
```

pypdf also sets metadata that Chrome leaves as the HTML title, and merges or stamps pages (page numbers, watermarks, a confidentiality footer).

## 2. Typst

Use Typst when the document is long, has maths, or needs real automatic contents, footnotes and cross-references.

```typst
#set page(paper: "a4", margin: (top: 24mm, bottom: 30mm, inside: 22mm, outside: 26mm))
#set text(font: ("Source Serif 4", "Inter"), size: 11pt, lang: "en")
#set par(justify: true, leading: 0.65em)
#set heading(numbering: "1.1")

#outline(title: "Contents", indent: auto)

= Introduction
Body text.
```

Typst produces a tagged PDF with bookmarks, handles footnotes and references properly, and builds a 100-page document in under a second. *Source: https://typst.app/docs/guides/page-setup/.*

## 3. LaTeX

Use LaTeX only when a venue supplies a class file (IEEEtran, acmart, llncs, a journal's own) or the document is maths-heavy.

```latex
\documentclass[11pt,a4paper]{article}
\usepackage[margin=25mm]{geometry}
\usepackage{fontspec}
\setmainfont{Source Serif 4}
\begin{document}
\tableofcontents
\section{Introduction}
\end{document}
```

Compile twice for contents and references. Do not hand-tune spacing in LaTeX; if the output looks wrong, the class or the font is wrong.

## 4. WeasyPrint

The engine to reach for when the document needs what Chromium lacks: running section names, contents page numbers computed by the renderer, and PDF bookmarks.

```python
from weasyprint import HTML, CSS
HTML("document.html").write_pdf("out.pdf", stylesheets=[CSS("print.css")])
```

Documented support for `string-set`, `target-counter(attr(href), page)`, `bookmark-level` and PDF/A variants. *Source: https://doc.courtbouillon.org/weasyprint/latest/.* Not verified in this build because WeasyPrint is not installed in this environment; test one page before committing a long document to it.

## 5. ReportLab and pypdf

ReportLab for generated documents where the layout is data-driven (invoices, certificates, labels, per-record reports). pypdf for everything after the fact: merging, stamping, metadata, bookmarks, encryption, page extraction.

```python
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
doc = SimpleDocTemplate("out.pdf", pagesize=A4, leftMargin=72, rightMargin=72)
doc.build([Paragraph("Title", getSampleStyleSheet()["Title"])])
```

Do not build a designed document in ReportLab. You will spend the time on layout primitives that CSS gives you for free.

## 6. Choosing in one line

- Ordinary professional document, no maths: **Chromium**.
- Long, maths, references, or you want contents and bookmarks generated: **Typst**.
- A venue template exists: **LaTeX**.
- Needs `string-set` or generated contents page numbers and you cannot do two passes: **WeasyPrint**.
- Data-driven at scale, or post-processing: **ReportLab / pypdf**.
- You were handed a .docx: **LibreOffice** to PDF, then check the result page by page. Do not trust the conversion.

## 7. Determinism

A PDF that changes on every build cannot be reviewed.

- Pin the engine version and record it in the document's colophon.
- Ship the fonts in the repo and load them with `@font-face`; never depend on system fonts.
- Set the PDF metadata explicitly (title, author, language, subject), because Chrome takes it from the HTML `<title>`.
- Do not print timestamps or "generated on" lines unless the reader needs them; they make every build different.
- Run the gates in `09-verification.md` on the final file, not on the HTML.

## Sources

- MDN, `@page` and page margin boxes: https://developer.mozilla.org/en-US/docs/Web/CSS/@page
- Typst page setup: https://typst.app/docs/guides/page-setup/
- WeasyPrint documentation: https://doc.courtbouillon.org/weasyprint/latest/
- pypdf documentation: https://pypdf.readthedocs.io/
- ReportLab user guide: https://docs.reportlab.com/
- ISO 32000-2 (PDF 2.0): https://www.iso.org/standard/75839.html
- Chromium headless print-to-PDF, measured on 2026-12-28 with Chromium 159 (see `scripts/probe_engine.py`)
