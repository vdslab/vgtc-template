---
name: paper-critical-review
description: >-
  Performs a rigorous mock-PC-reviewer audit of an IEEE VIS or IEEE PacificVis
  manuscript draft across factual parity, experimental rigor, claim scope,
  presentation, accessibility, and anonymization. Use this skill before
  submission or during revision to identify and prioritize acceptance blockers.
---

# Critical Paper Review & Reviewer-Defense Skill

Use this skill to audit a draft manuscript (`document.tex`, `reference.bib`, `figs/`, `tables/`, `scripts/`, and linked experiment data) from the perspective of a senior IEEE VIS / IEEE PacificVis Program Committee reviewer.

Review the genre-specific checklist in [reviewer-rubric.md](./references/reviewer-rubric.md) during the audit.

---

## 1. Five-Axis Audit Procedure

### Axis 1: Code-to-Prose & Log-to-Table Fact Parity
1. Cross-check every algorithmic detail, kernel/shader mechanism, hyperparameter (`T`, `W`, `p`, learning rate, stopping criterion), complexity bound, and dataset size (`|V|`, `|E|`) in `document.tex` against actual implementation code and `data/provenance.json` / raw logs.
2. Verify that **zero** `dirty=true` or preliminary pilot measurements appear in the manuscript, and that no table mixes measurements from different code versions or unmatched RNG seeds without explicit controlled isolation.
3. Verify that all numbers in prose, captions, tables, and figure annotations match generated outputs with consistent rounding and zero hand-edited discrepancies.

### Axis 2: Experimental Rigor & Baseline Fairness
Inspect controls and metrics appropriate to the paper's genre:
- **Algorithm / Technique**:
  - Are established external baselines included alongside internal ablations?
  - Do all compared methods share identical input preprocessing, random seeds, hardware, and thread limits?
  - Are **all evaluation metrics reported consistently across every baseline** (zero omitted baseline cells, e.g., never omit runtime or stress for one baseline)?
  - Are scale-sensitive metrics (e.g., Stress) normalized consistently, and are side-by-side layout comparisons rendered with matched aspect/color/projection conventions?
  - When overall geometric means mask opposite small- vs. large-input regimes, are stratified regime metrics reported explicitly?
- **Visual Analytics System**:
  - Does the method provide concrete technical formalization and architecture specificity rather than purely conceptual framing?
  - Are interactions, workflows, and expert feedback evaluated systematically rather than via ad-hoc screenshots?
- **User Study / Empirical**:
  - Are experimental tasks, trial limits, and operational metric definitions (e.g., exact accuracy scoring) specified **before** results?
  - Is participant visualization/domain background quantified clearly?
  - Are non-obvious design choices motivated explicitly, and are speed-vs-accuracy trade-offs analyzed with proper statistical tests?

### Axis 3: Scientific Honesty, Conciseness & Anti-AI Prose
1. Run `python3 .agents/skills/vis-paper-writing/scripts/check_manuscript.py document.tex` and inspect every finding.
2. Flag overclaims (e.g., asserting universal superiority, claiming exact algebraic equivalence for a constant relaxation, or generalizing from a single topology/device).
3. Flag missing explanations of overhead (preprocessing time, initialization floor, memory limits) and scattered self-negating disclaimers at paragraph ends.
4. Flag repetitive numeric dumps across Abstract/Introduction/Conclusion, AI buzzwords, mid-sentence em-dashes (`---`), and unsupported causal extrapolations.

### Axis 4: Presentation, Accessibility, Copyright & Desk-Reject Prevention
1. **Strict Page Limit & Template**: Verify exact page cap (Conf Full 9+2p, VisNotes 6p, Poster 2p), unmodified `vgtc.cls` / `abbrv-doi*.bst`, and clean `latexmk -Werror` build.
2. **Visual & Float Hygiene**: Confirm vector PDF figures where appropriate, readable font sizes (>= 7–10pt at print width), grayscale/colorblind legibility, top `[tb]` float placement, sequential citation order, zero orphan floats (including `\teaser`), and zero duplicate `\label{...}`.
3. **Citations & Notation**: Confirm every symbol is defined at first use, prior methods are re-cited when re-mentioned in later sections, same-surname authors are disambiguated (`Y.~Wang` vs. `Z.~Wang`), and `reference.bib` has complete titles, venues, years, and DOIs.
4. **Anonymization & Accessibility**: Check `[review]` mode anonymization (author names, affiliations, `\shortauthor`, self-citations, repo/demo URLs, acknowledgments, PDF metadata) and verify descriptive `alt={...}` on every `\includegraphics`.
5. **Prior-Work & AI Disclosure**: Confirm no verbatim text/figure reuse from copyrighted prior publications and proper AI usage disclosure where required.

---

## 2. Output Format: Actionable Triage Report

Report all findings grouped strictly by severity with exact file/line references and concrete replacement proposals:

1. **P0 — Fact Mismatches & Desk-Reject Blockers**: Code/log inaccuracies, omitted baseline metrics, page-limit overflows, broken anonymization, duplicate labels, build errors.
2. **P1 — Reviewer-Defense Improvements (No Re-Experiment Required)**: Regime stratification, missing task/metric definitions, mechanism explanations, consolidated Limitations, analytical framing, orphan/out-of-order floats.
3. **P2 — Typography, Citations & Polish**: One-sentence-per-line formatting, straight quotes, em-dashes, missing `~`, re-citations, author disambiguation, BibTeX completeness, `alt={...}`.
4. **F — Out-of-Scope Limitations / Future Work Framing**: Gaps requiring new experiments or engineering beyond the current deadline, paired with honest, defensive positioning text for `Discussion and Limitations` and `Conclusion`.
