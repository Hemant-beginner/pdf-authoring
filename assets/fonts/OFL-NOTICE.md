# Font licences

The three families in this folder are under the SIL Open Font License 1.1, which permits embedding in documents, modification and redistribution, provided the fonts are not sold on their own and any derivative keeps the same licence and a different name.

| Family | Source | Licence |
|---|---|---|
| Inter | https://github.com/rsms/inter | SIL OFL 1.1 |
| Source Serif 4 | https://github.com/adobe-fonts/source-serif | SIL OFL 1.1 |
| JetBrains Mono | https://github.com/JetBrains/JetBrainsMono | SIL OFL 1.1 |

The files here are static instances (weight 400, 600, 700; optical size 20 for Source Serif 4), subset to Latin and Latin Extended, converted from the Google Fonts variable originals with fontTools. Static instances are used because Chromium embeds a variable font as Type 3, which fails the font gate; see `references/07-engines.md`.
