# 12. Sources

Every rule in this skill traces to one of these. Where a rule is judgement, the rule says so in the line; where a number is measured, the measurement and the engine version are named.

## Standards

| Source | What it supports |
|---|---|
| ISO 32000-2, PDF 2.0: https://www.iso.org/standard/75839.html | The file format itself |
| ISO 19005, PDF/A: https://en.wikipedia.org/wiki/PDF/A | Archival conformance, embedded fonts, no encryption |
| ISO 14289, PDF/UA: https://en.wikipedia.org/wiki/PDF/UA | Accessible PDF, tagging, reading order |
| ISO 15930, PDF/X: https://en.wikipedia.org/wiki/PDF/X | Print exchange: fonts embedded, CMYK or spot, output intent |
| ISO 216, paper sizes: https://en.wikipedia.org/wiki/ISO_216 | A4 = 210 x 297mm, ratio 1:1.414 |
| ISO 12647 | Print colour management (profile chosen with the printer) |

## Accessibility and contrast

| Source | What it supports |
|---|---|
| WCAG 2.2 SC 1.4.3 Contrast (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html | 4.5:1 body, 3:1 large text |
| WCAG 2.2 SC 1.4.11 Non-text Contrast: https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html | 3:1 for meaningful graphics |
| WCAG 2.2 SC 1.4.1 Use of Color: https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html | Colour never the only channel |
| WCAG 2.2 SC 1.4.10 Reflow: https://www.w3.org/WAI/WCAG22/Understanding/reflow.html | Screen reading at 320 CSS px |
| WCAG 2.2 SC 1.4.12 Text Spacing: https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html | Spacing must be adjustable |
| WCAG 2.2 SC 1.1.1 Non-text Content: https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html | Alt text |
| APCA, Easy Intro: https://git.apcacontrast.com/documentation/APCAeasyIntro | Lc 90 / 75 / 60 / 45 thresholds |
| Okabe and Ito, Color Universal Design: https://jfly.uni-koeln.de/color/ | Colour-blind safe palettes, redundant coding |
| Paul Tol's Notes: https://personal.sron.nl/~pault/ | Qualitative, sequential and diverging schemes with hex values |
| OKLab: https://bottosson.github.io/posts/oklab/ | Perceptual colour space used for the ladders |

## Typography and layout

| Source | What it supports |
|---|---|
| Butterick, Practical Typography: https://practicaltypography.com/line-length.html , https://practicaltypography.com/page-margins.html | 45 to 90 characters, margins larger than one inch |
| Bringhurst, *The Elements of Typographic Style* (book) | 45 to 75 characters, 66 ideal; the canon; the spread as unit |
| USWDS typography: https://designsystem.digital.gov/components/typography/ | 16px minimum body on screen |
| Material 3 type scale: https://m3.material.io/styles/typography/type-scale-tokens | 15-step scale, size/leading pairs |
| Carbon type sets: https://carbondesignsystem.com/elements/typography/type-sets/ | 14px productive / 16px expressive bases |
| MDN `@page`: https://developer.mozilla.org/en-US/docs/Web/CSS/@page | Page size, margins, margin boxes |
| Typst page setup: https://typst.app/docs/guides/page-setup/ | Page geometry in Typst |

## Diagrams and data

| Source | What it supports |
|---|---|
| C4 model: https://c4model.com/ | Hierarchical architecture diagrams, notation independence |
| FT Visual Vocabulary: https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary | Chart type by data relationship |
| Mermaid flowchart syntax: https://mermaid.js.org/syntax/flowchart.html | Flowchart conventions and syntax |
| Tufte, *The Visual Display of Quantitative Information* (book) | Data-ink ratio, chart junk |

## Document structures by field

| Source | What it supports |
|---|---|
| ICMJE Recommendations: https://www.icmje.org/recommendations/ | Medical journal reporting, authorship, structure |
| PRISMA 2020: https://www.prisma-statement.org/ | Systematic review reporting and flow diagram |
| CARE guidelines: https://www.care-statement.org/ | Case report structure |
| CONSORT 2010: https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1000251 | Randomised trial reporting |
| STROBE: https://www.strobe-statement.org/ | Observational study reporting |
| APA Style paper format: https://apastyle.apa.org/style-grammar-guidelines/paper-format | Psychology and social science papers |
| ACM Primary Article Template: https://www.acm.org/publications/proceedings-template | Computing papers |
| Nature formatting guide: https://www.nature.com/nature/for-authors/formatting-guide | Life and physical science papers |
| Diataxis: https://diataxis.fr/ | Tutorial, how-to, reference, explanation |
| ADR: https://adr.github.io/ | Architecture decision records |
| RFC 7322: https://www.rfc-editor.org/rfc/rfc7322 | Internet-draft and RFC style |
| Google developer documentation style guide: https://developers.google.com/style | Technical prose conventions |
| Microsoft Writing Style Guide: https://learn.microsoft.com/en-us/style-guide/welcome/ | Technical prose conventions |
| NIST SP 800-115: https://csrc.nist.gov/pubs/sp/800/115/final | Security testing reports |
| Google SRE, postmortem culture: https://sre.google/sre-book/postmortem-culture/ | Blameless incident review |
| GRI Universal Standards: https://www.globalreporting.org/standards/ | Sustainability and impact reporting |
| SEC Form 10-K: https://www.sec.gov/files/form10-k.pdf | Annual report structure |
| OECD Style Guide: https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/08/oecd-style-guide-fourth-edition_c090cd0c/2ca15c7e-en.pdf | Institutional and policy writing |
| Minto, the Pyramid Principle: https://www.barbaraminto.com/concept | Conclusion first, then reasons |

## Tools

| Source | What it supports |
|---|---|
| pypdf: https://pypdf.readthedocs.io/ | Bookmarks, metadata, merge, stamp |
| ReportLab: https://docs.reportlab.com/ | Programmatic PDF generation |
| WeasyPrint: https://doc.courtbouillon.org/weasyprint/latest/ | Paged media, `string-set`, `target-counter`, PDF/A |
| qpdf: https://qpdf.readthedocs.io/ | Structural validation |
| veraPDF: https://verapdf.org/ | PDF/A and PDF/UA validation |
| PDF Association: https://pdfa.org/ | Tagged PDF, real-world repair |
| Ghent Workgroup: https://gwg.org/ | Print production specifications |
| agents.md: https://agents.md/ | The AGENTS.md convention used by the install snippets |
| Claude Code skills: https://code.claude.com/docs/en/skills | `.claude/skills/<name>/SKILL.md` |
| OpenCode skills: https://opencode.ai/docs/skills/ | `.opencode/skills/<id>/SKILL.md` |
| Cursor rules: https://cursor.com/docs/rules | `.cursor/rules/*.mdc` |

## Measured, not cited

These came from building documents with the tools in this environment. They are facts about behaviour, and they can change with a version bump. Re-run `scripts/probe_engine.py` to check them on your machine.

| Claim | How it was measured |
|---|---|
| Chromium 159 headless supports `@page` margin boxes, `counter(page)`, `counter(pages)`, named pages, mirrored margins | probe document inspected with `pdftotext` and `pdfinfo`, 2026-12-28 |
| Chromium does not support `string-set`, `target-counter`, or PDF outline generation | same probe, plus `pypdf` outline read returning zero items |
| `position: fixed` repeats on every printed page | a fixed element appeared on all three pages of the probe |
| Extracted text contains ligature glyphs (`ﬁ`) | `pdftotext` output of a word with "fi" |
| `hyphens: auto` did not hyphenate in this headless build | justified narrow column, no hyphenated words in the extraction |
| Fonts are embedded and subset by default | `pdffonts` shows `emb yes, sub yes` for every face |
