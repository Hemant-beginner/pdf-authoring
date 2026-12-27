# 04. Hierarchy and navigation

This is the file that answers the question the skill exists for: how do you make headings carry importance, and how do you colour-code them without it looking like a template.

## 1. Importance is depth, not excitement

A heading's level is its depth in the document's argument. H1 is the document or part, H2 is a section, H3 a subsection, H4 a run-in point. Nothing is promoted because the author likes it. If a section feels important, it is important because it sits high in the argument, and it sits high because the reader needs it early.

**Never skip a level.** H2 then H4 is a bug, in the same way an outline with a gap is a bug. The build audit checks the heading sequence and fails on a skip.

## 2. Encode each level at least twice

A reader must be able to rank every heading with the colour turned off. The default ladder, applied in every theme:

| Level | Size | Weight | Colour token | Space above / below | Case | Numbering |
|---|---|---|---|---|---|---|
| Display | 2.6 to 4x body | 600 | `ink` or `cover_ink` | cover only | Sentence | none |
| H1 | 1.9 to 2.4x body | 600 | `ink` | 6 / 2 baselines, new page in book style | Sentence | none or "Part I" |
| H2 | 1.55 to 1.7x body | 600 | `h2` (primary) | 3 / 1 baselines | Sentence | 1, 2, 3 |
| H3 | 1.2 to 1.35x body | 600 | `h3` (lighter primary) | 2 / 0.5 baselines | Sentence | 1.1, 1.2 |
| H4 | 1.05 to 1.15x body | 700 | `ink` | 1.5 / 0.5 baselines | Uppercase, tracked 0.06em | 1.1.1 |
| H5 | body size | 600 italic | `ink3` | 1 / 0.25 baselines | Sentence, italic | none |

Every level differs in **size** and in **space**, which are the two channels that survive greyscale, small print and photocopying. Colour is the third channel and it reinforces, never carries alone. *Source for the principle: WCAG 2.2 SC 1.4.1.*

## 3. The colour ladder

One hue, four steps, each measured. From the report theme:

| Level | Hex | On white | Role |
|---|---|---|---|
| H1 | `#14181C` | 17.8:1 | Ink. The top of the document is not coloured |
| H2 | `#0B425C` | 10.8:1 | Primary at L 0.36 |
| H3 | `#2C5E7A` | 7.0:1 | Primary at L 0.46 |
| H4 | `#14181C` + 2pt rule in `#0B425C` | 17.8:1 | Ink with an accent rule under the line |
| H5 | `#5B656D` | 6.0:1 | Ink3, italic |

Why H1 is not coloured: the document title is already the largest thing on the page. Colouring it as well over-eggs the top of the hierarchy, and it leaves no room to escalate for H2. This is the single most common heading mistake in agent-made documents, where H1 is blue, H2 is red and H3 is green. *Judgement, consistent with the practice of professional presses and with the editorial theme's use of black section heads.*

Rules:
- **One hue for the whole ladder.** Never blue then red then green. The ladder is one colour at different lightness, which reads as a system rather than a rainbow.
- **Every step must clear 4.5:1 on `paper`.** `scripts/contrast.py` enforces it.
- **If a theme's H2 is near-black** (editorial style), the accent moves to H3 and to links. Never have both H2 and H3 in the same colour.
- **Never use a status colour for a heading.** Red headings read as errors.

## 4. Numbering

| Scheme | Use | Example |
|---|---|---|
| Decimal | Technical documents, specifications, reports | 3.2.1 |
| Decimal, one level only | Short reports | 1, 2, 3 |
| Roman parts + decimal sections | Books, theses | Part II, 4.3 |
| Lettered appendices | Any document with appendices | Appendix A |
| None | Editorial, briefs, anything under 6 pages | n/a |

Rules: numbers sit in the label face, are separated from the title by a fixed space, and are aligned to the text block, not to the margin, unless the style deliberately hangs them in the margin (which looks better in books and needs care in reports).

## 5. Navigation furniture

A document over 8 pages needs at least three of these:

1. **Contents page** with page numbers, generated from the actual pagination, one or two levels deep.
2. **Running heads** carrying the current section, so a reader can find their place.
3. **PDF bookmarks** for every H1 and H2. Chromium generates them from the heading structure when the document is tagged.
4. **Cross-references** that name the section and the page ("see 4.2, page 17"), generated, not typed.
5. **An index** for reference documents over 40 pages.
6. **A summary page** at the front that states the finding in the first three lines.

## 6. The summary block

Every professional document above 4 pages opens with a summary that a busy reader can act on:

- **Conclusion first**, then the three reasons, then the caveats. This is the pyramid principle: the answer before the argument. *Source: Barbara Minto, the Pyramid Principle, https://www.barbaraminto.com/concept.*
- **One page maximum.** If it needs two, the document has two findings.
- **No new information** that does not appear in the body.
- **Typographically distinct**: a tinted panel, or a wider measure with a rule above, so the reader knows where the argument starts.

## 7. Callouts

Four types, each with a colour, a label and a shape. The label is what carries the meaning; the colour only reinforces it.

| Type | Label | Colour | Use |
|---|---|---|---|
| Note | "Note" | info `#14568C` | Context the reader can skip |
| Do this | "Do" | success `#1F6B3A` | Instruction, correct pattern |
| Careful | "Warning" | warning `#8A5A00` | Risk of data loss, cost, irreversible step |
| Stop | "Do not" | critical `#9B1C1C` | Prohibited, unsafe, will fail review |

A callout is a 2pt left border, a tinted panel, an 8.5pt uppercase label and body text in `ink`. Never more than two callouts per page, and never a callout for something that belongs in the body.

## 8. Tables carry hierarchy too

- The table header is a level of hierarchy: `ink2` on `tint`, 600 weight, 8.5pt uppercase tracked, with a `rule_strong` rule beneath.
- Row stripes are optional; if used, they are `tint` at full strength, never a gradient.
- Numbers right-align, text left-aligns, units go in the header not in every cell.
- The caption sits **above** the table (tables are read top down), and figures get their caption **below** (figures are read then explained). Pick one convention per document and never mix.
- A table wider than the text block is a design failure, not a layout accident: cut columns, shorten headers, or move detail to an appendix.

## 9. Failure modes

| Symptom | Why it reads as amateur | Fix |
|---|---|---|
| H1 blue, H2 red, H3 green | colour carries the whole hierarchy, and no two levels look related | one hue, four lightness steps |
| Every heading the same size, all bold | no ranking at all | build the scale in 01-typography |
| Section numbers typed by hand | they drift out of sequence and cannot be cross-referenced | generate them |
| Contents page without page numbers | it is a list, not navigation | two-pass build |
| A heading at the foot of a page | the reader turns the page into nothing | `break-after: avoid` plus the audit |
| Callouts on every page | emphasis inflation, nothing stands out | two per page maximum |
| Colour-coded status without a label | fails colour blindness and greyscale printing | always print the word |

## Sources

- WCAG 2.2 SC 1.4.1 Use of Color: https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html
- Minto, the Pyramid Principle: https://www.barbaraminto.com/concept
- C4 model, on hierarchical abstraction: https://c4model.com/
- Diataxis, on documentation types: https://diataxis.fr/
