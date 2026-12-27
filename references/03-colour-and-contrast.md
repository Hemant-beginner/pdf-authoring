# 03. Colour and contrast

Colour is the fastest way to make a document look designed, and the fastest way to make it look cheap. The difference is whether every colour carries a meaning and whether the contrast is measured.

## 1. The palette model

Every theme in `assets/themes/` defines the same tokens. Do not add another without a job for it.

| Token | Job | Example (report theme) |
|---|---|---|
| `paper` | Page background | `#FFFFFF` |
| `ink` | Body text, H1 | `#14181C` |
| `ink2` | Secondary text, table headers | `#39424A` |
| `ink3` | Captions, running heads, folios | `#5B656D` |
| `rule` | Decorative hairlines | `#D5D9DD` |
| `rule_strong` | Meaningful rules, chart axes, table header rule | `#75828B` |
| `tint` | Panel and table-stripe background | `#F3F5F6` |
| `primary` | The one accent hue | `#0B425C` |
| `h2`, `h3` | Heading ladder steps | `#0B425C`, `#2C5E7A` |
| `link` | Hyperlinks, cross-references | `#075475` |
| `cover_bg`, `cover_ink` | Cover only | `#12313F`, `#FFFFFF` |

Plus two families that are **reserved** and never used decoratively: `status` (info, success, warning, critical) and `bands` (a five-step score ladder).

## 2. Build the hue in OKLCH, ship it in sRGB

Pick the accent by lightness and chroma, not by eye:

```
primary = oklch(L 0.36, C 0.07, h 235)
```

Then walk the lightness axis for the heading ladder. This keeps every step the same hue, so the page reads as one colour used at different weights, which is what professional documents do. Tints made by mixing toward white (or by adding opacity) shift hue and desaturate unevenly; OKLCH steps do not.

`scripts/contrast.py --scale "0.40 0.09 230"` prints a ladder with the contrast of each step against white:

```
L 0.30  #003346  on white 13.44:1  Lc 100
L 0.38  #054962  on white  9.83:1  Lc  92
L 0.46  #056180  on white  6.94:1  Lc  84
L 0.54  #2A7899  on white  4.95:1  Lc  74
```

Use L 0.30 to 0.40 for headings that must be legible, and stop climbing at L 0.54 for anything textual: past that the step fails 4.5:1 on white.

The maths is implemented in `scripts/contrast.py` (OKLab conversion after Bjorn Ottosson, sRGB relative luminance for WCAG, APCA 0.0.98G-4g constants).

## 3. Contrast: two standards, one rule

**WCAG 2.2 is the floor. APCA is the working measure.**

| Use | WCAG 2.2 | APCA |
|---|---|---|
| Body text | 4.5:1 (SC 1.4.3 AA) | Lc 75 minimum, Lc 90 preferred |
| Large text (18pt+, or 14pt bold) | 3:1 | Lc 60 |
| Non-body content text (captions, labels) | 4.5:1 | Lc 60 |
| Meaningful graphics, icons, chart lines, form borders | 3:1 (SC 1.4.11) | Lc 30 |
| Decorative hairlines | exempt | exempt |
| Logos and brand names | exempt | exempt |

*Sources: WCAG 2.2 SC 1.4.3 and 1.4.11; APCA Readability Criteria as published in the Easy Intro.*

Rules that follow:
- **Never put coloured text on a tinted panel without measuring the pair**, not the colour against white. A panel at 8 percent of the accent drops the effective contrast by roughly a third.
- **Never use a 50 percent grey for captions.** On white it lands near 3.9:1 and fails. Use `ink3`, which is tuned to pass.
- **Never encode meaning in colour alone.** Every colour-coded element also carries a label, a number, a shape or a position. *Source: WCAG SC 1.4.1.*
- **Print loses contrast.** A 4.5:1 pair on screen at full ink coverage prints close to that, but a light grey tint of 20 percent prints lighter than it looks on screen. If the document will be printed, verify the greyscale conversion of the palette and keep body text at 7:1 or better.

## 4. The five themes, measured

Every value below passed `scripts/contrast.py --theme` on the date of this build. Body text is 17 to 19:1; captions 5.9 to 7.2:1; H3 6.0 to 8.1:1.

| Theme | paper | ink | primary / H2 | H3 | link | rule_strong |
|---|---|---|---|---|---|---|
| book | `#FFFFFF` | `#1A1614` | `#621D1C` | `#803F3B` | `#6B1E1D` | `#8C7C7A` |
| report | `#FFFFFF` | `#14181C` | `#0B425C` | `#2C5E7A` | `#075475` | `#75828B` |
| paper | `#FFFFFF` | `#111214` | `#384768` | `#526386` | `#375089` | `#7A808D` |
| editorial | `#FFFFFF` | `#0E0E10` | `#372A28` | `#9A210C` | `#861501` | `#8C7C79` |
| brief | `#FFFFFF` | `#101418` | `#0C3965` | `#2D5786` | `#17497B` | `#78818C` |

The editorial theme is the exception to "H2 is the accent": its H2 is near-black and the accent appears at H3, which is how magazines work (black section heads, colour for the smaller ranks and for links).

## 5. Status colours

Reserved for callouts, table cells and inline flags. Each has one job and one meaning.

| Status | Hex | Meaning | Contrast on white |
|---|---|---|---|
| info | `#14568C` | Neutral note, context | 7.2:1 |
| success | `#1F6B3A` | Pass, confirmed, done | 6.3:1 |
| warning | `#8A5A00` | Caution, needs attention | 5.9:1 |
| critical | `#9B1C1C` | Fail, error, blocking | 8.6:1 |

Callouts use an 8 percent tint of the status colour as a panel fill, a 2pt left border in the full colour, and a label in the full colour. The body text inside the panel stays `ink`, so contrast never depends on the panel.

## 6. Score bands

For any document that rates things (audits, reviews, vendor comparisons), use a five-step band ladder where the colour is redundant with a number or label:

| Band | Hex | On white |
|---|---|---|
| 1 leading | `#14532D` | 9.1:1 |
| 2 strong | `#3F6212` | 7.1:1 |
| 3 fair | `#8A5A00` | 5.9:1 |
| 4 weak | `#9A3412` | 7.3:1 |
| 5 failing | `#7F1D1D` | 10.0:1 |

Every band clears 4.5:1 on white, so white text on a filled band badge is safe, and the bands are distinguishable in greyscale by lightness ordering even though green and red are not distinguishable by hue for a deuteranope. Always print the score next to the colour.

## 7. Colour blindness

About 8 percent of men of northern European descent have some red-green colour vision deficiency, and about 5 percent of men of Asian descent. *Source: Okabe and Ito, Color Universal Design.*

Rules:
- **Never use red and green as the only distinction** between two categories. Add a label, a pattern, a shape or a lightness difference.
- **Vary lightness, not just hue.** Two colours of equal lightness in different hues are the classic failure.
- **Use a tested qualitative palette** for charts: Okabe-Ito (black, orange, sky blue, bluish green, yellow, blue, vermillion, reddish purple) or Paul Tol's bright scheme (`#4477AA`, `#EE6677`, `#228833`, `#CCBB44`, `#66CCEE`, `#AA3377`, `#BBBBBB`).
- **Test the page in greyscale.** If two categories collapse, the encoding is wrong.
- **Avoid red text on dark backgrounds** and pure saturated red for small text: protanopes read dark red as near black.

## 8. Print versus screen

| Concern | Print | Screen |
|---|---|---|
| Colour space | CMYK for a press; sRGB is fine for office printers | sRGB, embedded ICC profile |
| Gamut | Vivid greens, oranges and blues shift. Check that no meaning depends on a colour that clips | Wide gamut displays show more than sRGB; still design in sRGB |
| Black | 100K for body text; rich black (60C 40M 40Y 100K) only for large solid areas | n/a |
| Total ink | Keep under 300 percent coverage | n/a |
| Tints | A 10 percent tint may print as nothing on uncoated stock; keep meaning-bearing tints at 15 percent or more | Tints render exactly |
| Bleed | 3mm beyond the trim on every edge that has ink | none |

*Sources: PDF/X-1a requires all fonts embedded and all colour in CMYK or spot (ISO 15930); bleed conventions from trade print specifications such as the Ghent Workgroup's.*

## 9. Verification

```bash
python3 scripts/contrast.py --theme assets/themes/report.json
```

Fails the build if any declared pair misses its threshold. The theme audit is one of the ten gates in `09-verification.md`, and it runs before the PDF is built, so a failing palette never reaches a page.

## Sources

- WCAG 2.2 SC 1.4.1, 1.4.3, 1.4.11: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html , https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
- APCA Easy Intro: https://git.apcacontrast.com/documentation/APCAeasyIntro
- Okabe and Ito, Color Universal Design: https://jfly.uni-koeln.de/color/
- Paul Tol's Notes: https://personal.sron.nl/~pault/
- PDF/X (ISO 15930): https://en.wikipedia.org/wiki/PDF/X
- Ghent Workgroup specifications: https://gwg.org/
- OKLab: https://bottosson.github.io/posts/oklab/
