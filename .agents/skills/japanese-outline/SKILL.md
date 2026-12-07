---
name: japanese-outline
description: >-
  Guides creation and iterative refinement of a concise Japanese paper skeleton
  (`OUTLINE.md`) containing strictly the title, abstract, section headings, and
  single-sentence topic sentences per paragraph. Use this skill when starting,
  restructuring, or reviewing a paper outline before drafting English LaTeX prose.
---

# Japanese `OUTLINE.md` Authoring Skill

This skill defines the workflow for creating and verifying `OUTLINE.md` in **Japanese** before expanding the manuscript into English inside `document.tex`.

---

## 1. Strict Content Boundary (What Goes In vs. Stays Out)

`OUTLINE.md` is a **pure structural skeleton**, not a prose draft or bullet-point scratchpad. It MUST contain ONLY:

1. **Title**: Japanese working title (and optional English working title).
2. **Abstract**: Concise Japanese abstract following the 5-move structure (Context -> Bottleneck -> Proposed Approach -> Evaluation & <= 4 Headline Results -> Takeaway), free of exaggeration and hype.
3. **Section & Subsection Headings**: Tailored to the target track and paper genre.
4. **Topic Sentences ONLY**: Exactly **one crisp, falsifiable Japanese sentence per planned paragraph** stating that paragraph's single core claim or purpose.

### Strictly Forbidden in `OUTLINE.md`
- Multi-sentence paragraph drafts or full explanatory prose.
- Sub-bullet note dumps (e.g., `#### 内容`, `- ...` lists of experimental details, or brain-dump memos beneath topic sentences).
- Displayed equations, LaTeX code, or pasted raw CSV tables.

*(Optional)* You may append a compact semantic float tag at the end of a topic sentence—such as `[Fig: pipeline-overview]` or `[Tab: benchmark-summary]`—strictly using semantic, number-free names to plan figure and table placement.

---

## 2. Workflow

### Step 1: Lock Track, Genre, and Core Claims
Before writing `OUTLINE.md`, confirm with the user (or verified experiment plans):
- **Target track & page budget**:
  - **Conference Full Paper** (IEEE PacificVis Conf / IEEE VIS): 9 pages main text + up to 2 pages references (`~35--45` topic sentences).
  - **VisNotes / Short Paper**: 6 pages including references (`~20--26` topic sentences).
  - **Poster**: 2 pages including references (`~6--10` topic sentences).
- **Paper genre**: Algorithm/Technique, Visual Analytics System, or User Study / Empirical Evaluation.
- **Core Thesis & Contributions**: Maximum 3 falsifiable contributions backed by real code, math, or measurements.

### Step 2: Draft `OUTLINE.md` Using the Standard Schema
Follow the genre-appropriate section template in [outline-template.md](./references/outline-template.md). Keep every topic sentence self-contained, concrete, and aligned with [scientific-writing.md](../../rules/scientific-writing.md):
- State claims at the exact scope supported by evidence (no universal superiority claims or unverified extrapolations).
- Include explicit topic sentences for **trade-offs, negative results/overhead, and consolidated limitations** in Discussion rather than hiding them.
- Keep Introduction proportions strong even for short papers (e.g., 5–6 paragraphs covering Context -> Challenge -> Core Insight -> Operationalization/Validation -> Contributions -> Organization).

### Step 3: Execute the 4-Point Skeleton Audit
Before presenting `OUTLINE.md` to the user, verify all four checks:
1. **Topic-Sentence Continuity Test**: Read ONLY the topic sentences top-to-bottom. Does the argument flow logically from motivation to bottleneck, method, validation, and takeaway with zero missing links or undefined concepts?
2. **Contribution-to-Evaluation Traceability**: Does every claimed contribution in the Introduction map to at least one dedicated Method topic sentence and at least one Evaluation topic sentence?
3. **Strict Schema Compliance**: Are there zero multi-sentence paragraph slots, zero `内容` bullet lists, zero equations, and zero positional numbers (`fig3`, `tab2`) in float tags?
4. **Scientific Honesty Check**: Does the Abstract avoid metric dumping (<= 4 headline numbers) and AI hype, and does Discussion cover limitations and practical regime guidance?

### Step 4: Iterate Before LaTeX Drafting
Present `OUTLINE.md` to the user and refine until approved. Once approved, hand off to the [vis-paper-writing](../vis-paper-writing/SKILL.md) skill, mapping **one approved topic sentence to one English paragraph** in `document.tex`.
