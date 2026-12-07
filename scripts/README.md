# Scripts Directory

Place all Python or shell scripts for experimental data acquisition, validation, statistical aggregation, LaTeX table generation, and figure plotting here.

## Conventions

- **Semantic, number-free naming**: Use descriptive `snake_case` filenames reflecting what the script does, never paper figure or table numbers (for example, `fetch_benchmark_results.py`, `plot_runtime_scaling.py`, `generate_quality_table.py`; never `gen_fig2.py` or `make_tab3.py`).
- **Single-purpose CLI design**: Parse paths and options with `argparse`. Avoid hardcoded machine-specific absolute paths (`/Users/...`, `/home/...`).
- **Provenance and data integrity**: Record upstream repository commit SHAs, `dirty=false` status, random seeds, hardware details, and input SHA-256 checksums in a manifest (such as `data/provenance.json`). Never fabricate, alter, or silently drop failed runs (report OOM or timeouts as `—` in LaTeX tables and empty cells in CSV).
- **Generated outputs**: Write figures into `figs/` (prefer vector PDF for plots/diagrams; 300+ DPI PNG/PDF for dense layouts) and generated `.tex` table fragments into `tables/`. Never hand-edit generated `.tex` tables; update the script and regenerate.

See [reproducible-figures-and-data](../.agents/skills/reproducible-figures-and-data/SKILL.md) and [naming-and-scripts.md](../.agents/rules/naming-and-scripts.md) for complete guidelines.
