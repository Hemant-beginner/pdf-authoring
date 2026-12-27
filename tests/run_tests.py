#!/usr/bin/env python3
"""Test suite for the pdf-authoring skill.

    python3 tests/run_tests.py            # everything
    python3 tests/run_tests.py --fast     # skip the PDF build

Six checks:
  1 the five themes pass the contrast audit
  2 templates.json is well formed: 40 entries, unique ids, every section has a job and a budget
  3 every reference file exists and carries no banned characters
  4 every source URL in the references is well formed
  5 newdoc.py scaffolds a template and build.py turns it into a PDF
  6 the built PDF passes all ten gates
"""
from __future__ import annotations
import json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

BANNED = ["\u2014"]          # em dash: house style forbids it in written material
THEMES = ["book", "report", "paper", "editorial", "brief"]


def check(name, ok, detail=""):
    print(f"  {'PASS' if ok else 'FAIL'}  {name}" + (f"  {detail}" if detail else ""))
    return ok


def main(argv=None) -> int:
    fast = "--fast" in (argv or sys.argv[1:])
    results = []

    print("1. contrast audit")
    import contrast
    for t in THEMES:
        rc = contrast.audit_theme(os.path.join(ROOT, f"assets/themes/{t}.json"))
        results.append(check(f"theme {t}", rc == 0))

    print("2. templates")
    data = json.load(open(os.path.join(ROOT, "templates/templates.json")))
    tpl = data["templates"]
    results.append(check("40 templates", len(tpl) == 40, f"{len(tpl)} found"))
    results.append(check("unique ids", len({t["id"] for t in tpl}) == len(tpl)))
    results.append(check("every section has a job and a budget",
                         all(s["job"] and s["words"] >= 0 for t in tpl for s in t["sections"])))
    results.append(check("every template names a theme and a style",
                         all(t["theme"] in THEMES and t["style"] for t in tpl)))
    results.append(check("every template has checks and sources",
                         all(t["gates"] and t["sources"] for t in tpl)))

    print("3. references")
    refs = sorted(f for f in os.listdir(os.path.join(ROOT, "references")) if f.endswith(".md"))
    results.append(check("13 reference files", len(refs) == 13, ", ".join(refs)))
    bad = []
    for f in refs + ["SKILL.md"]:
        p = os.path.join(ROOT, "references", f) if f != "SKILL.md" else os.path.join(ROOT, f)
        txt = open(p, encoding="utf-8").read()
        for ch in BANNED:
            if ch in txt:
                bad.append(f"{f} contains {ch!r}")
    results.append(check("no em dashes in the skill text", not bad, "; ".join(bad)))

    print("4. sources")
    urls = []
    for f in refs + ["SKILL.md"]:
        p = os.path.join(ROOT, "references", f) if f != "SKILL.md" else os.path.join(ROOT, f)
        urls += re.findall(r"https?://[^\s,)\]|]+", open(p, encoding="utf-8").read())
    urls = sorted(set(u.rstrip(".,;:") for u in urls))
    results.append(check("every URL is well formed",
                         all(re.match(r"^https?://[a-z0-9.-]+\.[a-z]{2,}(/|$)", u) for u in urls),
                         f"{len(urls)} unique URLs"))

    if fast:
        print("\nskipped the build (--fast)")
    else:
        print("5. scaffold and build")
        tmp = tempfile.mkdtemp()
        r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts/newdoc.py"),
                            "--template", "tech-design-doc", "--out", tmp, "--title", "Test document"],
                           capture_output=True, text=True)
        results.append(check("newdoc scaffolds", r.returncode == 0 and os.path.exists(os.path.join(tmp, "index.html"))))
        out = os.path.join(tmp, "test.pdf")
        r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts/build.py"),
                            os.path.join(tmp, "index.html"), "--theme",
                            os.path.join(ROOT, "assets/themes/report.json"),
                            "--out", out, "--toc", "--bookmarks"],
                           capture_output=True, text=True)
        results.append(check("build produces a PDF", os.path.exists(out), (r.stderr or "")[-200:]))
        if os.path.exists(out):
            import check_pdf
            print("6. gates")
            rc = check_pdf.run(out, theme_path=os.path.join(ROOT, "assets/themes/report.json"),
                               html_path=os.path.join(tmp, "index.html"),
                               expect_path=os.path.join(tmp, "expect.txt"), quiet=True)
            results.append(check("ten gates pass on the fixture", rc == 0))

    print(f"\n{sum(results)}/{len(results)} checks passed")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
