#!/usr/bin/env python3
"""Build a professional PDF from HTML, with contents, bookmarks and gates.

    python3 build.py index.html --theme assets/themes/report.json \
            --out document.pdf --toc --bookmarks --check

What it does
  1. reads the theme JSON and turns it into CSS variables and @page rules
  2. inlines the fonts (base64) and print.css into the HTML
  3. renders with headless Chromium
  4. locates every heading in the rendered PDF and fills the contents page
     with the real page numbers, re-rendering until they stop moving
  5. writes the PDF outline and the metadata with pypdf
  6. runs the gates in check_pdf.py and exits non-zero on any FAIL

Why the two-pass contents: Chromium does not support target-counter() or
string-set, and does not generate a PDF outline, so page numbers have to be
read back out of the rendered file.  Measured on Chromium 159, 2026-12-28.
"""
from __future__ import annotations
import argparse, base64, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# ---------------------------------------------------------------- environment

def find_chrome() -> str | None:
    candidates = [
        os.environ.get("CHROME"),
        "google-chrome", "chromium", "chromium-browser",
        "google-chrome-stable", "chrome", "msedge",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    if sys.platform == "win32":
        for root in (os.environ.get("PROGRAMFILES"), os.environ.get("PROGRAMFILES(X86)"), os.environ.get("LOCALAPPDATA")):
            if root:
                candidates.extend([
                    os.path.join(root, "Google", "Chrome", "Application", "chrome.exe"),
                    os.path.join(root, "Microsoft", "Edge", "Application", "msedge.exe"),
                    os.path.join(root, "BraveSoftware", "Brave-Browser", "Application", "brave.exe"),
                ])
    for name in candidates:
        if not name:
            continue
        p = shutil.which(name) or (name if os.path.exists(name) else None)
        if p:
            return p
    return None

def doctor() -> int:
    print("pdf-authoring doctor\n")
    chrome = find_chrome()
    print(f"chromium         {chrome or 'MISSING  (required: no PDF can be built without it)'}")
    if chrome:
        try:
            out = subprocess.run([chrome, "--version"], capture_output=True, text=True, timeout=20).stdout.strip()
            print(f"  version        {out}")
        except Exception:
            pass
    for mod, why in [("pypdf", "contents, bookmarks, metadata"), ("fitz", "heading locations, margin and collision gates"),
                     ("PIL", "rasterising pages for the margin gate")]:
        try:
            __import__(mod)
            print(f"python {mod:<9} ok       ({why})")
        except ImportError:
            print(f"python {mod:<9} MISSING  ({why})   pip install {'pymupdf' if mod=='fitz' else mod.lower() if mod!='PIL' else 'pillow'}")
    for tool, why in [("qpdf", "structural validation"), ("pdffonts", "font embedding gate"),
                      ("pdfinfo", "page geometry gate"), ("gs", "PDF/A conversion and compression")]:
        print(f"{tool:<16} {'ok' if shutil.which(tool) else 'optional, missing'}  ({why})")
    return 0

# ---------------------------------------------------------------- theme to CSS

def theme_css(theme: dict, doc: dict) -> str:
    t, g = theme["type"], theme["grid"]
    pg, c = theme["page"], theme["colour"]
    m = pg["margin"]
    s = t["scale"]
    v = {
        "--paper": c["paper"], "--ink": c["ink"], "--ink2": c["ink2"], "--ink3": c["ink3"],
        "--rule": c["rule"], "--rule-strong": c["rule_strong"], "--tint": c["tint"],
        "--primary": c["primary"], "--h2-colour": c[c["hierarchy"]["h2"] if False else "h2"],
        "--h3-colour": c["h3"], "--link": c["link"],
        "--cover-bg": c["cover_bg"], "--cover-ink": c["cover_ink"],
        "--status-info": c["status"]["info"], "--status-success": c["status"]["success"],
        "--status-warning": c["status"]["warning"], "--status-critical": c["status"]["critical"],
        "--band-1": c["bands"][0]["hex"], "--band-2": c["bands"][1]["hex"], "--band-3": c["bands"][2]["hex"],
        "--band-4": c["bands"][3]["hex"], "--band-5": c["bands"][4]["hex"],
        "--body-pt": f"{s['body']}pt", "--small-pt": f"{s['small']}pt", "--micro-pt": f"{s['micro']}pt",
        "--h1-pt": f"{s['h1']}pt", "--h2-pt": f"{s['h2']}pt", "--h3-pt": f"{s['h3']}pt",
        "--h4-pt": f"{s['h4']}pt", "--display-pt": f"{s['display']}pt",
        "--leading": str(t["body_leading"]),
        "--baseline": f"{g['baseline_mm']}mm",
        "--space-1": f"{g['baseline_mm'] * 2}mm", "--space-2": f"{g['baseline_mm'] * 4}mm",
        "--space-3": f"{g['baseline_mm'] * 6}mm",
        "--gutter": f"{g['gutter_mm']}mm",
        "--m-top": f"{m['top']}mm", "--m-right": f"{m['right']}mm",
        "--m-bottom": f"{m['bottom']}mm", "--m-left": f"{m['left']}mm",
        "--measure": f"{t.get('measure_ch', 66)}ch",
        "--font-body": f'"{t["families"]["body"]}", Georgia, serif',
        "--font-label": f'"{t["families"]["label"]}", Helvetica, Arial, sans-serif',
        "--font-mono": f'"{t["families"]["mono"]}", Menlo, Consolas, monospace',
    }
    root = ":root{\n" + "\n".join(f"  {k}: {val};" for k, val in v.items()) + "\n}\n"

    size = pg["size"] + (" landscape" if pg.get("orientation") == "landscape" else "")
    head = doc.get("running_head") or doc.get("title") or ""
    title = doc.get("title") or ""
    folio = (f'@bottom-{ "left" if theme["style"] in ("monograph", "magazine") else "right" }'
             f' {{ content: counter(page); font-family: var(--font-label); font-size: 9pt; color: var(--ink3); }}')
    left_head = "" if head == title else head
    page = f"""
@page {{
  size: {size};
  margin: {m['top']}mm {m['right']}mm {m['bottom']}mm {m['left']}mm;
  @top-left  {{ content: "{left_head}"; font-family: var(--font-label); font-size: 8pt; letter-spacing: .05em; color: var(--ink3); }}
  @top-right {{ content: "{title}"; font-family: var(--font-label); font-size: 8pt; letter-spacing: .05em; color: var(--ink3); }}
  {folio}
}}
@page cover {{ margin: 0;
  @top-left {{ content: none; }} @top-right {{ content: none; }}
  @bottom-left {{ content: none; }} @bottom-right {{ content: none; }} @bottom-center {{ content: none; }} }}
@page wide {{ size: {pg['size']} landscape; }}
@page blank {{ @top-left {{ content: none; }} @top-right {{ content: none; }} @bottom-right {{ content: none; }} @bottom-left {{ content: none; }} }}
"""
    if m.get("gutter"):
        gt, gb = m["top"], m["bottom"]
        inner, outer = m["left"] + m["gutter"], m["right"]
        page += f"""
@page :left  {{ margin: {gt}mm {outer}mm {gb}mm {inner}mm; }}
@page :right {{ margin: {gt}mm {inner}mm {gb}mm {outer}mm; }}
"""
    return root + page

# ---------------------------------------------------------------- assets

def inline_assets(css_text: str, css_path: str) -> str:
    """Rewrite relative url(...) references to data URIs so the HTML is self-contained."""
    base = os.path.dirname(css_path)
    def repl(m):
        url = m.group(1).strip('"\'')
        if url.startswith("data:"):
            return m.group(0)
        p = os.path.normpath(os.path.join(base, url))
        if not os.path.exists(p):
            return m.group(0)
        mime = "font/woff2" if p.endswith(".woff2") else "image/png" if p.endswith(".png") else "application/octet-stream"
        data = base64.b64encode(open(p, "rb").read()).decode()
        return f"url(data:{mime};base64,{data})"
    return re.sub(r"url\(([^)]+)\)", repl, css_text)

def doc_info(html: str) -> dict:
    def grab(pattern, default=""):
        m = re.search(pattern, html, re.I | re.S)
        return m.group(1).strip() if m else default
    return {
        "title": grab(r"<title[^>]*>(.*?)</title>"),
        "running_head": grab(r'<body[^>]*data-running-head="([^"]*)"'),
        "author": grab(r'<body[^>]*data-author="([^"]*)"'),
        "subject": grab(r'<body[^>]*data-subject="([^"]*)"'),
        "lang": grab(r'<html[^>]*lang="([^"]*)"', "en"),
    }

# ---------------------------------------------------------------- headings

HEAD_RE = re.compile(r"<(h[1-4])\b([^>]*)>(.*?)</\1>", re.I | re.S)

def headings(html: str) -> list[dict]:
    """Every h1-h4 with the id it should be found by.

    A heading with no id of its own inherits the id of the section it sits in,
    which is what the contents page links to.
    """
    out, current, seen = [], None, set()
    tokens = re.finditer(r'<section[^>]*id="([^"]+)"|<(h[1-4])\b([^>]*)>(.*?)</\2>', html, re.I | re.S)
    for m in tokens:
        if m.group(1):
            current = m.group(1)
            continue
        tag, attrs, inner = m.group(2).lower(), m.group(3), m.group(4)
        hid = re.search(r'id="([^"]+)"', attrs)
        inner = re.sub(r'<span class="hnum">.*?</span>', " ", inner, flags=re.S)
        inner = re.sub(r"<br\s*/?>", " ", inner, flags=re.I)
        text = re.sub(r"<[^>]+>", "", inner)
        text = re.sub(r"\s+", " ", text).strip()
        if not text:
            continue
        if hid:
            key = hid.group(1)
        elif current and current not in seen:
            key = current                      # the section's own heading
        else:
            key = f"{current or 'h'}-{len(out)}"
        seen.add(key)
        out.append({"level": int(tag[1]), "id": key, "text": text, "toc": "data-toc" in attrs})
    return out

LIG = {"\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl",
       "\ufb05": "st", "\ufb06": "st", "\u2019": "'", "\u2018": "'", "\u201c": '"', "\u201d": '"',
       "\u2013": "-", "\u2014": "-", "\u00a0": " "}

def norm(s: str) -> str:
    for k, v in LIG.items():
        s = s.replace(k, v)
    return re.sub(r"\s+", " ", s).strip().lower()

def heading_sizes(theme: dict) -> list[float]:
    s = theme["type"]["scale"]
    return [s["h1"], s["h2"], s["h3"], s["h4"]]


def locate(pdf_path: str, hs: list[dict], sizes: list[float]) -> tuple[dict, dict]:
    """Map each heading to the page it is actually set on.

    Matching is by text AND by type size, because the contents page repeats
    every heading title at body size. A text-only search finds the contents
    page first and reports numbers that belong to an earlier pagination.
    """
    import fitz
    doc = fitz.open(pdf_path)
    want = sorted(((norm(h["text"]), h["id"]) for h in hs), key=lambda x: -len(x[0]))
    found: dict[str, list[int]] = {}
    for i, page in enumerate(doc):
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                spans = line.get("spans", [])
                if not spans:
                    continue
                size = max(s["size"] for s in spans)
                if not any(abs(size - z) <= 0.6 for z in sizes):
                    continue
                text = norm("".join(s["text"] for s in spans))
                if not text:
                    continue
                for w, hid in want:
                    if w and w in text:
                        found.setdefault(hid, []).append(i + 1)
                        break
    doc.close()
    pages = {k: v[0] for k, v in found.items()}
    dups = {k: sorted(set(v)) for k, v in found.items() if len(set(v)) > 1}
    return pages, dups


# ---------------------------------------------------------------- render

def render(chrome: str, html_path: str, pdf_path: str, extra: list[str] | None = None) -> None:
    cmd = [chrome, "--headless", "--disable-gpu"]
    if (hasattr(os, "geteuid") and os.geteuid() == 0) or os.environ.get("PDF_AUTHORING_NO_SANDBOX") == "1":
        cmd.append("--no-sandbox")
    cmd.extend([
        "--allow-file-access-from-files",
        "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}",
        "--virtual-time-budget=8000", "--run-all-compositor-stages-before-draw",
        Path(html_path).resolve().as_uri(),
    ])
    if extra:
        cmd += extra
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if not os.path.exists(pdf_path) or os.path.getsize(pdf_path) < 1000:
        sys.stderr.write(r.stderr[-2000:] + "\n")
        raise SystemExit(f"chromium did not produce {pdf_path}")

def fill_toc(html: str, pages: dict) -> str:
    def repl(m):
        hid = m.group(1)
        pg = pages.get(hid)
        return f'<span class="pg" data-for="{hid}">{pg if pg else ""}</span>'
    return re.sub(r'<span class="pg" data-for="([^"]+)">[^<]*</span>', repl, html)

def add_outline_and_meta(pdf_path: str, hs: list[dict], pages: dict, info: dict) -> int:
    import pypdf
    r = pypdf.PdfReader(pdf_path)
    w = pypdf.PdfWriter(clone_from=r)
    stack = []
    n = 0
    for h in hs:
        pg = pages.get(h["id"])
        if not pg:
            continue
        while stack and stack[-1]["level"] >= h["level"]:
            stack.pop()
        parent = stack[-1]["item"] if stack else None
        try:
            item = w.add_outline_item(h["text"][:120], pg - 1, parent=parent)
        except Exception:
            continue
        stack.append({"level": h["level"], "item": item})
        n += 1
    w.add_metadata({
        "/Title": info.get("title") or "Untitled",
        "/Author": info.get("author") or "",
        "/Subject": info.get("subject") or "",
        "/Creator": "pdf-authoring (Chromium + print.css)",
        "/Lang": info.get("lang") or "en",
    })
    tmp = pdf_path + ".tmp"
    with open(tmp, "wb") as f:
        w.write(f)
    os.replace(tmp, pdf_path)
    return n

# ---------------------------------------------------------------- main

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html", nargs="?")
    ap.add_argument("--theme", default=os.path.join(ROOT, "assets/themes/report.json"))
    ap.add_argument("--out", default=None)
    ap.add_argument("--toc", action="store_true", help="fill the contents page with real page numbers")
    ap.add_argument("--bookmarks", action="store_true", help="write the PDF outline from the headings")
    ap.add_argument("--check", action="store_true", help="run the gates and write <out>.check.json")
    ap.add_argument("--keep-html", action="store_true", help="keep the rendered HTML next to the PDF")
    ap.add_argument("--doctor", action="store_true")
    a = ap.parse_args(argv)
    if a.doctor:
        return doctor()
    if not a.html:
        ap.error("the following arguments are required: html")

    chrome = find_chrome()
    if not chrome:
        raise SystemExit("no chromium binary found; run --doctor")

    out = a.out or os.path.splitext(a.html)[0] + ".pdf"
    with open(a.theme, encoding="utf-8") as f:
        theme = json.load(f)
    with open(a.html, encoding="utf-8") as f:
        src = f.read()
    info = doc_info(src)
    hs = headings(src)

    css = ""
    fonts = os.path.join(ROOT, "assets/fonts/fonts.css")
    if os.path.exists(fonts):
        css += inline_assets(open(fonts, encoding="utf-8").read(), fonts)
    print_css = os.path.join(ROOT, "assets/css/print.css")
    css += inline_assets(open(print_css, encoding="utf-8").read(), print_css)
    css += theme_css(theme, info)

    html = src
    if "</head>" in html:
        html = html.replace("</head>", f"<style>\n{css}\n</style>\n</head>", 1)
    else:
        html = f"<style>\n{css}\n</style>\n" + html

    work = os.path.splitext(out)[0] + ".build.html"
    open(work, "w", encoding="utf-8").write(html)

    sizes = heading_sizes(theme)
    pages: dict = {}
    dups: dict = {}
    if a.toc or a.bookmarks:
        settled = False
        for attempt in range(6):
            render(chrome, work, out)
            pages, dups = locate(out, hs, sizes)
            new = fill_toc(html, pages) if a.toc else html
            if new == html:
                settled = True
                break
            html = new
            open(work, "w", encoding="utf-8").write(html)
        # render the settled html once more, then re-read the pagination
        render(chrome, work, out)
        pages, dups = locate(out, hs, sizes)
        if a.toc:
            written = dict(re.findall(r'<span class="pg" data-for="([^"]+)">(\d*)</span>', html))
            bad = [(k, written.get(k, ""), str(pages.get(k, ""))) for k in written
                   if written.get(k, "") != str(pages.get(k, ""))]
            if bad:
                raise SystemExit("contents page did not settle after 6 passes: "
                                 + ", ".join(f"{k}: wrote {w or '-'} but heading is on {r}" for k, w, r in bad[:6]))
        if dups:
            print("note: heading text appears at heading size on several pages: "
                  + ", ".join(f"{k} {v}" for k, v in dups.items()))
    else:
        render(chrome, work, out)

    if a.bookmarks:
        n = add_outline_and_meta(out, hs, pages, info)
        print(f"bookmarks: {n} entries")
    else:
        import pypdf
        r = pypdf.PdfReader(out); w = pypdf.PdfWriter(clone_from=r)
        w.add_metadata({"/Title": info.get("title") or "", "/Author": info.get("author") or "",
                        "/Subject": info.get("subject") or "", "/Lang": info.get("lang") or "en"})
        with open(out + ".tmp", "wb") as f:
            w.write(f)
        os.replace(out + ".tmp", out)

    if not a.keep_html:
        try: os.remove(work)
        except OSError: pass

    import pypdf
    r = pypdf.PdfReader(out)
    print(f"built {out}: {len(r.pages)} pages, {os.path.getsize(out)/1024:.0f} KB")

    if a.check:
        sys.path.insert(0, HERE)
        import check_pdf
        rc = check_pdf.run(out, theme_path=a.theme, html_path=a.html, toc_pages=pages if a.toc else None,
                          json_out=os.path.splitext(out)[0] + ".check.json")
        return rc
    return 0

if __name__ == "__main__":
    sys.exit(main())
