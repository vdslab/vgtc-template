---
name: vis-paper-writing
description: >-
  Comprehensive academic writing, rhetorical structuring, and VGTC LaTeX
  authoring guidelines for IEEE VIS and IEEE PacificVis manuscripts across
  Algorithm, Visual Analytics System, and User Study tracks. Activate this skill
  when expanding `OUTLINE.md` into `document.tex` or drafting, revising, or
  polishing prose, captions, tables, and equations.
---

# IEEE VIS & PacificVis Manuscript Writing Skill

Use this skill whenever expanding an approved `OUTLINE.md` into [document.tex](../../../document.tex) or revising any manuscript section, caption, equation, or table.

Follow [scientific-writing.md](../../rules/scientific-writing.md), [latex-and-vgtc.md](../../rules/latex-and-vgtc.md), and [naming-and-scripts.md](../../rules/naming-and-scripts.md) throughout. Quantitative corpus targets and reusable templates are stored in [corpus-norms.md](./references/corpus-norms.md) and [latex-patterns.md](./references/latex-patterns.md).

---

## 1. End-to-End Authoring Workflow

### Step 1: Map `OUTLINE.md` & Verify Primary Evidence
1. If `OUTLINE.md` exists, expand **strictly one English LaTeX paragraph per approved topic sentence** inside `document.tex`. Preserve the approved logical flow and contribution boundaries.
2. Before writing any technical claim or number, verify code behavior, complexity bounds, dataset statistics (`|V|`, `|E|`), and derived tables/provenance in `data/` and `scripts/` (never cite `dirty=true` or pilot measurements).

### Step 2: Apply Section-by-Section Rhetorical Structure
Structure every section according to IEEE VIS / PacificVis conventions (see [corpus-norms.md](./references/corpus-norms.md) for word budgets and phrasebank patterns):
1. **Teaser (`\teaser`)**: Follow the 4-move caption pattern (Overview & Context -> Visual Encoding -> Contrastive Highlight -> Optional Section Pointer). Always reference `\Cref{fig:...}` in the Introduction and/or Evaluation.
2. **Abstract (130–190 words)**: Follow the 5-move arc (Context -> Bottleneck -> Core Mechanism -> Scope & **<= 4 headline numbers** -> Takeaway). Keep internal tuning steps and multi-condition numeric dumps out of the abstract.
3. **Introduction (~650–750 words, even in 6-page VisNotes)**: Follow 6 paragraphs: (1) Domain Context ending constructively, (2) Technical Bottleneck, (3) Core Insight & Proposed Approach, (4) Operationalization & Evaluation Preview referencing Teaser, (5) Bulleted Contributions (`\begin{itemize}`, <= 3 falsifiable points), and (6) Brief Paper Organization roadmap.
4. **Related Work**: Open with a 1–2 sentence umbrella framing the 2–3 themes, organize by conceptual theme rather than chronology, and end **every** subsection with an explicit contrastive positioning paragraph (`Unlike prior work that..., our method...`).
5. **Preliminaries & Method / System Architecture**:
   - Open with a 2–3 sentence roadmap naming subsections and dependencies.
   - Present intuition before dense notation; define every symbol at or before first use; break multi-stage algorithms into `\begin{enumerate}` steps paired with an `algorithm` or architecture diagram; derive time/space complexity and explicit design trade-offs.
   - For **VA Systems**, formalize architecture, tool orchestration, and visual encoding decisions concretely rather than relying on conceptual prose alone.
6. **Evaluation**:
   - State evaluation questions/hypotheses up front, followed by hardware, software, baselines, datasets, seeds, and controls.
   - For **User Studies**, define participant background quantitatively and specify exact tasks, trial limits, and operational metric definitions **before** reporting results.
   - Ensure **all metrics are reported across every baseline** (never leave silent missing baseline cells).
   - Write quantitative paragraphs using the **Claim (Topic Sentence + Float Ref) -> Quantitative Evidence -> Mechanistic Interpretation** triad; report regime-stratified breakdowns whenever overall averages hide small- vs. large-scale differences.
   - Include a qualitative visual comparison or real-world application analysis explaining both strengths and challenging outliers.
7. **Discussion, Limitations, and Conclusion**:
   - Consolidate practical guidance (when to choose each method/parameter), analytical trade-offs, and candid limitations in Discussion rather than scattering apologetic disclaimers at paragraph ends.
   - Keep Conclusion to two crisp paragraphs: high-level synthesis (without re-dumping tabular numbers) and 2–3 concrete future research directions directly addressing identified limitations.

### Step 3: Tune Prose Rhythm & Scientific Honesty
- Aim for a mean sentence length of **18–23 words** (`<= 10%` very short `<= 10`-word sentences; `<= 10%` long `>= 35`-word sentences).
- Open **25–30%** of sentences with functional transitions or framing clauses (`To isolate...`, `Whereas...`, `However,`, `Specifically,`, `Consequently,`, `By retaining...`) instead of chaining bare-subject sentences (`We...`, `The...`, `This...`).
- Eliminate all banned AI clichés, mid-sentence em-dash (`---`) asides, straight ASCII quotes (`"..."`), and bare `This` openers lacking a summary noun.

### Step 4: Enforce VGTC LaTeX & One-Sentence-Per-Line Formatting
Format every prose sentence in `document.tex` and multi-sentence `\caption{...}` blocks **one sentence per line**, apply `\Cref`/`\cref` and `~` ties consistently, punctuate displayed equations (`Equation Sandwiching`), and verify semantic number-free labels (`\label{fig:runtime-scaling}`, never `\label{fig:fig3}`). See [latex-patterns.md](./references/latex-patterns.md).

### Step 5: Run the Automated Manuscript Checker
After any edit to `document.tex`, run:
```sh
make lint
```
(which runs `python3 .agents/skills/vis-paper-writing/scripts/check_manuscript.py document.tex`). Fix all reported errors and review rhythm diagnostics before running `make check`.
