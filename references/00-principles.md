# 00. Principles: what makes a PDF look professional

Read this first. Everything else in the skill is an application of these rules, and every rule here carries a source or a label saying it is judgement.

## The problem this skill solves

A PDF made by a coding agent usually fails in one of two ways. It is **visually loud** (five colours, gradient headings, centred body text, stock icons) or it is **visually absent** (Times New Roman 12, one inch margins, headings that differ only by being bold). Both read as unedited, and readers judge the content by the container. The fix is not taste. It is a system: page geometry, a type scale, one accent, a grid, and checks that run before delivery.

## Ten laws

**L1. One page, one job.** Every page answers one question or advances one argument. If a page holds two jobs, split it or cut one. *Judgement, following editorial practice and Bringhurst's treatment of the spread as the unit of composition.*

**L2. Hierarchy is size, weight and space. Colour only reinforces.** A reader must be able to rank every heading on the page with the colour turned off. Encode each level at least twice: size plus space, or weight plus colour. *Source: WCAG 2.2 SC 1.4.1 Use of Color, which forbids colour as the only visual means of conveying information.*

**L3. Body text is 9.5pt or larger in print.** 10pt to 11pt for A4 reports and books; 8pt only for captions, tables and marginalia, never for paragraphs. On screen, 16px effective minimum. *Source for the screen floor: USWDS typesetting, "use at least an effective size of 16px" for body copy. The print floor is judgement, calibrated against the 16px screen equivalent at 96dpi.*

**L4. Measure 45 to 90 characters, 66 is the target.** Count characters including spaces, not millimetres. *Source: Butterick, Practical Typography, "line length". Bringhurst gives 45 to 75 with 66 ideal.*

**L5. Leading follows size, inversely.** Body 1.40 to 1.55 times the type size. Headings 1.05 to 1.25. Nothing at 1.0 except display type and table cells. *Judgement, cross-checked against Material 3 and Carbon type tokens, which pair 16px body with 24px line height (1.5) and 57px display with 64px (1.12).*

**L6. Margins are 15 percent of the page width or more, and the bottom margin is never smaller than the top.** Inner margin grows by the binding allowance on duplex documents. A one inch margin on A4 is a default, not a decision. *Source: Butterick, "page margins" (1 inch is not enough; at 12pt use 1.5 to 2.0 inch side margins). Asymmetry is judgement, following the classical canon.*

**L7. One accent hue per document, and every colour has a meaning.** A colour either encodes a level, a status or a link. If a colour encodes nothing, remove it. *Judgement, grounded in the colour and hierarchy systems in 03 and 04.*

**L8. Contrast is measured, not eyeballed.** Body text 4.5:1 minimum against its background, large text and meaningful graphics 3:1, and for print aim higher. *Source: WCAG 2.2 SC 1.4.3 and SC 1.4.11. For perceptual work use APCA: Lc 90 preferred for body, Lc 75 minimum for body, Lc 60 for non-body content text, Lc 45 for headlines.*

**L9. Every diagram states its grammar before it draws.** What is a node, what is an edge, which way does it read, where do labels sit. A diagram without a stated grammar is decoration with arrows. *Source: C4 model (notation independent, hierarchical abstractions) and the FT Visual Vocabulary (chart type follows the relationship in the data).*

**L10. Nothing ships unverified.** Extract the text, list the fonts, rasterise the pages, look at every page. *Judgement. The logo work proved the point: mechanical gates catch what the eye misses at preview size.*

## The twelve tells of an amateur PDF

Use this as a diagnostic. If three or more apply, rebuild the system rather than patching pages.

1. Default margins (1 inch, or 2.54cm) and default page size.
2. One typeface at one size, headings bolded rather than scaled.
3. Heading colours picked by taste: blue H1, red H2, green H3.
4. Centred body text, or justified text with no hyphenation, so rivers run down the page.
5. Four or more colours plus a gradient, with no colour carrying a meaning.
6. Tables stretched to full text width with no alignment logic and vertical rules everywhere.
7. Images pasted at screen resolution (72 to 96dpi) and scaled up.
8. Captions above figures on one page and below on the next.
9. A heading stranded at the foot of a page, or a table header left on the previous page.
10. No page numbers, or page numbers that start on the cover.
11. Widows and orphans: a single word on the last line, a single line at the top of a page.
12. Letter-spaced lowercase body text, or all-caps paragraphs, used to create "hierarchy".

## How to choose: the decision tree

1. **What does the reader do with it?** Decide (brief, memo, proposal), learn (manual, tutorial), check (reference, datasheet), cite (paper, report), or keep (book, annual report).
2. **How long is it?** Under 4 pages: brief or memo style, no contents page. 4 to 20: report style, contents if over 8. Over 20: book or report style with running heads, folios, and a contents page with page numbers.
3. **Print or screen?** Print: A4 or A5, CMYK-safe colour, 300dpi images, bleed if trimmed. Screen: A4 or 16:9, sRGB, bookmarks, tagged for accessibility.
4. **Which field?** Pick the template in `templates/templates.json` whose field matches. The template supplies the section order, the word budgets, the evidence conventions and the checks. Do not invent a structure when a field has a settled one: the field's own structure is what makes the document legible to its readers.
5. **Which style?** The template names one of the twelve styles in `references/08-document-styles.md`. The style supplies page geometry, type scale and furniture.

## The pipeline

| Stage | Do | Output |
|---|---|---|
| 0 Frame | Who reads it, what decision, print or screen, length | style + template id |
| 1 System | Page geometry, type scale, palette, grid | `theme.json` |
| 2 Structure | Fill the template's section skeleton | `content.html` with headings |
| 3 Compose | Body, lists, tables, figures, callouts, notes | page-level HTML |
| 4 Draw | Flowcharts, diagrams, charts, drawings | inline SVG or PNG |
| 5 Build | HTML + print CSS to PDF | `document.pdf` |
| 6 Verify | Ten gates in `references/09-verification.md` | gate report |
| 7 Deliver | Name, metadata, PDF/A or PDF/X if required | final file |

Never skip stage 0 or stage 6. Stage 0 prevents the wrong document. Stage 6 prevents the plausible wrong document.

## What "professional" means operationally

Not expensive. Not decorated. Four measurable properties:

- **Legible**: body text clears 4.5:1, sits at 9.5pt or more, 1.4 leading, 45 to 90 character measure.
- **Ranked**: every heading level is distinguishable without colour, and no level skips.
- **Consistent**: one geometry, one scale, one palette, one caption position, one table style, applied everywhere.
- **Verified**: fonts embedded, no ink in the margins, no overflow, no orphan heading, every page seen.

## Sources

- WCAG 2.2, SC 1.4.1, 1.4.3, 1.4.10, 1.4.11: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html , https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
- APCA, Easy Intro: https://git.apcacontrast.com/documentation/APCAeasyIntro
- Butterick, Practical Typography, line length and page margins: https://practicaltypography.com/line-length.html , https://practicaltypography.com/page-margins.html
- USWDS typography: https://designsystem.digital.gov/components/typography/
- Material 3 type scale: https://m3.material.io/styles/typography/type-scale-tokens
- Carbon type sets: https://carbondesignsystem.com/elements/typography/type-sets/
- C4 model: https://c4model.com/
- FT Visual Vocabulary: https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary
- Bringhurst, *The Elements of Typographic Style* (book, no URL)
