#!/usr/bin/env python3
"""Contrast maths for the pdf-authoring skill.

Two standards, both implemented here so a theme can be audited mechanically:

  WCAG 2.2   ratio = (L1 + 0.05) / (L2 + 0.05), thresholds 4.5:1 body, 3:1 large
             and non-text.  Source: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
  APCA       perceptual lightness contrast, constants from APCA 0.0.98G-4g.
             Lc 90 preferred body, 75 minimum body, 60 content text, 45 headlines.
             Source: https://git.apcacontrast.com/documentation/APCAeasyIntro

Also converts OKLCH to sRGB hex so a palette can be built perceptually and
verified numerically. OKLab conversion follows Bjorn Ottosson's published
matrices (https://bottosson.github.io/posts/oklab/).

CLI
  python3 contrast.py 2F5D62 FFFFFF          # one pair
  python3 contrast.py --theme themes/report.json
  python3 contrast.py --scale "30 0.08 230"  # print an OKLCH ladder
"""
from __future__ import annotations
import json, math, sys, argparse

# ---------------------------------------------------------------- colour space

def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.strip().lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def rgb_to_hex(rgb) -> str:
    return '#%02X%02X%02X' % tuple(max(0, min(255, round(c))) for c in rgb)

def _srgb_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def _linear_to_srgb(c: float) -> float:
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1 / 2.4)) - 0.055

def relative_luminance(rgb) -> float:
    r, g, b = (_srgb_to_linear(c / 255) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def wcag_ratio(a, b) -> float:
    la, lb = relative_luminance(a), relative_luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)

# ---------------------------------------------------------------- APCA

def _apca_y(rgb) -> float:
    r, g, b = (c / 255 for c in rgb)
    return 0.2126729 * r ** 2.4 + 0.7151522 * g ** 2.4 + 0.0721750 * b ** 2.4

def apca(txt_rgb, bg_rgb) -> float:
    """Signed Lc: positive = dark text on light bg, negative = light on dark."""
    txt, bg = _apca_y(txt_rgb), _apca_y(bg_rgb)
    if min(txt, bg) < 0:
        return 0.0
    blk_thrs, blk_clmp = 0.022, 1.414
    txt = txt + (blk_thrs - txt) ** blk_clmp if txt < blk_thrs else txt
    bg = bg + (blk_thrs - bg) ** blk_clmp if bg < blk_thrs else bg
    if abs(bg - txt) < 0.0005:
        return 0.0
    if bg > txt:                                   # light background
        sapc = (bg ** 0.56 - txt ** 0.57) * 1.14
        out = 0.0 if sapc < 0.1 else sapc - 0.027
    else:                                          # dark background
        sapc = (bg ** 0.65 - txt ** 0.62) * 1.14
        out = 0.0 if sapc > -0.1 else sapc + 0.027
    return round(out * 100, 1)

# ---------------------------------------------------------------- OKLab / OKLCH

def rgb_to_oklab(rgb):
    r, g, b = (_srgb_to_linear(c / 255) for c in rgb)
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (math.copysign(abs(v) ** (1 / 3), v) for v in (l, m, s))
    return (0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_,
            1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_,
            0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_)

def oklab_to_rgb(lab):
    L, a, b = lab
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    bb = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return tuple(_linear_to_srgb(v) * 255 for v in (r, g, bb))

def in_gamut(rgb, tol=0.5) -> bool:
    return all(-tol <= c <= 255 + tol for c in rgb)

def oklch_to_hex(L: float, C: float, h: float) -> str:
    """Convert OKLCH to hex, reducing chroma until the colour fits sRGB."""
    hr = math.radians(h)
    for _ in range(60):
        rgb = oklab_to_rgb((L, C * math.cos(hr), C * math.sin(hr)))
        if in_gamut(rgb):
            return rgb_to_hex(rgb)
        C *= 0.96
    return rgb_to_hex(oklab_to_rgb((L, 0.0, 0.0)))

def hex_to_oklch(h: str):
    L, a, b = rgb_to_oklab(hex_to_rgb(h))
    C = math.hypot(a, b)
    hue = math.degrees(math.atan2(b, a)) % 360
    return round(L, 3), round(C, 4), round(hue, 1)

# ---------------------------------------------------------------- theme audit

# Which pairs a document actually uses, and the threshold each must clear.
# (label, fg token, bg token, wcag_min, apca_min)
PAIRS = [
    ("body text on page",        "ink",        "paper",      4.5, 75),
    ("secondary text on page",   "ink2",       "paper",      4.5, 60),
    ("caption on page",          "ink3",       "paper",      4.5, 60),
    ("body on tinted panel",     "ink",        "tint",       4.5, 60),
    ("H2 on page",               "h2",         "paper",      4.5, 60),
    ("H3 on page",               "h3",         "paper",      4.5, 60),
    ("link on page",             "link",       "paper",      4.5, 60),
    ("rule strong (meaningful)", "rule_strong","paper",      3.0, 30),
    ("cover title on cover bg",  "cover_ink",  "cover_bg",   4.5, 60),
]

def audit_theme(path: str) -> int:
    theme = json.load(open(path))
    c = theme["colour"]
    print(f"theme: {theme.get('name', path)}   ({path})")
    print(f"{'pair':<28}{'fg':<9}{'bg':<9}{'WCAG':>6} {'min':>5}  {'APCA':>6} {'min':>5}  verdict")
    bad = 0
    for label, fg_k, bg_k, wmin, amin in PAIRS:
        if fg_k not in c or bg_k not in c:
            continue
        fg, bg = hex_to_rgb(c[fg_k]), hex_to_rgb(c[bg_k])
        ratio, lc = wcag_ratio(fg, bg), apca(fg, bg)
        ok = ratio >= wmin and abs(lc) >= amin
        bad += 0 if ok else 1
        print(f"{label:<28}{c[fg_k]:<9}{c[bg_k]:<9}{ratio:>6.2f} {wmin:>5}  {abs(lc):>6.1f} {amin:>5}  "
              f"{'ok' if ok else 'FAIL'}")
    if "rule" in c:   # decorative hairline: WCAG 1.4.11 exempts pure decoration
        r = wcag_ratio(hex_to_rgb(c["rule"]), hex_to_rgb(c["paper"]))
        print(f"{'rule hairline (decorative)':<28}{c['rule']:<9}{c['paper']:<9}{r:>6.2f} {'-':>5}  "
              f"{abs(apca(hex_to_rgb(c['rule']), hex_to_rgb(c['paper']))):>6.1f} {'-':>5}  exempt")
    for band in c.get("bands", []):
        fg, bg = hex_to_rgb(band["hex"]), hex_to_rgb(c["paper"])
        ratio, lc = wcag_ratio(fg, bg), apca(fg, bg)
        ok = ratio >= 4.5
        bad += 0 if ok else 1
        print(f"{'band ' + band['name']:<28}{band['hex']:<9}{c['paper']:<9}{ratio:>6.2f} {4.5:>5}  "
              f"{abs(lc):>6.1f} {60:>5}  {'ok' if ok else 'FAIL'}")
    print(f"\n{bad} failing pair(s)")
    return 1 if bad else 0

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("colours", nargs="*", help="two hex colours: foreground background")
    ap.add_argument("--theme", help="path to a theme JSON to audit")
    ap.add_argument("--scale", help='OKLCH base "L C h", prints a lightness ladder')
    a = ap.parse_args(argv)
    if a.theme:
        return audit_theme(a.theme)
    if a.scale:
        L, C, h = (float(x) for x in a.scale.split())
        for step in (0.22, 0.30, 0.38, 0.46, 0.54, 0.62, 0.70, 0.86, 0.94):
            hx = oklch_to_hex(step, C, h)
            print(f"L {step:.2f}  {hx}  on white {wcag_ratio(hex_to_rgb(hx), (255,255,255)):.2f}:1  "
                  f"Lc {abs(apca(hex_to_rgb(hx), (255,255,255))):.0f}")
        return 0
    if len(a.colours) != 2:
        ap.print_help()
        return 2
    fg, bg = hex_to_rgb(a.colours[0]), hex_to_rgb(a.colours[1])
    print(f"{a.colours[0]} on {a.colours[1]}:  WCAG {wcag_ratio(fg,bg):.2f}:1   APCA Lc {apca(fg,bg):.1f}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
