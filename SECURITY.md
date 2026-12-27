# Security Policy

## Supported Versions

Only the latest version on the `main` branch is supported with security updates.

## Reporting a Vulnerability

If you discover a security or privacy vulnerability in `pdf-authoring`, please report it privately using GitHub's **Private Vulnerability Reporting** on this repository's Security tab rather than opening a public issue.

Please include:
- A clear description of the issue and potential impact
- Steps to reproduce or a minimal proof of concept
- Any affected scripts or templates

## Threat Model & Usage Guidance

- `scripts/build.py` and `scripts/probe_engine.py` invoke headless Chromium with `--no-sandbox` and `--allow-file-access-from-files` so local HTML, CSS, and bundled font assets can be rendered to PDF.
- **Only run `build.py` on trusted HTML/SVG content.** Do not render untrusted third-party HTML files with this pipeline.
