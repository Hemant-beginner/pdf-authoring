# pdf-authoring

A skill that teaches a coding agent to build PDFs that look professionally produced: page geometry, a type scale, a heading hierarchy with colour coded by importance, images, flowcharts, diagrams, charts, twelve document styles and forty field templates, with ten verification gates that run before anything is delivered.

It is engine-agnostic. The default path is HTML plus print CSS plus headless Chromium, because every coding agent can run that. Typst, LaTeX, WeasyPrint and ReportLab are documented routes with their own notes.

## What is in here

```
SKILL.md                  the operating manual: pipeline, rules, file map, install
references/               13 files, every rule sourced
templates/templates.json  40 writing templates, machine-readable
scripts/                  build, scaffold, contrast maths, PDF gates, engine probe
assets/themes/            five complete themes (book, report, paper, editorial, brief)
assets/css/print.css      the print stylesheet every build uses
assets/fonts/             Inter, Source Serif 4, JetBrains Mono (SIL OFL)
examples/style-sampler/   a 16-page specimen that shows every element and passes the gates
tests/run_tests.py        the skill's own test suite
```

## Quick start

```bash
python3 scripts/build.py --doctor          # what is installed
python3 scripts/newdoc.py --list           # the 40 templates
python3 scripts/newdoc.py --template policy-brief --out brief/
# write the content into brief/index.html
python3 scripts/build.py brief/index.html \
        --theme assets/themes/brief.json \
        --out brief/policy-brief.pdf --toc --bookmarks --check
```

`--check` runs ten gates and writes `policy-brief.check.json` next to the PDF. Any failure exits non-zero.

## The specimen

`examples/style-sampler/Style-Sampler.pdf` is the system on display: a full-bleed cover, a generated contents page, the page-geometry diagram, the type scale, the live heading ladder with measured contrast, the palette with WCAG and APCA figures, two charts drawn from real data in the repository, a flowchart, a container diagram, a sequence diagram, tables, callouts, footnotes, and the forty-template catalogue. Every page was rendered to an image and inspected; all ten gates pass.

## Dependencies

Python 3 with `pypdf`, `pymupdf` and `pillow`, plus a Chromium binary. `qpdf`, `ghostscript`, `pdffonts` and `pdfinfo` are optional and each one adds a gate.

## Install

| Agent | Where |
|---|---|
| Antigravity | `.agents/skills/pdf-authoring/` or `~/.gemini/config/skills/pdf-authoring/` |
| Claude Code | `.claude/skills/pdf-authoring/` or `~/.claude/skills/pdf-authoring/` |
| OpenCode | `.opencode/skills/pdf-authoring/` or `~/.config/opencode/skills/pdf-authoring/` |
| Cursor | a rule in `.cursor/rules/` that points at `SKILL.md`, or paste the stage list |
| Codex, Copilot, Gemini CLI | add `AGENTS.md.snippet` to `AGENTS.md` |

## Licence

MIT for the skill text and scripts. The three font families are under the SIL Open Font License; their licence terms travel with the font files.
