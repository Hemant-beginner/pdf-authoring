---
name: pdf-authoring
description: Build professional PDFs with a measured layout system: page geometry, type scale, heading hierarchy with colour coding by importance, images, flowcharts and diagrams, 40 field templates, and ten verification gates. Use when asked to create, format, typeset or redesign a PDF, report, paper, brief, manual, book or datasheet, or when a document has to look professionally produced rather than exported from a word processor.
license: MIT
---

# PDF authoring

A system for making PDFs that look like a professional produced them. Not a template gallery: a small set of measured decisions, applied consistently, then verified.

Everything here is engine-agnostic. The default path is HTML plus print CSS plus headless Chromium, because every coding agent can run it. Typst, LaTeX, WeasyPrint and ReportLab are supported routes with their own notes in `references/07-engines.md`.

## When to use this

Use it when the user asks for a PDF, a report, a paper, a brief, a manual, a book, a datasheet, a proposal, a CV, a poster, or says the current document "looks bad", "looks like a word document", or asks for it to look professional, well formatted, or designed.

Do not use it for a one-page text answer the user wants in chat. Do not use it for slides; use a presentation skill. Do not use it to restyle someone's .docx into a different document; convert, then verify page by page.

## The 60-second path

```bash
# 1. pick a template and scaffold a document
python3 scripts/newdoc.py --template tech-design-doc --out mydoc/

# 2. write the content into mydoc/index.html (the sections are already there)

# 3. build, add contents and bookmarks, run every gate
python3 scripts/build.py mydoc/index.html --theme assets/themes/report.json \
        --out mydoc/document.pdf --toc --bookmarks --check
```

If `build.py` reports a FAIL, fix the page, not the gate.

## The pipeline

### Stage 0. Frame it

Answer five questions before writing a line:

1. Who reads it, and what do they do with it? (decide, learn, check, cite, keep)
2. Print or screen? This decides colour space, image resolution and bleed.
3. How long? This decides style and whether there is a contents page.
4. Which field? This picks the template, which supplies the section order and the evidence conventions.
5. What is the one sentence the reader must remember? That sentence is the summary block.

### Stage 1. Set the system

Never start from a blank page with default CSS. Start from a theme:

| Theme | For | Page | Body |
|---|---|---|---|
| `assets/themes/book.json` | monographs, theses, long reports | A4, 1 col, generous | serif 11pt/1.5 |
| `assets/themes/report.json` | reports, proposals, white papers | A4, 1 col | serif 10pt/1.45 |
| `assets/themes/paper.json` | papers, preprints, specs | A4, 2 col | serif 10pt/1.4 |
| `assets/themes/editorial.json` | features, portfolios, annual reports | A4, 3 col, bleed | serif 10pt/1.42 |
| `assets/themes/brief.json` | briefs, leaflets, datasheets | A4, 2 col | sans 10pt/1.42 |

A theme sets: page size and margins, grid and baseline, type scale, font families, the full palette, the heading ladder and the furniture. Change a theme, not a page.

### Stage 2. Structure before prose

Take the template's section list. Each section has a job, a word budget and a note on what goes in it. Write to that budget. A section that overruns by 300 words is a structural problem, not a writing problem.

Never invent a section order when the field has one. The template's order is what makes the document legible to its readers.

### Stage 3. Compose

- Body copy: 9.5pt minimum, 1.40 to 1.55 leading, 45 to 90 characters per line, 66 target.
- Headings: four visible levels maximum, every level encoded twice (size and space, plus colour or weight). No level skipped.
- Tables: header row in `tint`, `rule_strong` rule under it, numbers right-aligned, units in the header.
- Figures: caption below, numbered, alt text, source line.
- Callouts: four types only (note, do, warning, stop), maximum two per page, always labelled.
- Summary block: on every document over 4 pages, conclusion first, one page.

### Stage 4. Draw the evidence

Flowcharts, architecture diagrams, sequence diagrams, state machines, charts. State the grammar first (nodes, edges, direction, labels), then draw. Rules, snippets and the chart selection table are in `references/06-diagrams-and-charts.md`. Inline SVG is the default because it stays vector, stays searchable and needs no dependencies.

### Stage 5. Build

```bash
python3 scripts/build.py index.html --theme assets/themes/report.json \
        --out document.pdf --toc --bookmarks --check
```

What it does: injects the print stylesheet from the theme, renders with headless Chromium, locates headings in the rendered PDF, fills the contents page with real page numbers, writes the PDF outline, then runs the gates.

### Stage 6. Verify

Ten gates, in `references/09-verification.md`. The ones that catch the most:

| Gate | Catches |
|---|---|
| Fonts embedded | a silent fallback to Liberation or DejaVu |
| Margin ink | a table 4mm too wide, a caption in the gutter |
| Heading order | H2 then H4, colour carrying the hierarchy alone |
| Text extraction | missing glyphs, ligature mismatch, dropped content |
| Figure groups | a figure heading left behind on the previous page |
| Contrast | a grey caption at 3.9:1, a heading that fails on a tint |
| Contents numbers | a contents page that disagrees with the pagination |
| Visual, every page | the defects no script sees |

Then look at every page as an image, at full size, in order.

### Stage 7. Deliver

Name the file `YYYY-MM-DD_project_document_vN.pdf`. Set the metadata. Add bookmarks. If the target is print, add bleed and crop marks; if archive, convert to PDF/A and validate; if accessible, validate PDF/UA. Details in `references/10-production-and-delivery.md`.

## The heading system (the part most documents get wrong)

Importance is depth in the argument, not enthusiasm. One hue, four lightness steps, every level encoded at least twice:

| Level | Size | Colour | Extra encoding |
|---|---|---|---|
| H1 | 1.9 to 2.4x body | ink | new page in book style |
| H2 | 1.55 to 1.7x body | primary at L 0.36 | numbered, 3 baselines above |
| H3 | 1.2 to 1.35x body | primary at L 0.46 | numbered 1.1, 2 baselines above |
| H4 | 1.05 to 1.15x body | ink | uppercase, tracked, accent rule |
| H5 | body size | ink3 | italic |

Never H1 blue, H2 red, H3 green. Never a status colour (red, amber, green) for a heading: those are reserved for callouts and score bands. Full system, with measured hex values, in `references/04-hierarchy-and-navigation.md`.

## Templates

40 templates across 8 fields, in `templates/templates.json`. Each is a complete writing skeleton: section order, the job of each section, a word budget, the evidence convention, the style and theme, and the checks that apply.

| Field | Templates |
|---|---|
| Academic | empirical paper, systematic review, case report, literature review, grant proposal, thesis chapter, conference poster, registered report |
| Technical | design doc, ADR set, API reference, user guide, runbook, postmortem, test plan, security assessment, datasheet, architecture overview |
| Business | strategy memo, business plan, annual report, investor memo, market research, competitive teardown, financial analysis |
| Policy and civic | policy brief, white paper, impact report, consultation response |
| Health and care | guideline summary, patient information leaflet |
| Product and design | PRD, UX research report, brand guidelines, design system doc |
| Editorial and publishing | longform feature, book proposal |
| Personal and education | CV, portfolio case study, course pack |

```bash
python3 scripts/newdoc.py --list
python3 scripts/newdoc.py --template policy-brief --out brief/
```

`references/11-templates.md` is the same content as prose, for reading.

## Files

```
SKILL.md                     this file
references/
  00-principles.md           ten laws, twelve tells, decision tree
  01-typography.md           scale, leading, measure, hyphenation, numerals
  02-layout-and-grid.md      page sizes, margins, canon, baseline grid, furniture
  03-colour-and-contrast.md  palette model, OKLCH, WCAG and APCA, colour blindness
  04-hierarchy-and-navigation.md  heading ladder, colour coding, numbering, callouts
  05-images-and-drawings.md  resolution, formats, captions, alt text, line art
  06-diagrams-and-charts.md  grammar, diagram types, chart selection, tools
  07-engines.md              Chromium, Typst, LaTeX, WeasyPrint, ReportLab, measured capabilities
  08-document-styles.md      twelve styles with full specs
  09-verification.md         the ten gates
  10-production-and-delivery.md  print, PDF/A, PDF/UA, PDF/X, metadata, naming
  11-templates.md            the 40 templates in prose
  12-sources.md              every source, and what it supports
templates/templates.json     the 40 templates, machine-readable
scripts/
  build.py                   build, contents, bookmarks, gates
  newdoc.py                  scaffold a document from a template
  contrast.py                WCAG and APCA maths, theme audit, OKLCH ladders
  check_pdf.py               the PDF-side gates
  probe_engine.py            measure what your engine supports
assets/
  themes/*.json              five complete themes
  css/print.css              the print stylesheet
  fonts/                     Inter, Source Serif 4, JetBrains Mono (OFL)
examples/style-sampler/      a 16-page specimen showing every element, with its figures
tests/run_tests.py           the skill's own test suite: themes, templates, references, build, gates
```

## Install, per agent

The skill is a folder. Where it goes depends on the agent:

| Agent | Path |
|---|---|
| Claude Code | `.claude/skills/pdf-authoring/` in a project, or `~/.claude/skills/pdf-authoring/` for every project |
| OpenCode | `.opencode/skills/pdf-authoring/` in a project, or `~/.config/opencode/skills/pdf-authoring/` globally |
| Cursor | add `.cursor/rules/pdf-authoring.mdc` that points at this folder, or paste the stage list into the rule |
| Codex, Copilot, Gemini CLI, anything that reads AGENTS.md | add three lines to `AGENTS.md` (see `AGENTS.md.snippet`) that tell the agent to read `SKILL.md` before making a PDF |
| Anything else | paste `SKILL.md` into the system prompt or the project instructions |

No build step. Python 3 with pypdf, pymupdf and pillow, plus a Chromium binary. The fonts ship as static TrueType instances, because Chromium embeds a variable font as Type 3, which fails the font gate.

## Dependencies

```bash
pip install pypdf pymupdf pillow      # for check_pdf.py and build.py
# chromium: google-chrome, chromium, or chromium-browser on PATH
# optional: qpdf (validation), ghostscript (PDF/A, compression)
```

`scripts/build.py --doctor` prints what is installed and what each missing piece costs you.

## Non-negotiables

1. A4 (or the template's stated page), never the default Letter, unless the audience is US print.
2. Body 9.5pt or more, 1.40 leading or more, measure 45 to 90 characters.
3. Every heading level distinguishable without colour.
4. One accent hue. Status colours reserved.
5. Contrast measured with `contrast.py`, not eyeballed.
6. No ink in the margins.
7. No heading at the foot of a page, no split figure, no orphan caption.
8. Fonts embedded. Verified with `pdffonts`, not assumed.
9. Contents page with real page numbers, for anything over 8 pages.
10. Every page looked at, at full size, before delivery.

## The twenty mistakes that make a PDF look amateur

1. Chrome's default header and footer, so the URL and date print on every page.
2. One inch margins on A4.
3. A single 10pt column across a landscape page.
4. Headings that differ only by being bold.
5. Rainbow heading colours with no system.
6. Five colours plus a gradient, none of them meaning anything.
7. Centred body text.
8. Justified text with no hyphenation, and rivers down the page.
9. Full-width tables with vertical rules on every column.
10. Screenshots at 96dpi, scaled up.
11. Captions above figures on one page, below on the next.
12. A heading stranded at the foot of a page.
13. A table split across pages with no repeated header.
14. Widows and orphans.
15. No page numbers, or page numbers on the cover.
16. A contents page without page numbers.
17. Stock icons next to every heading.
18. Emoji as bullets.
19. A font that fell back silently to a system default.
20. Never having looked at the pages.

## Sources

Every rule traces to a source in `references/12-sources.md`: WCAG 2.2, APCA, ISO 32000-2, ISO 19005, ISO 14289, ISO 15930, ISO 216, Butterick, Bringhurst, Material 3, Carbon, USWDS, C4, the FT Visual Vocabulary, ICMJE, PRISMA, CARE, CONSORT, STROBE, APA, ACM, Nature, Diataxis, ADR, RFC 7322, NIST SP 800-115, GRI, SEC Form 10-K, the OECD Style Guide, Minto, and the engine documentation for Chromium, Typst, WeasyPrint, pypdf and ReportLab. Engine behaviour claims were measured on 2026-12-28 with Chromium 159 and are reproducible with `scripts/probe_engine.py`.
