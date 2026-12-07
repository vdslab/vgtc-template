# Semantic Naming & Reproducible `scripts/` Rules

All figures, tables, scripts, and data artifacts in this repository MUST follow semantic, number-free naming and reproducible `scripts/` conventions.

---

## 1. Semantic, Number-Free Naming (Mandatory)

Never embed positional paper numbers (`fig1`, `fig3`, `fig02_atomic`, `chap4`, `tab2`, `sec3`, `eq1`, `alg1`) in filenames, script names, or LaTeX `\label{...}` keys. Figures, tables, and sections frequently move during revision; names must remain self-explanatory on their own.

| Artifact | Forbidden (Numbered) | Required (Semantic, Number-Free) |
| :--- | :--- | :--- |
| **Figure asset** | `figs/fig3.pdf`, `figs/fig01_atomic.png`, `figs/chap4-compare.png` | `figs/runtime-scaling.pdf`, `figs/atomic-lock-timeline.pdf`, `figs/torus-layout-comparison.png` |
| **Table fragment** | `tables/table1.tex`, `tables/tab2_speed.tex` | `tables/benchmark-quality-summary.tex`, `tables/large-graph-scalability.tex` |
| **Script** | `scripts/gen_fig2.py`, `scripts/make_table1.py` | `scripts/plot_runtime_scaling.py`, `scripts/generate_benchmark_tables.py` |
| **Figure label** | `\label{fig:fig1}`, `\label{fig:1a}` | `\label{fig:teaser-overview}`, `\label{fig:runtime-scaling}` |
| **Table label** | `\label{tab:tab2}` | `\label{tab:benchmark-summary}`, `\label{tab:ablation-results}` |
| **Section label** | `\label{sec:sec3}`, `\label{sec:2.1}` | `\label{sec:method-scheduling}`, `\label{sec:eval-scalability}` |
| **Equation / Alg label** | `\label{eq:1}`, `\label{alg:alg2}` | `\label{eq:stress-objective}`, `\label{alg:two-hop-sampling}` |

---

## 2. Reproducible `scripts/` Architecture

1. **Single Location for Data & Figure Scripts**:
   - Place **all** scripts for fetching/syncing experimental data, validating logs, computing statistical summaries, emitting LaTeX tables (`tables/`), and plotting figures (`figs/`) inside `scripts/`.
   - Do not scatter ad-hoc plotting scripts at the repository root or inside `figs/`.
2. **CLI Design & Portability**:
   - Write standalone, single-purpose scripts in `snake_case` (`scripts/fetch_*.py`, `scripts/validate_*.py`, `scripts/generate_*_table.py`, `scripts/plot_*.py`).
   - Accept input/output paths and options via `argparse` with sensible repo-relative defaults; never hardcode machine-specific absolute paths (`/Users/...`, `/home/...`).
   - Fix deterministic random seeds where sampling or layout generation is involved.
3. **Provenance & Data Integrity**:
   - Record upstream experiment provenance (source repo URL/path, commit SHA, `dirty=false` verification, random seeds, hardware specs, effective hyperparameters, and SHA-256 checksums of derived inputs/outputs) in a machine-readable manifest (e.g., `data/provenance.json`).
   - **Reject `dirty=true` or preliminary runs** for paper figures and tables.
   - Keep multi-gigabyte raw experiment logs out of the paper repository; use `scripts/fetch_*.py` to import validated, compact CSV/JSON summaries into `data/`.
4. **Generated Tables & Publication Figures**:
   - Generate LaTeX table fragments programmatically into `tables/*.tex` using `booktabs` formatting and `\input{tables/<semantic-name>}` inside `document.tex`. **Never** hand-edit numbers inside generated `.tex` tables; update the script or validated input data and regenerate.
   - Encode missing runs, OOMs, or timeouts explicitly as empty cells in CSV and `---` in LaTeX tables — never coerce failures to `0`.
   - Prefer **vector PDF** for charts, line plots, boxplots, and architectural diagrams; use high-DPI (300+ DPI) PNG/PDF only for dense scatter/graph renderings where vector files become unwieldy.
   - Design figures to match VGTC column widths (`3.33~in` single-column, `7.0~in` double-column), use readable font sizes (`7--10~pt` at print scale), employ colorblind-safe palettes that remain legible in grayscale printing, and keep axes/scales consistent across side-by-side method comparisons.
