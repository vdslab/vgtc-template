---
name: reproducible-figures-and-data
description: >-
  Guides structuring and writing scripts in `scripts/` to fetch experimental data,
  record provenance, validate paired benchmarks, generate `booktabs` LaTeX tables,
  and plot publication-grade figures with semantic number-free filenames. Use this
  skill whenever acquiring paper data or creating/updating figures or tables.
---

# Reproducible Figures, Tables & Data Pipeline Skill

Use this skill whenever acquiring experimental measurements, generating summary tables, or producing figures for the manuscript. All automation lives in `scripts/` so every number and graphic in `document.tex` is auditable and reproducible.

Follow [naming-and-scripts.md](../../rules/naming-and-scripts.md) alongside this workflow.

---

## 1. End-to-End Pipeline in `scripts/`

Organize paper assets into clean single-purpose scripts (never place scripts inside `figs/` or at the repository root):

```text
scripts/
├── README.md
├── fetch_<source>_results.py       # Sync validated outputs & write provenance manifest
├── generate_<topic>_table.py       # Validate + aggregate CSV/JSON -> tables/<topic>.tex
└── plot_<topic>.py                 # Read derived CSV/JSON -> figs/<topic>.pdf (or .png)
```

### Step 1: Data Acquisition & Provenance (`scripts/fetch_*.py`)
1. Accept source directories/files via `argparse` (defaulting to relative paths or explicit CLI options—never hardcode `/Users/...` or `/home/...`).
2. Verify upstream quality gates before importing:
   - Reject runs marked `dirty=true` or exploratory/preliminary benchmarks unless explicitly flagged as such.
   - Verify matching input graph/dataset checksums, random seeds, and software commit SHAs.
3. Save compact derived CSV/JSON summaries under `data/` (never commit multi-gigabyte raw experiment dumps) and emit `data/provenance.json` recording:
   - Source repository, commit SHA, and clean-tree verification (`dirty: false`)
   - Hardware, OS, thread-count configuration, and effective hyperparameters
   - SHA-256 checksums of imported summary files

### Step 2: Validation & Statistical Aggregation (`scripts/generate_*_table.py`)
1. Enforce paired invariants: verify every `(dataset, condition)` cell covers the same complete set of seeds; never aggregate across mixed software versions or varying parameter counts silently.
2. Report appropriate statistics (mean ± std with `ddof=1`, median and IQR, geometric mean across scale ratios, and paired hypothesis tests with multiple-comparison correction such as Holm-Bonferroni where appropriate).
3. Represent failed/OOM/timeout runs as empty cells in CSV and `---` in LaTeX tables—never `0`.
4. Emit clean `booktabs` LaTeX tabular fragments (`\toprule`, `\midrule`, `\bottomrule`, zero vertical lines `|`) into `tables/<semantic-name>.tex`, and pull them into `document.tex` via `\input{tables/<semantic-name>}`. Never hand-edit generated `.tex` tables.

### Step 3: Publication-Grade Figure Generation (`scripts/plot_*.py`)
1. **Format Selection**:
   - Use **vector PDF** (`fig.savefig(..., format="pdf")`) for line charts, scatter plots with moderate point counts, boxplots, heatmaps, and diagrams so fonts and lines remain crisp at any zoom.
   - Use **300+ DPI PNG/PDF** only for massive graph layouts or millions of points where vector PDFs become prohibitively large or slow to render.
2. **VGTC Print Dimensions & Typography**:
   - Size figures natively to VGTC column widths (`3.33` inches single-column, `7.0` inches double-column) so font scaling stays true to print size.
   - Use `7--9 pt` sans-serif/matching fonts (`pdf.fonttype = 42` / TrueType embedding, never Type 3 bitmaps).
   - Ensure colorblind-safe palettes (e.g., Okabe-Ito, ColorBrewer, Viridis) paired with distinct markers/line styles so plots remain clear in grayscale printing.
3. **Comparison Fairness & Consistency**:
   - Keep axis limits, logarithmic/linear scales, color maps, node sizes, and stroke widths consistent across side-by-side method comparisons.
   - Never display internal version tags (`v3`, `v5.5`) or positional figure numbers (`Figure 3`) inside figure artwork or filenames.
4. **Semantic Naming**:
   - Write outputs to `figs/<semantic-name>.pdf` / `.png` (e.g., `figs/runtime-scaling-comparison.pdf`), never `figs/fig3.pdf`.

---

## 2. Verification Checklist

1. Run `python3 scripts/fetch_...` (when syncing data), `python3 scripts/generate_...`, and `python3 scripts/plot_...` cleanly from the repo root.
2. Inspect generated `.tex` tables for valid `booktabs` markup, consistent decimal places, `---` missing markers, and zero `|` column lines.
3. Run `make lint` (`check_manuscript.py`) to confirm all figure/table filenames and `\label{...}` keys follow semantic, number-free naming.
4. Rebuild `document.pdf` via `make check` and visually verify figure legibility, margin alignment, and font embedding.
