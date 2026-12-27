# 08. Document styles

Twelve styles cover almost every professional PDF. Each is a complete set of decisions: page, grid, type, palette, furniture and the one move that makes it recognisable. The themes in `assets/themes/` implement five of them; the rest are variations on those five.

Pick the style from the template (`templates/templates.json` names one), then take the theme, then override only what the document actually needs.

---

## 1. Monograph (book)

| | |
|---|---|
| Page | A4 or A5, portrait, single column |
| Margins | Top 24, outer 26, inner 22 + 8 gutter, bottom 30 (mm) |
| Type | Serif 11pt / 16.5pt leading, ratio 1.333 |
| Palette | `book` theme: warm near-black ink, oxblood accent |
| Furniture | Verso: book title. Recto: chapter title. Folio outer bottom. Hairline under the head |
| Signature | Chapter openers with a large drop folio and a short rule; text block offset to the outer edge |

Use for: long-form reports, handbooks, theses, anything over 40 pages that will be read in sequence.
Failure mode: a book style with a report's margins (20mm all round) reads as a printout.

## 2. Corporate report

| | |
|---|---|
| Page | A4 portrait, single column |
| Margins | 22 / 20 / 20 / 26 |
| Type | Serif 10pt / 14.5pt, ratio 1.25, sans labels |
| Palette | `report` theme: deep blue-teal accent, cool greys |
| Furniture | Running head with section on the recto, document short name on the verso. Folio outer bottom |
| Signature | A coloured cover, a one-page summary with three key figures, then sections numbered 1, 1.1 |

Use for: annual reports, research reports, consulting deliverables, board papers.
Failure mode: every page a wall of text. The summary page and the key-figure strip are not optional.

## 3. Research paper

| | |
|---|---|
| Page | A4 portrait, one or two columns |
| Margins | 20 / 18 / 18 / 22, 7mm column gutter |
| Type | Serif 10pt / 14pt, ratio 1.2, 8.5pt captions, 8pt references |
| Palette | `paper` theme: near-black ink, indigo accent used only for links and section numbers |
| Furniture | Alternating author / short title. Folio bottom centre |
| Signature | Title block with authors and affiliations, abstract in a narrower measure, IMRaD sections, figures at column width |

Use for: empirical papers, preprints, technical reports with citations.
Failure mode: a two-column paper with a full-width table squeezed into one column. Full-width blocks go at the top of a page.

## 4. White paper

| | |
|---|---|
| Page | A4 portrait, single column, wide outer margin for notes |
| Margins | 24 / 30 / 20 / 26 |
| Type | Serif 10.5pt / 15pt, sans headings |
| Palette | `report` theme with the accent used for pull quotes |
| Furniture | Running head with the section, folio outer bottom |
| Signature | A wide outer margin carrying sidenotes, plus pull quotes at 1.6x body size in the accent colour |

Use for: technical marketing, position papers, "state of X" documents.
Failure mode: marketing tone with no evidence. Every claim gets a source or a measurement.

## 5. Magazine / editorial

| | |
|---|---|
| Page | A4 portrait, 3 columns, 3mm bleed |
| Margins | 18 / 16 / 16 / 22 |
| Type | Serif 10pt / 14.2pt body, display sans for headlines at 30 to 52pt |
| Palette | `editorial` theme: black heads, one saturated accent, heavy rules |
| Furniture | Section name in small caps with a 2pt accent rule. Folio in a filled box |
| Signature | A full-bleed opener, a standfirst at 1.4x body, drop caps, and images that cross columns |

Use for: features, annual review magazines, brand publications.
Failure mode: magazine layout applied to a technical document. Three columns destroy tables and code.

## 6. Annual report

| | |
|---|---|
| Page | A4 portrait, spreads designed, 3mm bleed |
| Margins | 20 / 18 / 18 / 24 |
| Type | Sans body 9.5pt / 13.5pt for the data sections, serif for the narrative |
| Palette | `report` theme, plus a data palette for charts |
| Furniture | Running section tabs in the outer margin, folio with the section name |
| Signature | Alternating narrative spreads and data spreads, with a key-figures page and a governance section |

Use for: statutory annual reports, impact reports, investor documents.
Failure mode: a 60-page PDF with no navigation. Bookmarks, contents with page numbers, and section tabs are required.

## 7. Proposal / RFP response

| | |
|---|---|
| Page | A4 portrait, single column |
| Margins | 22 / 20 / 20 / 24 |
| Type | Sans 10pt / 14.5pt, serif optional for the narrative |
| Palette | `report` theme |
| Furniture | Running head with the client name and the RFP reference, folio "Page x of y" |
| Signature | A compliance matrix that maps every requirement to a section and a page, then the response in the same order |

Use for: bids, statements of work, grant applications with a fixed structure.
Failure mode: prose that ignores the evaluation criteria. Mirror the client's numbering exactly.

## 8. Manual / handbook

| | |
|---|---|
| Page | A5 or A4 portrait |
| Margins | 16 / 14 / 16 + 6 gutter / 18 |
| Type | Sans 10pt / 14pt for instructions, serif for explanation, mono for code |
| Palette | `brief` theme |
| Furniture | Running head with the chapter, folio outer bottom, a step number column in the inner margin |
| Signature | Numbered steps in the margin, callouts for warnings, a task-based structure, an index |

Use for: user guides, SOPs, runbooks, onboarding handbooks.
Failure mode: reference material mixed into a tutorial. Separate learn, do, look up (Diataxis).

## 9. Policy brief

| | |
|---|---|
| Page | A4 portrait, 2 to 4 pages, two columns |
| Margins | 16 / 18 / 18 / 18 |
| Type | Sans 10pt / 14.2pt, 8mm column gutter |
| Palette | `brief` theme: navy accent, tinted recommendation box |
| Furniture | None on page 1 beyond the masthead rule; folio from page 2 |
| Signature | A boxed "recommendations" panel on page 1, a key-figures strip, and a single chart |

Use for: policy positions, consultation responses, executive briefings.
Failure mode: a brief that opens with background. The recommendation goes first.

## 10. Datasheet / specification

| | |
|---|---|
| Page | A4 portrait or landscape, 2 or 3 columns |
| Margins | 14 / 14 / 14 / 16 |
| Type | Sans 9pt / 12.5pt, 8pt tables, mono for part numbers |
| Palette | `paper` theme, accent for the model name only |
| Furniture | Model name and revision in the running head, folio bottom right |
| Signature | A specification table with aligned units, dimension drawings, and a revision history |

Use for: product datasheets, API reference sheets, technical specifications.
Failure mode: a datasheet with marketing prose. It is a lookup document; tables first.

## 11. Thesis / dissertation

| | |
|---|---|
| Page | A4 portrait, single sided or duplex |
| Margins | 30 / 25 / 30 / 30 (varies by institution; check the rule) |
| Type | Serif 12pt / 18pt (1.5 spacing), 10pt footnotes |
| Palette | `paper` theme, no accent except links |
| Furniture | Running head with the chapter, folio bottom centre, roman numerals for front matter |
| Signature | Title page to the institution's template, declarations, contents, list of figures, chapters, appendices |

Use for: theses, dissertations, capstone reports.
Failure mode: ignoring the institution's format rules. They are the only specification that matters.

## 12. Portfolio / zine

| | |
|---|---|
| Page | A4 or A5, image-led, 3mm bleed |
| Margins | 12 / 12 / 12 / 14, or full bleed |
| Type | Display 24 to 60pt, body 9pt, minimal text |
| Palette | `editorial` theme, or monochrome |
| Furniture | None, or a folio only |
| Signature | One idea per spread, images at full bleed, captions at 8pt in the outer margin |

Use for: design portfolios, lookbooks, event programmes.
Failure mode: decoration without content. A portfolio page still has to say what the work was and what it did.

---

## Choosing between them

| If the reader... | Style |
|---|---|
| must decide | Corporate report, policy brief, proposal |
| must learn | Manual, tutorial section of a guide |
| must check a fact | Datasheet, reference section |
| must cite it | Research paper, thesis |
| must keep it | Monograph, annual report |
| must be persuaded | White paper, editorial |
| must be impressed | Portfolio, annual report |

## Sources

- Diataxis (tutorial, how-to, reference, explanation): https://diataxis.fr/
- ICMJE recommendations (research reporting): https://www.icmje.org/recommendations/
- PRISMA 2020 (systematic reviews): https://www.prisma-statement.org/
- CARE guidelines (case reports): https://www.care-statement.org/
- APA Style paper format: https://apastyle.apa.org/style-grammar-guidelines/paper-format
- ACM Primary Article Template: https://www.acm.org/publications/proceedings-template
- Nature formatting guide: https://www.nature.com/nature/for-authors/formatting-guide
- GRI Universal Standards (impact reporting): https://www.globalreporting.org/standards/
- SEC Form 10-K (annual report structure): https://www.sec.gov/files/form10-k.pdf
- Minto, the Pyramid Principle: https://www.barbaraminto.com/concept
