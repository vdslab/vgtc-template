---
name: vgtc-build-and-check
description: >-
  Standardized workflow to lint, compile, inspect PDF metadata/fonts/layout, and
  keep `document.pdf` synchronized in this IEEE VGTC repository using local
  TeX Live or Docker (`texlive/texlive:latest`). Use this skill whenever
  building the paper or running final pre-submission checks.
---

# VGTC Build & Verification Skill

Use this skill after modifying `document.tex`, `reference.bib`, `figs/`, or `tables/` to ensure clean compilation, zero formatting regressions, and an up-to-date `document.pdf`.

---

## 1. Automated Lint & Strict Build

Run from the repository root:

1. **Manuscript Lint**:
   ```sh
   make lint
   ```
   This executes `python3 .agents/skills/vis-paper-writing/scripts/check_manuscript.py document.tex` to check one-sentence-per-line formatting, number-free semantic naming, banned AI clichés, cross-reference hygiene, float ordering, `alt={...}` presence, and sentence rhythm diagnostics.

2. **Clean Strict Build**:
   ```sh
   make check
   ```
   This runs `make lint` followed by `latexmk -pdf -gg -Werror document.tex` (automatically using local `latexmk` if available, or `docker run ... texlive/texlive:latest` otherwise; force Docker anytime with `USE_DOCKER=1 make check`). Fix every LaTeX error, BibTeX warning, or undefined reference/citation until `make check` exits `0`.

3. **Keep `document.pdf` Tracked & Clean Auxiliary Files**:
   ```sh
   make clean
   ```
   This removes intermediate build artifacts (`*.aux`, `*.log`, `*.fls`, `*.fdb_latexmk`, etc.) while keeping the freshly compiled `document.pdf` ready to commit to Git.

---

## 2. Build Log & PDF Compliance Inspection

Before final submission (or whenever changing layout, figures, or `[review]` mode), inspect the compiled PDF thoroughly:

1. **Inspect TeX Log Warnings** (before running `make clean`, or during a build):
   - Check `document.log` and `document.blg` for `Overfull \hbox`, `Underfull \vbox`, `LaTeX Warning: Float too large`, or BibTeX missing-field warnings.

2. **Verify Page Count, Paper Size, & Metadata (`pdfinfo`)**:
   - Run `pdfinfo document.pdf` (locally or inside a container with `poppler-utils`):
     - **Page limit**: Conference Full (`<= 9` pages body + `<= 2` pages references), VisNotes / Short Paper (`<= 6` pages total), Poster (`<= 2` pages total).
     - **Page size**: US Letter (`612 x 792 pts` / `8.5 x 11 in`).
     - **Anonymization (`[review]` mode)**: Confirm `Author:` reports `anonymous authors` (populated automatically via `\shortauthor` in `vgtc.cls [2026/07/17]`) and `Title` / `Keywords` reveal no identifying tags.

3. **Verify Embedded Fonts (`pdffonts`)**:
   - Run `pdffonts document.pdf` and confirm **every font** (including fonts embedded inside figure PDFs) shows `emb = yes` and zero Type 3 bitmap fonts.

4. **Visual Layout Inspection**:
   - Render pages to images (`pdftoppm -png -r 150 document.pdf /tmp/page` or inspect directly in a PDF viewer) to check:
     - Top alignment of figures/tables and balanced columns on the final page.
     - Legibility of figure labels, legends, and tables at 100% print scale.
     - Clean wrapping of dataset identifiers and URLs without column margin overflows.
