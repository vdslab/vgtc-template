# IEEE VIS & PacificVis Quantitative Writing Norms & Phrasebank

Synthesized from quantitative analysis of 207 IEEE PacificVis papers (Conference Full, TVCG Journal Track, VisNotes/Short, Workshop, Poster) across Algorithm/Technique, Visual Analytics System, and Empirical/User Study genres.

---

## 1. Track & Genre Length Budgets

| Track / Genre | Target Pages | Body Words (excl. Refs) | Abstract Words | Figures (Teaser Rate) | Tables | Intro Words | Rel. Work Words | Disc + Conc Words |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Conference Full** | 9 body + <= 2 refs | ~9,100 w | 130–190 w (<= 4 nums) | ~8–9 (62%) | ~1.8 | ~700 w | ~960 w | ~820 w |
| **TVCG Track** | 9 body + <= 2 refs | ~10,500 w | 130–190 w (<= 4 nums) | ~9 (79%) | ~1.3 | ~780 w | ~1,000 w | ~820 w |
| **VisNotes / Short** | <= 6 total | ~4,750 w | 130–175 w (<= 4 nums) | ~4–5 (47%) | ~1.7 | **~700 w** | ~630 w | ~570 w |
| **Poster** | <= 2 total | ~1,450 w | 100–140 w | ~2–3 (26%) | ~0.2 | ~310 w | — | ~130 w |
| *Algorithm / Tech* | Track-dependent | ~7,900 w (non-poster) | ~175 w | ~8.1 (51%) | ~2.2 | ~710 w | ~885 w | ~735 w |
| *VA System* | Track-dependent | ~8,700 w (non-poster) | ~185 w | ~7.1 (52%) | ~0.8 | ~745 w | ~910 w | ~760 w |
| *User Study / Empirical* | Track-dependent | ~8,350 w (non-poster) | ~180 w | ~6.2 (29%) | ~1.5 | ~720 w | ~940 w | ~790 w |

**Key Structural Takeaways**:
1. **Short papers preserve Introduction depth**: Even at 6 pages (`VisNotes`), accepted papers dedicate ~700 words to the Introduction narrative while trimming Related Work and secondary case studies.
2. **Teaser figures are integrated into prose**: > 80% of papers with a `\teaser` explicitly reference and analyze it in the Introduction and/or Evaluation.
3. **Abstracts avoid numeric dumping**: > 96% of accepted papers report `<= 4` headline numbers in the Abstract, prioritizing why prior methods fail and how the core mechanism resolves the bottleneck.
4. **Discussion is consolidated, not scattered**: Accepted papers place practical selection guidance and candid limitations in an explicit Discussion section/subsection rather than appending apologies to Results paragraphs.

---

## 2. Sentence Rhythm & Opener Targets

- **Mean sentence length**: **18–23 words** (Short papers/VisNotes average ~23.7 words by combining tight clauses rather than chaining short fragments).
- **Length tails**: Keep `<= 10`-word sentences below **10%** and `>= 35`-word sentences below **10%**.
- **Sentence opener diversity**: Keep bare-subject openers (`We...`, `The...`, `This...`, `Figure...`) around **70–75%**, and start **25–30%** of sentences with functional markers:
  - **Discourse markers (~12–14%)**: `However,`, `Specifically,`, `Consequently,`, `Therefore,`, `Moreover,`, `Furthermore,`, `In contrast,`, `Conversely,`, `First,`, `Second,`, `Finally,`.
  - **Framing / subordinate clauses (~15–18%)**: `To address/isolate...`, `Whereas...`, `Although...`, `Because...`, `By [verb]-ing...`, `Unlike...`, `While...`.

---

## 3. Five Core Rhetorical Templates

1. **Problem + Parallel/Design Bottleneck (`While ..., ...`)**:
   - `While [simple strategy] can potentially [benefit], [structural dependency] introduces [bottleneck], and resolving it via [naive remedy] incurs [overhead].`
2. **Purpose Clause + Design Action (`To ..., we ...`)**:
   - `To eliminate [specific bottleneck], we [decouple / partition / constrain / normalize] [component] into [structure].`
3. **Mechanism Clause + Measurable Effect (`By ...-ing ..., ...`)**:
   - `By retaining [state] in [fast resource / invariant structure], [Method] reduces [cost] by [factor/bound] while preserving [property].`
4. **Explicit Related-Work Contrast (`Unlike ..., which ..., our approach ...`)**:
   - `Unlike [prior approach]~\cite{...}, which [limitation/mechanism], our method [distinguishing design] without [undesired assumption].`
5. **Claim -> Evidence -> Mechanism Triad (Results Paragraphs)**:
   - `[Claim + Float Ref]: \Cref{fig:...} shows that [Method] improves [metric] across [regime].`
   - `[Evidence]: Specifically, across [N instances], [Method] achieves [headline metric and dispersion], outperforming [baseline]~\cite{...}.`
   - `[Mechanism / Boundary]: On [extreme regime], however, [behavior occurs] because [algorithmic or hardware cause].`

---

## 4. Genre-Specific Writing Expectations

- **Algorithm / Technique**: State formal complexity (`time` and `space`), justify hyperparameters, evaluate against external published baselines across all shared metrics, provide a real-world application case study, and include practical parameter/regime guidance in Discussion.
- **Visual Analytics System**: Ground design requirements in domain workflow gaps, formalize architecture and component orchestration cleanly (never hand-wave mechanisms), justify visual encodings, and organize expert/user evaluations around reproducible tasks.
- **User Study / Empirical**: Quantify participant background (visualization/domain experience), define tasks, trial constraints, and scoring metrics **before** presenting results, motivate non-obvious visual encodings explicitly, and discuss speed-vs-accuracy trade-offs with statistical tests.
