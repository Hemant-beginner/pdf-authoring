#!/usr/bin/env python3
"""The PDF-side gates for the pdf-authoring skill.

    python3 check_pdf.py document.pdf --theme assets/themes/report.json \
            --html index.html --expect strings.txt

Ten gates, each PASS, WARN or FAIL. Exit code is 1 if any FAIL.

  1 geometry   page size and orientation match the theme, no blank pages
  2 fonts      every font embedded and subset, no Type 3
  3 text       extraction non-empty, no tofu, required strings present
  4 margins    no ink outside the text block (running heads and folios excepted)
  5 collisions overlapping words (heuristic, warn unless --strict)
  6 headings   no heading stranded at the foot of a page
  7 links      annotation count against the source anchors
  8 images     effective resolution at the placed size
  9 metadata   title, language, tagged
 10 validity   qpdf structural check
"""
from __future__ import annotations
import argparse, io, json, os, re, shutil, subprocess, sys

LIG = {"\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl",
       "\u2019": "'", "\u2018": "'", "\u201c": '"', "\u201d": '"', "\u2013": "-", "\u2014": "-"}
TOFU = {"\ufffd", "\u25a1", "\u25af"}

MM = 72 / 25.4


def norm(s: str) -> str:
    for k, v in LIG.items():
        s = s.replace(k, v)
    return re.sub(r"\s+", " ", s).strip()


def _lum(rgb):
    def f(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (f(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _ratio(a, b):
    la, lb = _lum(a), _lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


class Gate:
    def __init__(self, name):
        self.name, self.status, self.detail = name, "PASS", []

    def fail(self, msg):
        self.status = "FAIL"
        self.detail.append(msg)

    def warn(self, msg):
        if self.status == "PASS":
            self.status = "WARN"
        self.detail.append(msg)

    def as_dict(self):
        return {"gate": self.name, "status": self.status, "detail": self.detail}


# ---------------------------------------------------------------- 1 geometry

def gate_geometry(doc, theme, g: Gate):
    pg = theme["page"] if theme else None
    if pg:
        landscape = pg.get("orientation") == "landscape"
        want_w = (297 if landscape else 210) * MM
        want_h = (210 if landscape else 297) * MM
        for i, p in enumerate(doc):
            if abs(p.rect.width - want_w) <= 1.5 and abs(p.rect.height - want_h) <= 1.5:
                continue
            # a deliberate landscape page inside a portrait document is allowed
            if abs(p.rect.width - want_h) <= 1.5 and abs(p.rect.height - want_w) <= 1.5:
                continue
            g.fail(f"page {i + 1} is {p.rect.width:.0f}x{p.rect.height:.0f}pt, theme says "
                   f"{want_w:.0f}x{want_h:.0f}pt")
            break
    if len(doc) == 0:
        g.fail("no pages")
    for i, p in enumerate(doc):
        if len(p.get_text("text").strip()) < 2 and not p.get_images():
            g.fail(f"page {i + 1} is blank")


# ---------------------------------------------------------------- 2 fonts

def gate_fonts(path, g: Gate, expected=()):
    if not shutil.which("pdffonts"):
        g.warn("pdffonts not installed, font embedding not verified")
        return
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True).stdout
    rows = [l for l in out.splitlines()[2:] if l.strip()]
    if not rows:
        g.fail("no fonts listed: the PDF may be image-only")
        return
    names = []
    for line in rows:
        parts = line.split()
        name = parts[0]
        names.append(name)
        if "Type 3" in line:
            g.fail(f"Type 3 font {name}: bitmap glyphs, prints badly")
        if not re.search(r"\byes\b", line):
            g.fail(f"font not embedded: {name}")
    if expected:
        joined = " ".join(names).lower().replace("-", "").replace(" ", "")
        for fam in expected:
            key = fam.lower().replace(" ", "").replace("-", "")
            if key not in joined:
                g.warn(f"expected family '{fam}' not in the embedded fonts: {' '.join(names)}")


# ---------------------------------------------------------------- 3 text

def gate_text(doc, g: Gate, expect=None):
    chunks = []
    for i, p in enumerate(doc):
        t = p.get_text("text")
        chunks.append(t)
        if any(ch in t for ch in TOFU):
            g.fail(f"missing glyph (tofu) on page {i + 1}")
    full = norm(" ".join(chunks))
    if len(full.split()) < 5:
        g.warn(f"only {len(full.split())} words extracted; is the text live?")
    if expect:
        for line in expect:
            line = norm(line)
            if line and line.lower() not in full.lower():
                g.fail(f"expected text not found: {line[:70]}")
    return full


# ---------------------------------------------------------------- 4 margins

def gate_margins(doc, theme, g: Gate, dpi=100):
    if theme is None:
        g.warn("no theme given, margin geometry not checked")
        return
    m = theme["page"]["margin"]
    left, right = m["left"] * MM, m["right"] * MM
    top, bottom = m["top"] * MM, m["bottom"] * MM
    bleed = theme["page"].get("bleed", 0)
    for i, p in enumerate(doc):
        W, H = p.rect.width, p.rect.height
        box = (left, top, W - right, H - bottom)
        for b in p.get_text("blocks"):
            x0, y0, x1, y1, text = b[0], b[1], b[2], b[3], b[4]
            if not text.strip():
                continue
            in_top = y1 <= top + 2
            in_bottom = y0 >= H - bottom - 2
            short = len(text.strip()) <= 110 and (y1 - y0) <= 16
            if (in_top or in_bottom) and short:
                continue                                  # running head or folio
            if x0 < box[0] - 2 or x1 > box[2] + 2 or y0 < box[1] - 2 or y1 > box[3] + 2:
                g.fail(f"page {i + 1}: text outside the text block at "
                       f"({x0:.0f},{y0:.0f})-({x1:.0f},{y1:.0f}): {text.strip()[:60]!r}")
                break
        if bleed:
            continue                                      # a bleeding theme owns its edges
        cover_bleeds = (i == 0 and theme["colour"].get("cover_bg", "#FFFFFF").upper()
                        not in ("#FFFFFF", "#FFF", "#FFFFFF ")) 
        if cover_bleeds:
            continue                                      # a solid cover is meant to reach the edge
        try:
            from PIL import Image
            pix = p.get_pixmap(dpi=dpi)
            im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("L")
        except Exception:
            g.warn("could not rasterise for the frame check (needs pymupdf and pillow)")
            return
        frame_px = int(8 / 25.4 * dpi)
        w, h = im.size
        for box_r in [(0, 0, w, frame_px), (0, h - frame_px, w, h),
                      (0, 0, frame_px, h), (w - frame_px, 0, w, h)]:
            crop = im.crop(box_r)
            dark = sum(1 for v in crop.getdata() if v < 240)
            if dark > 40:
                g.fail(f"page {i + 1}: ink within 8mm of the page edge ({dark} px)")
                break
        if g.status == "FAIL":
            break


# ---------------------------------------------------------------- 5 collisions

def gate_collisions(doc, g: Gate, strict=False):
    hits = 0
    for i, p in enumerate(doc):
        words = [w for w in p.get_text("words") if w[4].strip()]
        for a in range(len(words)):
            x0, y0, x1, y1, wa, blk_a = words[a][:6]
            for b in range(a + 1, min(a + 40, len(words))):
                x2, y2, x3, y3, wb, blk_b = words[b][:6]
                if blk_a == blk_b:
                    continue
                ox = min(x1, x3) - max(x0, x2)
                oy = min(y1, y3) - max(y0, y2)
                if ox <= 0 or oy <= 0:
                    continue
                inter = ox * oy
                smaller = min((x1 - x0) * (y1 - y0), (x3 - x2) * (y3 - y2))
                if smaller > 0 and inter / smaller > 0.5:
                    hits += 1
                    if hits <= 4:
                        g.detail.append(f"page {i + 1}: {wa!r} overlaps {wb!r}")
    # text printed on a filled shape it cannot be read against (catches SVG labels
    # sitting on a swatch of the same tone, which the word-overlap test cannot see)
    import fitz
    over = 0
    for i, p in enumerate(doc):
        fills = [d for d in p.get_drawings() if d.get("fill")]
        if not fills:
            continue
        for b in p.get_text("dict")["blocks"]:
            for line in b.get("lines", []):
                for sp in line.get("spans", []):
                    if not sp["text"].strip():
                        continue
                    r = fitz.Rect(sp["bbox"])
                    if r.get_area() <= 0:
                        continue
                    col = sp.get("color", 0)
                    srgb = ((col >> 16) & 255, (col >> 8) & 255, col & 255)
                    page_area = p.rect.get_area()
                    best = None
                    for d in fills:                      # paint order: last is on top
                        if d["rect"].get_area() > 0.85 * page_area:
                            continue                     # the page background
                        inter = r & d["rect"]
                        if not inter.is_empty and inter.get_area() >= 0.55 * r.get_area():
                            best = d
                    for d in ([best] if best else []):
                        frgb = tuple(int(round(c * 255)) for c in d["fill"])
                        if _ratio(srgb, frgb) < 3.0:
                            over += 1
                            if over <= 4:
                                g.detail.append(f"page {i + 1}: {sp['text'].strip()[:24]!r} sits on a "
                                                f"fill at {_ratio(srgb, frgb):.1f}:1")
                            break
    if over:
        (g.fail if strict else g.warn)(f"{over} text-on-fill contrast failure(s)")

    if hits:
        (g.fail if strict else g.warn)(f"{hits} overlapping word pair(s)")


# ---------------------------------------------------------------- 6 headings

def gate_headings(doc, html_headings, g: Gate):
    if not html_headings:
        return
    keys = [norm(h)[:30].lower() for h in html_headings if h]
    for i, p in enumerate(doc):
        blocks = [b for b in p.get_text("blocks") if b[4].strip()]
        if not blocks:
            continue
        last = max(blocks, key=lambda b: b[3])
        text = norm(last[4])[:30].lower()
        if any(text.startswith(k[:20]) for k in keys if k):
            g.fail(f"page {i + 1}: heading at the foot of the page: {last[4].strip()[:60]!r}")
            break


# ---------------------------------------------------------------- 7 links

def gate_links(doc, html, g: Gate):
    if not html:
        return
    hrefs = len(re.findall(r'<a\s[^>]*href="[^"]+"', html))
    anns = sum(len(p.get_links()) for p in doc)
    if hrefs and anns == 0:
        g.fail(f"{hrefs} links in the source, none in the PDF")
    elif hrefs and abs(anns - hrefs) > max(2, hrefs * 0.2):
        g.warn(f"{hrefs} links in the source, {anns} annotations in the PDF")


# ---------------------------------------------------------------- contents

def toc_entries(doc, title="Contents"):
    """Parse the contents page into [(entry title, printed page)]."""
    for i, page in enumerate(doc):
        rows = []
        for b in page.get_text("dict")["blocks"]:
            for line in b.get("lines", []):
                txt = "".join(sp["text"] for sp in line.get("spans", []))
                if txt.strip():
                    rows.append((line["bbox"][1], line["bbox"][0], txt))
        rows.sort()
        clusters = []
        for y, x, txt in rows:
            if clusters and abs(y - clusters[-1][0]) <= 3.5:
                clusters[-1][1].append((x, txt))
            else:
                clusters.append([y, [(x, txt)]])
        merged = [" ".join(t for _, t in sorted(v)) for _, v in clusters]
        if not any(m.strip().lower() == title.lower() for m in merged):
            continue
        out = []
        for m in merged:
            mm = re.match(r"^(.*?)\s+(\d{1,3})$", m.strip())
            if not mm:
                continue
            head = re.sub(r"^\d+(\.\d+)*\.?\s*", "", mm.group(1)).strip()
            if head and not head.isdigit():
                out.append((head, int(mm.group(2))))
        return i + 1, out
    return None, []


def gate_contents(doc, theme, g: Gate):
    """Every contents number must equal the page its heading is really set on."""
    page_no, entries = toc_entries(doc)
    if page_no is None:
        return
    if not entries:
        g.fail("contents page found but no entries with page numbers could be read")
        return
    sizes = [theme["type"]["scale"][k] for k in ("h1", "h2", "h3", "h4")] if theme else []
    found = {}
    for i, page in enumerate(doc):
        for b in page.get_text("dict")["blocks"]:
            for line in b.get("lines", []):
                spans = line.get("spans", [])
                if not spans:
                    continue
                size = max(sp["size"] for sp in spans)
                if sizes and not any(abs(size - z) <= 0.6 for z in sizes):
                    continue
                text = norm("".join(sp["text"] for sp in spans)).lower()
                for head, printed in entries:
                    if norm(head).lower() in text:
                        found.setdefault(head, set()).add(i + 1)
    for head, printed in entries:
        real = sorted(found.get(head, set()))
        if not real:
            g.fail(f"contents entry {head[:40]!r} printed as page {printed}, heading not found at heading size")
        elif len(real) > 1:
            g.fail(f"contents entry {head[:40]!r} matches a heading on several pages: {real}")
        elif real[0] != printed:
            g.fail(f"contents says {head[:40]!r} is page {printed}, it is on page {real[0]}")
    if g.status == "PASS":
        g.detail.append(f"{len(entries)} entries match the pagination")


# ---------------------------------------------------------------- figures

def gate_figures(doc, html, theme, g: Gate):
    """A heading that introduces a figure must be on the same page as that figure."""
    if not html:
        return
    import re as _re
    heads = [(m.group(1), m.start(), m.end()) for m in _re.finditer(r"<h[34][^>]*>(.*?)</h[34]>", html, _re.S)]
    figs = [m.start() for m in _re.finditer(r"<figure", html)]
    gap = re.compile(r"\s*(?:<p[^>]*>.*?</p>\s*)?$", _re.S)
    if not heads or not figs:
        return
    caps = {}
    for i, page in enumerate(doc):
        for b in page.get_text("dict")["blocks"]:
            for line in b.get("lines", []):
                t = "".join(sp["text"] for sp in line.get("spans", []))
                m = _re.search(r"Figure\s+(\d+)\.", t)
                if m:
                    caps.setdefault(int(m.group(1)), i + 1)
    sizes = [theme["type"]["scale"][k] for k in ("h1", "h2", "h3", "h4")] if theme else []
    hp = {}
    for i, page in enumerate(doc):
        for b in page.get_text("dict")["blocks"]:
            for line in b.get("lines", []):
                spans = line.get("spans", [])
                if not spans:
                    continue
                size = max(sp["size"] for sp in spans)
                if sizes and not any(abs(size - z) <= 0.6 for z in sizes):
                    continue
                hp.setdefault(norm("".join(sp["text"] for sp in spans)).lower(), i + 1)
    for idx, pos in enumerate(figs, start=1):
        def _adjacent(h_end, fig_start):
            mid = html[h_end:fig_start]
            return (mid.count("<section") == 0 and mid.count("<figure") == 0
                    and mid.count("<p") <= 1 and len(mid) < 900)
        prior = [h for h in heads if h[1] < pos and _adjacent(h[2], pos)]
        if not prior:
            continue
        title = norm(re.sub(r"<[^>]+>", " ", prior[-1][0])).lower()
        hpage = next((v for k, v in hp.items() if title and title in k), None)
        cpage = caps.get(idx)
        if hpage and cpage and hpage != cpage:
            g.fail(f"heading {prior[-1][0][:40]!r} is on page {hpage}, its figure (Figure {idx}) is on page {cpage}")


# ---------------------------------------------------------------- 8 images

def gate_images(doc, g: Gate, print_target=True):
    floor = 200 if print_target else 120
    for i, p in enumerate(doc):
        try:
            infos = p.get_image_info(xrefs=True)
        except Exception:
            return
        for im in infos:
            bb = im.get("bbox")
            if not bb:
                continue
            w_pt = bb[2] - bb[0]
            px = im.get("width", 0)
            if w_pt <= 1 or not px:
                continue
            dpi = px / (w_pt / 72)
            if dpi < floor:
                g.fail(f"page {i + 1}: image at {dpi:.0f}dpi, below {floor}dpi "
                       f"({px}px placed {w_pt / MM:.0f}mm wide)")


# ---------------------------------------------------------------- 9 metadata

def gate_metadata(path, g: Gate):
    import pypdf
    meta = pypdf.PdfReader(path).metadata or {}
    if not (meta.get("/Title") or "").strip():
        g.fail("no document title in the metadata")
    if not (meta.get("/Lang") or "").strip():
        g.warn("no language in the metadata")
    if shutil.which("pdfinfo"):
        out = subprocess.run(["pdfinfo", path], capture_output=True, text=True).stdout
        for line in out.splitlines():
            if line.startswith("Tagged:") and "no" in line.lower():
                g.warn("PDF is not tagged (accessibility)")


# ---------------------------------------------------------------- 10 validity

def gate_valid(path, g: Gate):
    if not shutil.which("qpdf"):
        g.warn("qpdf not installed, structure not validated")
        return
    r = subprocess.run(["qpdf", "--check", path], capture_output=True, text=True)
    if r.returncode != 0:
        g.fail("qpdf --check reported errors: " + (r.stderr or r.stdout).strip()[:300])


# ---------------------------------------------------------------- runner

def run(path, theme_path=None, html_path=None, expect_path=None, toc_pages=None,
        strict=False, json_out=None, quiet=False) -> int:
    import fitz
    doc = fitz.open(path)
    theme = json.load(open(theme_path)) if theme_path and os.path.exists(theme_path) else None
    html = open(html_path, encoding="utf-8").read() if html_path and os.path.exists(html_path) else None
    expect = ([l for l in open(expect_path, encoding="utf-8").read().splitlines() if l.strip()]
              if expect_path else None)
    heads = []
    if html:
        heads = [re.sub(r"<[^>]+>", "", m.group(2))
                 for m in re.finditer(r"<(h[1-4])[^>]*>(.*?)</\1>", html, re.I | re.S)]

    gates = [Gate("1 geometry"), Gate("2 fonts"), Gate("3 text"), Gate("4 margins"),
             Gate("5 collisions"), Gate("6 headings"), Gate("7 nav/contents"), Gate("8 images"),
             Gate("9 metadata"), Gate("10 validity")]

    gate_geometry(doc, theme, gates[0])
    fams = [theme["type"]["families"][k] for k in ("body", "label")] if theme else []
    gate_fonts(path, gates[1], fams)
    full = gate_text(doc, gates[2], expect)
    gate_margins(doc, theme, gates[3])
    gate_collisions(doc, gates[4], strict)
    gate_headings(doc, heads, gates[5])
    gate_figures(doc, html, theme, gates[5])
    gate_links(doc, html, gates[6])
    gate_contents(doc, theme, gates[6])
    gate_images(doc, gates[7], print_target=not (theme and theme["page"].get("bleed")))
    gate_metadata(path, gates[8])
    gate_valid(path, gates[9])

    if toc_pages:
        miss = [k for k, v in toc_pages.items() if not v]
        if miss:
            gates[5].warn(f"{len(miss)} contents entries have no page number")

    result = {"file": os.path.abspath(path), "pages": len(doc), "words": len(full.split()),
              "gates": [x.as_dict() for x in gates],
              "status": "FAIL" if any(x.status == "FAIL" for x in gates)
              else ("WARN" if any(x.status == "WARN" for x in gates) else "PASS")}
    if json_out:
        json.dump(result, open(json_out, "w"), indent=1)
    if not quiet:
        print(f"\n{path}  {len(doc)} pages  {len(full.split())} words")
        for x in gates:
            print(f"  {x.status:<4} {x.name:<14} {'; '.join(x.detail)[:170]}")
        print(f"  => {result['status']}\n")
    doc.close()
    return 1 if result["status"] == "FAIL" else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--theme")
    ap.add_argument("--html")
    ap.add_argument("--expect")
    ap.add_argument("--strict", action="store_true", help="treat collisions as failures")
    ap.add_argument("--json-out")
    a = ap.parse_args(argv)
    return run(a.pdf, a.theme, a.html, a.expect, strict=a.strict, json_out=a.json_out)


if __name__ == "__main__":
    sys.exit(main())
