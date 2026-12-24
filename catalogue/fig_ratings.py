"""Draw Fig. 2: tool ratings per toolchain layer from tamil_tooling_matrix.csv."""
import csv, collections, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

src = sys.argv[1] if len(sys.argv) > 1 else "tamil_tooling_matrix.csv"
out = sys.argv[2] if len(sys.argv) > 2 else "fig_ratings"
order = ["Text foundations", "Morphology and lexicon", "Syntax and annotation",
         "Corpora and data pipelines", "Speech", "OCR and documents",
         "Translation", "Evaluation", "Interfaces", "Heritage and fieldwork"]
cats = ["works", "partial", "adaptable", "missing"]
cols = {"works": "#1f5fb0", "partial": "#4f97e3", "adaptable": "#f08a4b", "missing": "#c4401a"}
hatch = {"works": "", "partial": "", "adaptable": "//", "missing": "xx"}
cnt = collections.Counter()
for r in csv.DictReader(open(src, encoding="utf-8")):
    cnt[(r["layer"], r["rating"])] += 1

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "hatch.linewidth": 0.6})
fig, ax = plt.subplots(figsize=(6.6, 3.8))
y = range(len(order))[::-1]
left = [0] * len(order)
for c in cats:
    vals = [cnt[(l, c)] for l in order]
    bars = ax.barh(list(y), vals, left=left, color=cols[c], hatch=hatch[c],
                   edgecolor="white", linewidth=1.0, height=0.64, label=c)
    for yy, v, l0 in zip(y, vals, left):
        if v:
            ax.text(l0 + v / 2, yy, str(v), ha="center", va="center", fontsize=8,
                    color="white" if c in ("works", "missing") else "#1a1a1a",
                    bbox=dict(boxstyle="round,pad=0.12", fc=cols[c], ec="none") if hatch[c] else None)
    left = [a + b for a, b in zip(left, vals)]
for yy, tot in zip(y, left):
    ax.text(tot + 0.2, yy, f"{tot}", va="center", fontsize=8, color="#555555")
ax.set_yticks(list(y)); ax.set_yticklabels(order)
ax.set_xlabel("Number of tools")
ax.set_xlim(0, max(left) + 1.5)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.xaxis.grid(True, color="#e6e6e6", linewidth=0.6); ax.set_axisbelow(True)
ax.legend(ncol=4, loc="upper center", bbox_to_anchor=(0.42, 1.13), frameon=False,
          handlelength=1.6, columnspacing=1.2)
fig.tight_layout()
fig.savefig(out + ".pdf"); fig.savefig(out + ".png", dpi=200)
print("saved", out)
