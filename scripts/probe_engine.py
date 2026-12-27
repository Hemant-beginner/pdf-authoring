#!/usr/bin/env python3
"""Measure what the local Chromium actually supports, instead of guessing.

    python3 probe_engine.py

Builds three small probe documents, prints one PDF, and reports what the
engine did with each paged-media feature this skill relies on. The table in
references/07-engines.md was produced by this script on 2026-12-28 with
Chromium 159; run it again after any engine upgrade.
"""
from __future__ import annotations
import os, re, subprocess, sys, tempfile
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build import find_chrome

PROBE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><style>
@page { size: A4; margin: 22mm 20mm 26mm 20mm;
  @top-left { content: "HEADLEFT"; font-size: 8pt; }
  @bottom-right { content: "P" counter(page); font-size: 8pt; }
  @bottom-left { content: "of " counter(pages); font-size: 8pt; }
}
@page wide { size: A4 landscape; }
@page :left { margin-left: 30mm; }
body { font-family: "DejaVu Serif"; font-size: 10pt; }
h2 { string-set: sect content(); }
.wide { page: wide; }
.fixed { position: fixed; top: 6mm; right: 0; font-size: 7pt; }
.card { break-inside: avoid; height: 90mm; border: 1px solid #999; }
.cols { column-count: 2; column-gap: 7mm; }
</style></head><body>
<div class="fixed">FIXED</div>
<h2>STRINGTEST</h2>
<div class="cols"><p>%s</p><p>%s</p></div>
<div class="card">CARDONE</div>
<div class="card">CARDTWO</div>
<div class="wide"><h2>WIDEPAGE</h2><p>landscape</p></div>
</body></html>"""


def render(chrome, html, pdf):
    cmd = [chrome, "--headless", "--disable-gpu"]
    if (hasattr(os, "geteuid") and os.geteuid() == 0) or os.environ.get("PDF_AUTHORING_NO_SANDBOX") == "1":
        cmd.append("--no-sandbox")
    cmd.extend(["--no-pdf-header-footer", f"--print-to-pdf={pdf}",
                "--virtual-time-budget=4000", Path(html).resolve().as_uri()])
    subprocess.run(cmd, capture_output=True, timeout=120)


def main() -> int:
    chrome = find_chrome()
    if not chrome:
        print("no chromium found")
        return 2
    import fitz
    tmp = tempfile.mkdtemp()
    html = os.path.join(tmp, "probe.html")
    pdf = os.path.join(tmp, "probe.pdf")
    filler = "word " * 300
    open(html, "w").write(PROBE % (filler, filler))
    render(chrome, html, pdf)

    doc = fitz.open(pdf)
    text = [p.get_text() for p in doc]
    joined = "\n".join(text)
    sizes = [(round(p.rect.width), round(p.rect.height)) for p in doc]

    def yes(cond):
        return "yes" if cond else "NO"

    rows = [
        ("@page size and margins honoured", yes(abs(sizes[0][0] - 595) <= 1 and abs(sizes[0][1] - 842) <= 1),
         f"first page {sizes[0][0]}x{sizes[0][1]}pt"),
        ("@page margin boxes (@top-left, @bottom-right)", yes("HEADLEFT" in joined), "running head printed"),
        ("counter(page)", yes(re.search(r"P\d", joined) is not None), "folio printed"),
        ("counter(pages)", yes(re.search(r"of \d", joined) is not None), "total printed"),
        ("named page with landscape size", yes(any(s[0] > s[1] for s in sizes)), f"sizes {sizes}"),
        ("mirrored @page :left margins", "manual", "check the left margin on page 2"),
        ("string-set running section", yes("STRINGTEST" in joined.split("\n")[0]), "only body text counts if NO"),
        ("position: fixed repeats on every page", yes(joined.count("FIXED") > 1), f"{joined.count('FIXED')} occurrences"),
        ("break-inside: avoid on cards", "manual", "check CARDONE and CARDTWO are not split"),
        ("tagged output", yes("yes" in subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout.split("Tagged:")[-1][:12].lower()),
         "pdfinfo Tagged"),
    ]
    width = max(len(r[0]) for r in rows)
    print(f"engine: {chrome}\n")
    for name, res, note in rows:
        print(f"  {name:<{width}}  {res:<6}  {note}")
    fonts = subprocess.run(["pdffonts", pdf], capture_output=True, text=True).stdout
    print("\n" + "\n".join(fonts.splitlines()[:6]))
    print(f"\nprobe files kept in {tmp}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
