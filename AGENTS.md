# AGENTS.md — VGTC Manuscript Repository Guide

Canonical operational instructions for AI coding agents (**Antigravity**, **Codex**, **Claude Code**) working in this IEEE VGTC paper repository.

---

## 1. Repository Scope & Layout

- **Template Provenance (Conference Default)**: Synced from official [ieeevgtc/vgtc_conference_latex](https://github.com/ieeevgtc/vgtc_conference_latex) (`vgtc.cls [2026/07/17]`) for IEEE VGTC-sponsored conferences (IEEE VIS Short Papers/Posters, IEEE PacificVis Conference Track/VisNotes/Posters, IEEE VR).
- **Bundled TVCG Journal Track Template ([tvcg/](tvcg/))**: Official [ieeevgtc/tvcg-journal-latex](https://github.com/ieeevgtc/tvcg-journal-latex) files (`vgtc.cls`, `diamondrule.pdf`, `abbrv-doi*.bst`, and `template.tex`) are bundled under [tvcg/](tvcg/) for **IEEE TVCG** or **IEEE VIS / PacificVis Journal Track** submissions. To switch: run `cp tvcg/vgtc.cls tvcg/diamondrule.pdf tvcg/abbrv-doi*.bst .`, adapt [document.tex](document.tex) to `\documentclass[journal]{vgtc}` (or `[review,journal]`), `\authororcid`, and `\authorfooter` following [tvcg/template.tex](tvcg/template.tex), remove conference-only `\vgtcinsertpkg` and `\shortauthor` (TVCG `vgtc.cls` raises `\ClassError` on `\vgtcinsertpkg`), and ensure `{./}` is in `\graphicspath` or `diamondrule.pdf` stays at root.
- **Single-File Manuscript**: Write the entire paper inside [document.tex](document.tex) with citations in [reference.bib](reference.bib). Do **not** split the manuscript into per-section `.tex` files unless explicitly requested.
- **Immutable Template Files**: Keep [vgtc.cls](vgtc.cls), [tvcg/vgtc.cls](tvcg/vgtc.cls), [tvcg/diamondrule.pdf](tvcg/diamondrule.pdf), and all `abbrv-doi*.bst` files unmodified.
- **Compiled PDF Tracking**: Keep [document.pdf](document.pdf) up to date in Git; run `make check` (or `make pdf`) after manuscript edits so [document.pdf](document.pdf) always matches [document.tex](document.tex).
- **Build & Verification Commands (Single Docker Environment)**:
  - `Makefile` standardizes on a single Docker build environment (`texlive/texlive:latest`) with no local TeX fallback.
  - `make lint` — Run Python 3 manuscript hygiene, naming, and style checks.
  - `make pdf` — Compile [document.pdf](document.pdf) inside `texlive/texlive:latest`.
  - `make check` — Run `make lint` followed by a clean strict build (`latexmk -pdf -gg -Werror`) inside `texlive/texlive:latest`.
  - `make clean` — Remove intermediate LaTeX auxiliary files while keeping [document.pdf](document.pdf).

---

## 2. Core Mandatory Directives

1. **Language Policy**:
   - Write all agent instructions, rules, and skills (`AGENTS.md`, `CLAUDE.md`, `.agents/**`, `scripts/README.md`) in **English**.
   - Keep human-facing repository onboarding ([README.md](README.md)) in **Japanese**.
   - Write manuscript prose in [document.tex](document.tex) in **English** (Japanese notes in `%` comments are allowed; Japanese body drafting requires uncommenting `bxcjkjatype`).
   - Write `OUTLINE.md` in **Japanese**, strictly restricted to title, abstract, section headings, and single-sentence topic sentences per paragraph (see [japanese-outline](.agents/skills/japanese-outline/SKILL.md)).
2. **Scientific Honesty & Anti-Redundancy**:
   - Never fabricate research claims, experimental results, authors, affiliations, or citations; leave undecided fields empty or commented out.
   - Align every claim strictly with measured evidence or proved theory, verify code-to-prose and log-to-table parity, and reject `dirty=true` or preliminary pilot numbers.
   - Eliminate AI clichés, hype, mid-sentence em-dash (`---`) parentheticals, redundant repetition of raw numbers across sections, and internal experiment version/method tags (`v3`, `v5.5`, `budget-lpt`).
   - Frame overhead, trade-offs, and limitations candidly via operating regimes and mechanisms, consolidating limitations in Discussion rather than scattering apologetic paragraph endings.
3. **LaTeX & VGTC Formatting**:
   - Format all English prose and multi-sentence captions as **one sentence per line** (`1行1文`), using blank lines only to separate paragraphs.
   - Use Title Case for the paper title and section headings.
   - Use `\Cref{...}` (sentence-initial) and `\cref{...}`, `Section~\ref{...}`, `Eq.~\eqref{...}`, `Algorithm~\ref{...}`, `Table~\ref{...}` (never `\autoref{...}` on subsections, never bare `\eqref{...}`).
   - Place non-breaking spaces `~` before `\cite{...}`, `\ref{...}`, `\eqref{...}`, and between numbers and units (`24~GiB`, `4.48~s`).
   - Use LaTeX quotes `` ``...'' `` or `\emph{...}` (never straight ASCII quotes `"..."`), `booktabs` tables without vertical rules (never deprecated `tabu`), `[tb]` float placement, sequential float citations, zero orphan floats, zero duplicate `\label{...}`, `alt={...}` on every `\includegraphics`, and `\shortauthor{...}` for PDF metadata (anonymized automatically in `[review]` mode).
4. **Semantic, Number-Free Naming**:
   - Never embed paper-position numbers (`fig1`, `fig3`, `fig02_atomic`, `chap4`, `tab2`, `sec3`, `eq1`, `gen_fig2.py`) in filenames, scripts, or `\label{...}`. Every identifier must remain meaningful if figures or sections move.
5. **Reproducible `scripts/` Workflow**:
   - Place all scripts for experimental data acquisition/syncing, validation, aggregation, LaTeX table generation, and figure plotting in [scripts/](scripts/README.md) with recorded provenance. Never hand-edit generated `.tex` table numbers.
6. **Git & Copyright Discipline**:
   - Never copy prose or figures verbatim from prior IEEE-copyrighted publications when extending work; never commit third-party PDFs; disclose generative AI assistance per venue rules.
   - Do not run `git push` or create PRs unless explicitly asked by the user.

---

## 3. Detailed Rules & Skills Index

### Workspace Rules (`.agents/rules/`)
- [scientific-writing.md](.agents/rules/scientific-writing.md): Scope-to-evidence alignment, provenance parity, analytical framing of trade-offs/limitations, anti-AI prose guards, conciseness, and copyright/AI disclosure ethics.
- [latex-and-vgtc.md](.agents/rules/latex-and-vgtc.md): Single-file `document.tex` workflow, one-sentence-per-line rule, cross-references, citations, math punctuation, `booktabs` tables, float hygiene, PDF accessibility (`alt={...}`), and double-blind anonymization.
- [naming-and-scripts.md](.agents/rules/naming-and-scripts.md): Semantic number-free naming table, `scripts/` responsibilities, provenance manifest requirements, missing/OOM reporting, and publication figure standards.

### Modular Skills (`.agents/skills/`)
- [japanese-outline](.agents/skills/japanese-outline/SKILL.md): Activate when creating or refining a Japanese `OUTLINE.md` containing strictly title, abstract, section headings, and one-sentence topic sentences per paragraph.
- [vis-paper-writing](.agents/skills/vis-paper-writing/SKILL.md): Activate when expanding `OUTLINE.md` into [document.tex](document.tex) or drafting/revising IEEE VIS / PacificVis prose, captions, equations, and tables; includes the Python linter [check_manuscript.py](.agents/skills/vis-paper-writing/scripts/check_manuscript.py).
- [paper-critical-review](.agents/skills/paper-critical-review/SKILL.md): Activate for pre-submission mock-PC-reviewer audits across Algorithm/Technique, Visual Analytics System, and User Study tracks (fact parity, baseline completeness, claim scope, desk-reject checks).
- [reproducible-figures-and-data](.agents/skills/reproducible-figures-and-data/SKILL.md): Activate when writing scripts in `scripts/` to fetch experiment data, validate/aggregate runs, generate `booktabs` `.tex` tables, or plot publication-grade vector figures.
- [vgtc-build-and-check](.agents/skills/vgtc-build-and-check/SKILL.md): Activate when building [document.pdf](document.pdf) via Docker (`texlive/texlive:latest`), inspecting PDF metadata/fonts/rendered pages, or preparing final submission checks.

### Supporting Guides
- [scripts/README.md](scripts/README.md): Conventions and provenance standards for all scripts inside `scripts/`.
