#!/usr/bin/env python3
"""Regenerate the two raster figures in the style sampler.

Both charts are drawn from real data in this repository: the measured WCAG
contrast of each palette token, and the type scales of the five themes.
Run:  python3 make_figures.py   (needs matplotlib)
"""
import json, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from contrast import wcag_ratio, hex_to_rgb

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans"],
    "font.size": 9,
    "axes.edgecolor": "#75828B",
    "axes.linewidth": 0.8,
    "axes.labelcolor": "#39424A",
    "xtick.color": "#5B656D",
    "ytick.color": "#5B656D",
    "svg.fonttype": "path",
})

theme = json.load(open(os.path.join(ROOT, "assets/themes/report.json")))
c = theme["colour"]

# ---- figure 1: contrast of every text token against paper -------------------
tokens = [("ink", "body"), ("ink2", "secondary"), ("ink3", "caption"), ("h2", "H2"),
          ("h3", "H3"), ("link", "link"), ("rule_strong", "rule (3:1)")]
vals = [wcag_ratio(hex_to_rgb(c[k]), hex_to_rgb(c["paper"])) for k, _ in tokens]
labels = [lab for _, lab in tokens]

fig, ax = plt.subplots(figsize=(6.6, 2.5), dpi=300)
bars = ax.barh(labels[::-1], vals[::-1], color=[c["h3"] if v < 7 else c["h2"] for v in vals[::-1]],
               height=0.62)
ax.axvline(4.5, color="#8A5A00", lw=1.2, ls=(0, (4, 3)))
ax.axvline(3.0, color="#9B1C1C", lw=1.0, ls=(0, (2, 3)))
ax.text(4.6, len(labels) - 0.35, "4.5:1  body text", color="#8A5A00", fontsize=7.5)
ax.text(3.06, -0.95, "3:1  graphics", color="#9B1C1C", fontsize=7.5)
for b, v in zip(bars, vals[::-1]):
    ax.text(v + 0.25, b.get_y() + b.get_height() / 2, f"{v:.1f}", va="center", fontsize=7.5,
            color="#39424A")
ax.set_xlim(0, 20)
ax.set_ylim(-1.2, len(labels) - 0.2)
ax.set_xlabel("Contrast ratio against paper (WCAG 2.2)")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.tick_params(length=0)
fig.tight_layout(pad=0.3)
fig.savefig(os.path.join(HERE, "figures/fig-contrast.png"), dpi=300)
plt.close(fig)

# ---- figure 2: type scales of the five themes ------------------------------
themes = {}
for name in ("book", "report", "paper", "editorial", "brief"):
    themes[name] = json.load(open(os.path.join(ROOT, f"assets/themes/{name}.json")))

levels = ["body", "h4", "h3", "h2", "h1", "display"]
fig, ax = plt.subplots(figsize=(6.6, 2.6), dpi=300)
for i, (name, t) in enumerate(themes.items()):
    ys = [t["type"]["scale"][l] for l in levels]
    ax.plot(range(len(levels)), ys, marker="o", ms=3.5, lw=1.4,
            color=[c["h2"], "#3F6212", "#9A210C", "#14568C", "#8A5A00"][i], label=name)
ax.set_xticks(range(len(levels)))
ax.set_xticklabels(["body", "H4", "H3", "H2", "H1", "display"])
ax.set_yscale("log")
ax.set_yticks([8, 10, 13, 20, 30, 50])
ax.set_yticklabels(["8", "10", "13", "20", "30", "50"])
ax.set_ylabel("size (pt, log scale)")
ax.grid(axis="y", color="#D5D9DD", lw=0.5)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(frameon=False, ncol=5, fontsize=7.5, loc="lower center", bbox_to_anchor=(0.5, 1.0))
fig.tight_layout(pad=0.3)
fig.savefig(os.path.join(HERE, "figures/fig-scale.png"), dpi=300)
plt.close(fig)
print("wrote figures/fig-contrast.png and figures/fig-scale.png")
