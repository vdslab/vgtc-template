# VGTC Conference-Style LaTeX Template

Template repository for papers submitted to IEEE VGTC-sponsored conferences (IEEE VIS Short Papers and Posters, IEEE PacificVis Conference Track, VisNotes, and Posters, IEEE VR, etc.), synced with the official [ieeevgtc/vgtc_conference_latex](https://github.com/ieeevgtc/vgtc_conference_latex) release (`vgtc.cls [2026/07/17]`) and equipped with multi-agent authoring guidelines and verification scripts.

> For **IEEE TVCG / IEEE VIS Journal Track** submissions, switch to the official [ieeevgtc/tvcg-journal-latex](https://github.com/ieeevgtc/tvcg-journal-latex) template rather than adding `[journal]` to the conference class.

## Repository Layout

- `document.tex`: Single-file LaTeX manuscript entry point (keep all manuscript prose in this file without splitting sections).
- `document.pdf`: Latest compiled manuscript PDF (tracked in Git and rebuilt whenever `document.tex` or `reference.bib` changes).
- `reference.bib`: BibTeX bibliography database.
- `vgtc.cls` and `abbrv-doi*.bst`: Unmodified official VGTC class and bibliography style files.
- `bxcjkjatype.sty`: Optional package for Japanese drafting comments or drafts.
- `figs/`: Manuscript figure assets (use descriptive, number-free filenames).
- `scripts/`: Reproducible scripts for experimental data acquisition, validation, table generation, and figure plotting.
- `AGENTS.md` / `CLAUDE.md` / `.agents/`: English instructions, rules, and modular skills for Antigravity, Codex, and Claude Code.

## Building and Checking

`Makefile` automatically uses local `latexmk` when installed, or falls back to Docker (`texlive/texlive:latest`) when local TeX is unavailable:

```sh
make pdf          # Compile document.pdf
make watch        # Recompile automatically on file changes
make lint         # Run manuscript hygiene and style checks (Python 3)
make check        # Run lint + clean strict build (latexmk -pdf -gg -Werror)
make clean        # Remove auxiliary build files (keeps document.pdf)
make distclean    # Remove auxiliary files and compiled document.pdf
```

Force Docker execution explicitly anytime with:

```sh
USE_DOCKER=1 make check
```

## AI Agent Workflow

See [AGENTS.md](AGENTS.md) for canonical repository rules, the Japanese `OUTLINE.md` workflow (`japanese-outline` skill), VIS/PacificVis manuscript writing standards (`vis-paper-writing` skill), mock-reviewer auditing (`paper-critical-review` skill), reproducible `scripts/` conventions (`reproducible-figures-and-data` skill), and PDF checks (`vgtc-build-and-check` skill).
