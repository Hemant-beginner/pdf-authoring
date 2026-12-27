#!/usr/bin/env python3
"""Scaffold a document from one of the 40 templates.

    python3 newdoc.py --list
    python3 newdoc.py --template policy-brief --out brief/

Writes out/index.html with the template's section skeleton, a cover, a
contents page, the furniture the style needs, and every section's job and
word budget as an HTML comment so the writer sees them without them
printing. Also writes out/manifest.json (template, budgets, gates, sources)
and out/expect.txt (the strings the text gate should find).

Then build it:

    python3 scripts/build.py brief/index.html --theme assets/themes/brief.json \
            --out brief/brief.pdf --toc --bookmarks --check
"""
from __future__ import annotations
import argparse, html, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES = os.path.join(ROOT, "templates/templates.json")

def load():
    return json.load(open(TEMPLATES, encoding="utf-8"))

def listing(data):
    field = None
    for t in data["templates"]:
        if t["field"] != field:
            field = t["field"]
            print(f"\n{field}")
        print(f"  {t['id']:<34} {t['title']:<42} {t['pages']:>6} pp  {t['style']}")

def pick(data, tid):
    for t in data["templates"]:
        if t["id"] == tid:
            return t
    raise SystemExit(f"no template '{tid}'. Run --list.")

def esc(s):
    return html.escape(s, quote=True)

def build_html(t: dict, title: str, author: str) -> str:
    long_doc = int(str(t["pages"]).split("-")[-1]) >= 9
    cover_kicker = t["field"]
    front = t.get("front", [])
    sub = front[0] if front else t["use"]

    parts = []
    parts.append(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{esc(title)}</title>
<meta name="author" content="{esc(author)}">
<meta name="description" content="{esc(t['use'])}">
</head>
<body data-running-head="{esc(title)}" data-author="{esc(author)}" data-subject="{esc(t['use'])}">

<!-- ============================================================
     {t['title']}
     Field: {t['field']}   Style: {t['style']}   Theme: {t['theme']}
     Budget: {t['pages']} pages, about {t['words']} words
     {t['use']}
     ============================================================ -->

<section class="cover cover--solid">
  <div class="top">
    <div class="kicker">{esc(cover_kicker)}</div>
  </div>
  <div>
    <h1>{esc(title)}</h1>
    <p class="sub">{esc(sub)}</p>
  </div>
  <div class="meta">
    <span>{esc(author)}</span>
    <span>{t['title']}</span>
    <span>Version 1.0</span>
  </div>
</section>
""")

    if long_doc:
        parts.append("""
<!-- Contents. build.py fills the page numbers; leave the spans empty. -->
<section class="toc">
  <h1>Contents</h1>
  <ol>
""")
        for s in t["sections"]:
            sid = f"s{s['n'].replace('.', '-')}"
            parts.append(f'    <li><span class="t"><a class="plain" href="#{sid}">{esc(s["n"])}. {esc(s["h"])}</a></span>'
                         f'<span class="dots"></span><span class="pg" data-for="{sid}"></span></li>\n')
        parts.append("  </ol>\n</section>\n")

    # summary block for documents that open with a conclusion
    if t["id"] in ("biz-strategy-memo", "policy-brief", "tech-design-doc", "product-prd"):
        parts.append("""
<!-- The summary block: conclusion first, one page maximum. -->
<section class="panel" style="break-after: page;">
  <h2 style="margin-top:0">Summary</h2>
  <p class="lead">State the recommendation or the finding in one sentence, then the three reasons, then the caveat.</p>
  <div class="kpis">
    <div class="kpi"><div class="v">00</div><div class="l">first key figure</div></div>
    <div class="kpi"><div class="v">00</div><div class="l">second key figure</div></div>
    <div class="kpi"><div class="v">00</div><div class="l">third key figure</div></div>
  </div>
</section>
""")

    for s in t["sections"]:
        sid = f"s{s['n'].replace('.', '-')}"
        words = s.get("words") or 0
        budget = f"{words} words" if words else "as long as the material needs"
        parts.append(f"""
<!-- {s['job']}  Budget: {budget} -->
<section id="{sid}">
  <h2><span class="hnum">{esc(s['n'])}</span>{esc(s['h'])}</h2>
  <p class="lead">{esc(s['job'])}</p>
  <div class="prose">
    <p>Replace this paragraph with the content described here: {esc(s['fill'])}</p>
  </div>
</section>
""")

    if t.get("back"):
        parts.append("""
<!-- Back matter -->
<section class="page-break">
  <h2><span class="hnum">A</span>Appendix</h2>
  <div class="prose">
    <p>Supporting material: raw data, checklists, full tables, method notes.</p>
  </div>
</section>
""")

    parts.append(f"""
<section class="colophon">
  <p><b>{esc(title)}</b>. {esc(t['title'])}. Built with the pdf-authoring skill.
  Style: {t['style']}. Theme: {t['theme']}. Version 1.0.</p>
  <p>Evidence convention: {esc(t['evidence'])}</p>
</section>

</body>
</html>
""")
    return "".join(parts)

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--template")
    ap.add_argument("--out")
    ap.add_argument("--title")
    ap.add_argument("--author", default="")
    a = ap.parse_args(argv)
    data = load()
    if a.list or not a.template:
        listing(data)
        return 0
    t = pick(data, a.template)
    out = a.out or t["id"]
    os.makedirs(out, exist_ok=True)
    title = a.title or t["title"]
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(build_html(t, title, a.author))
    json.dump({"template": t["id"], "title": title, "style": t["style"], "theme": t["theme"],
               "budget_pages": t["pages"], "budget_words": t["words"],
               "gates": t["gates"], "sources": t["sources"]},
              open(os.path.join(out, "manifest.json"), "w"), indent=1)
    with open(os.path.join(out, "expect.txt"), "w", encoding="utf-8") as f:
        for s in t["sections"]:
            f.write(f"{s['h']}\n")
    print(f"{out}/index.html   ({t['title']}, {t['pages']} pages, theme {t['theme']})")
    print(f"next: python3 scripts/build.py {out}/index.html --theme assets/themes/{t['theme']}.json "
          f"--out {out}/{t['id']}.pdf --toc --bookmarks --check")
    return 0

if __name__ == "__main__":
    sys.exit(main())
