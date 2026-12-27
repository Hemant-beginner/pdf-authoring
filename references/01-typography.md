# 01. Typography

Type is the document. Everything else is furniture. This file gives the numbers, the CSS, and the failure modes.

## 1. Roles, and how many families

Four roles, at most three families:

| Role | Job | Default choice in this skill |
|---|---|---|
| Display | Cover title, part openers, pull quotes | The body serif at large size, or the sans at heavy weight |
| Body | Paragraphs, lists, table text | Serif for long reading (book, report, paper); sans for reference and screen |
| Label | Headings, captions, table headers, running heads | The sans, at two weights |
| Code | Slugs, URLs, code, figures in tables | Mono, one family |

Rules:
- **Two families is the safe maximum; three is the ceiling.** A serif body with a sans label family is the standard professional pairing because the contrast is structural, not decorative. *Judgement, and the pattern used by Penguin, O'Reilly, and most academic presses.*
- **Never pair two sans families or two serifs** unless they differ in width and weight enough to read as different roles.
- **One family with weight and size alone is legitimate** for technical documents, and is what Carbon and Material do. *Source: Carbon type sets, which use IBM Plex across all roles.*
- **Do not use a display face for body text.** If the face has tight spacing at 60pt it will be unreadable at 10pt.
- **Mono is for machine text only.** A mono heading reads as code.

## 2. The type scale

Pick one ratio for the whole document. Do not mix.

| Ratio | Name | Use |
|---|---|---|
| 1.125 | major second | Dense reference, datasheets, tables-heavy reports |
| 1.200 | minor third | Reports, white papers, manuals |
| 1.250 | major third | Most professional documents, default here |
| 1.333 | perfect fourth | Editorial, books, anything with display type |

Build the scale from the body size upward and downward. Round to 0.25pt so the PDF lands on clean values.

Worked example, A4 report, body 10pt, ratio 1.25:

| Level | Size | Leading | Weight | Use |
|---|---|---|---|---|
| Display | 34pt | 1.05 | 600 | Cover title only |
| H1 | 21.25pt | 1.15 | 600 | Part or chapter |
| H2 | 17pt | 1.2 | 600 | Section |
| H3 | 13.6pt | 1.25 | 600 | Subsection |
| H4 | 11.25pt | 1.3 | 700 | Run-in, often uppercase |
| Body | 10pt | 1.45 | 400 | Paragraphs |
| Small | 9pt | 1.4 | 400 | Captions, tables |
| Micro | 8pt | 1.35 | 500 | Footnotes, labels, never paragraphs |

Worked example, book, body 11pt, ratio 1.333: H1 26pt, H2 19.5pt, H3 14.6pt, body 11pt/16pt, small 9.5pt.

Screen equivalent, if the PDF is read on a device rather than printed: body 16px minimum, 18px preferred, and the same ratios apply. *Source: USWDS, body at least 16px effective.*

## 3. Leading

- Body: **1.40 to 1.55** times size. Long measure (80+ characters) needs the higher end; narrow columns the lower.
- Headings: **1.05 to 1.25**. Multi-line headings need the higher end.
- Table cells: 1.25 to 1.35.
- Footnotes: 1.3.
- Never set body at 1.0 or 1.1. Never set a heading at 1.5.

Material 3 pairs 16px body with 24px line height (1.5) and 57px display with 64px (1.12). *Source: Material 3 type scale.*

## 4. Measure

Measure is the single biggest readability lever, and the one agents most often ignore.

- Target **66 characters per line**, accept 45 to 90. *Source: Butterick, line length; Bringhurst.*
- In CSS, do not set a pixel width for text blocks. Set `max-width: 68ch` on the body column, then check the rendered count with `scripts/build.py --audit`, which measures the actual characters per line from the DOM.
- If the page is A4 portrait with 20mm margins, a 10pt serif body gives about 95 characters. That is too wide. Either raise the type to 11pt, widen the margins to 30mm, or go to two columns.

```css
.prose { max-width: 68ch; }
.prose--narrow { max-width: 58ch; }   /* for 9.5pt text and sidebars */
```

## 5. Alignment and hyphenation

- **Left aligned, ragged right** is the default for reports, screen reading and anything with long URLs. *Judgement; also what Google's developer style and the USWDS guidance assume.*
- **Justified** is acceptable for books and papers only when hyphenation is on and the measure is 45 characters or more. Justify without hyphenation produces rivers, which is the most common visible defect in agent-made PDFs.
- Never centre more than three lines. Never centre body paragraphs.
- `text-wrap: pretty` is supported in current Chromium and prevents single-word last lines. `text-wrap: balance` on headings of three lines or fewer.

```css
html { hyphens: auto; -webkit-hyphens: auto; }
body { text-align: left; text-wrap: pretty; }
h1, h2, h3 { text-wrap: balance; }
.justified { text-align: justify; hyphens: auto; }
```

The `lang` attribute on `<html>` is required for hyphenation to work. `lang="en"` for English, `lang="en-GB"` for British spelling.

## 6. Numerals and figures

- **Tabular figures** (`font-variant-numeric: tabular-nums`) in every table column of numbers, so digits align.
- **Oldstyle figures** only if the body face ships them and the document is book-like. Never mix oldstyle in text with lining in tables.
- Percentages, currency and units take a thin space between number and unit: 12 mm, 45 %, 1 200 units. In HTML use `&thinsp;` or the CSS `font-feature-settings: "tnum"`.
- Ranges use an en dash: 2019 to 2021 becomes 2019&#8211;2021. Do not use a hyphen for a range.
- Use a non-breaking space inside short units and before a following word in a heading: `10&nbsp;mm`.

## 7. Small caps and uppercase

- Use **real small caps** where the font has them (`font-variant-caps: small-caps` with `font-feature-settings: "smcp"`). Never fake them with a smaller size, which produces lighter strokes.
- If the font has no small caps, use uppercase at 0.88em with `letter-spacing: 0.06em` and `font-weight: 600`. Uppercase always needs positive tracking.
- **Never set a paragraph in uppercase.** Uppercase is for labels, running heads, table headers and the first line of a cover.
- Letter-spacing on lowercase body text is always wrong.

## 8. Paragraphs

Choose one paragraph style and keep it for the whole document:

- **Indented first line, no space between paragraphs** for continuous prose (books, papers). Indent 1em to 1.5em, and do not indent the first paragraph after a heading.
- **Space between paragraphs, no indent** for reports, briefs and anything read in fragments. Space is 0.6 to 0.8 of the leading.

Never both indent and space.

## 9. Widows, orphans, and break control

```css
p { orphans: 3; widows: 3; }
h1, h2, h3, h4 { break-after: avoid; break-inside: avoid; }
figure, table, .card, .callout { break-inside: avoid; }
thead { display: table-header-group; }   /* repeat header rows on each page */
tr { break-inside: avoid; }
```

- A heading may never be the last element on a page. `break-after: avoid` handles most cases; the audit script flags the rest.
- A table that breaks across pages must repeat its header row.
- A figure and its caption must never be separated.

## 10. Fonts: embedding, licensing, fallbacks

- **Embed every font, subset it.** Chromium does this by default for webfonts and system fonts. Verify with `pdffonts` (see 09-verification).
- **Licensing.** Check the licence before you ship a font inside a PDF. SIL Open Font License (OFL) fonts may be embedded and redistributed; most commercial licences permit embedding but not extraction. Adobe's fsType flag in the OS/2 table records the vendor's intent; do not embed a font that forbids it.
- **Fallback stacks must be deliberate**, not a list of fonts you hope exist:

```css
--font-body: "Source Serif 4", "Iowan Old Style", "Charter", Georgia, serif;
--font-label: "Inter", "Helvetica Neue", Arial, sans-serif;
--font-mono: "JetBrains Mono", "SFMono-Regular", Menlo, Consolas, monospace;
```

- **Non-Latin scripts.** Devanagari, Arabic, CJK and Cyrillic need a font that actually contains the glyphs. A missing glyph renders as a box, which the text-extraction gate catches as a tofu character. If the document is in another script, set the font for that script and test one page before building the rest.
- **System font names are not portable.** A PDF built on one machine with `font-family: Georgia` looks different on a machine without it. For anything that must look identical, ship the webfont in the repo and load it with `@font-face`.

## 11. Typographic details that separate professional from amateur

| Do | Not |
|---|---|
| Real quotes: "quote" and 'quote' | Straight quotes "quote" |
| Apostrophe: it's | it's with a straight mark |
| En dash for ranges: 10-12 | hyphen for ranges |
| Ellipsis character | three periods |
| Non-breaking space before units and after short prepositions in headings | loose spaces |
| One space after a period | two spaces |
| Multiplication sign for dimensions: 210 x 297 | letter x |
| Em dash avoided; use a comma, a colon or a full stop | dashes as decoration |

In HTML, write the characters directly as UTF-8, or use entities. Do not rely on a smart-quotes processor.

## 12. Verification

`scripts/build.py --audit` reports, per text block: measured characters per line, the smallest font size on the page, any element whose text is set in uppercase beyond a label, and any heading whose level is not distinguishable from its parent. The gate fails if:

- any paragraph measures under 40 or over 95 characters per line,
- any paragraph is smaller than 9.5pt,
- body leading is under 1.35,
- a heading level shares size and weight with another level.

## Sources

- Butterick, line length, font size, page margins: https://practicaltypography.com/line-length.html , https://practicaltypography.com/page-margins.html
- USWDS typography: https://designsystem.digital.gov/components/typography/
- Material 3 type scale: https://m3.material.io/styles/typography/type-scale-tokens
- Carbon type sets: https://carbondesignsystem.com/elements/typography/type-sets/
- WCAG 2.2 SC 1.4.12 Text Spacing: https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html
- Google developer documentation style guide: https://developers.google.com/style
- Microsoft Writing Style Guide: https://learn.microsoft.com/en-us/style-guide/welcome/
- Bringhurst, *The Elements of Typographic Style* (book)
