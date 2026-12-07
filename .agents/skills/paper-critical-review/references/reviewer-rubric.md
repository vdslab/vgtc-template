# IEEE VIS / PacificVis Reviewer Rubric & Common Rejection Triggers

Distilled from past IEEE VIS and IEEE PacificVis acceptance/rejection reviews and post-mortem manuscript audits.

---

## 1. High-Frequency Rejection & Major-Revision Triggers

| Category | Recurring Reviewer Criticism | Required Preventive Action |
| :--- | :--- | :--- |
| **Incomplete Metrics** | "The evaluation does not consistently report all metrics across all baselines (e.g., runtime or quality metric missing for baseline X)." | Compute and report **every** evaluation metric for **every** baseline (use `---` only for verified OOM/timeout failures, never silent omission). |
| **Scale & Visual Unfairness** | "Comparison looks unfair because baseline coordinates were not normalized / visual renderings differ in scale or style." | Apply uniform scale normalization / objective evaluation and identical rendering parameters (colors, stroke width, aspect framing) across methods. |
| **Incremental / Unclear Tech Spec** | "Conceptual novelty is clear, but technical specificity / formalization is under-specified and limits reproducibility." | Include formal problem definitions, equations, architecture diagrams, pseudocode, and exact hyperparameter defaults. |
| **Weak Dataset Generalization** | "Results rely heavily on a single synthetic generator or tiny inputs; justify selection and generalizability." | Combine controlled synthetic sweeps (isolating one factor) with standard authentic benchmarks and real-world case studies; state why each was chosen. |
| **Mixed / Uncontrolled Logs** | "Table mixes measurements from different versions, threads, or RNG consumption orders." | Enforce clean-commit (`dirty=false`), identical thread/seed/preprocessing controls, and provenance manifests via `scripts/`. |
| **Unclear User Study Design** | "Tasks, trial limits, and accuracy scoring definitions appear only after results, and participant background is vague." | Define participant experience quantitatively, state exact task rules/metrics **before** results, and statistically analyze time-vs-accuracy trade-offs. |
| **Hidden Trade-Offs / Overclaiming** | "Overall average hides poor small-input behavior or extreme preprocessing time; claims exceed evidence." | Report regime-stratified breakdowns, preprocessing shares, and memory limits transparently via analytical framing. |

---

## 2. Camera-Ready & Presentation Catches

Check every item below—each has been explicitly flagged by VIS / PacificVis reviewers:

- [ ] **Typography & Quotes**: Zero straight double quotes (`"..."`); use `` ``...'' `` or `\emph{...}`.
- [ ] **Em-Dashes**: Zero mid-sentence `---` parenthetical asides (`please remove the em dashes`).
- [ ] **Re-Citations**: Re-attach `\cite{...}` when re-mentioning an existing method by name in Method/Evaluation (`add references when mentioning existing approaches again`).
- [ ] **Setup Cross-References**: When referring to an earlier protocol (`identical setup`), name the exact section or setup (`Section~\ref{sec:eval-setup}`).
- [ ] **Symbol Clarity**: Every set/variable in equations (e.g., feasible set $\mathcal{F}$) is explicitly defined at first use.
- [ ] **Visual Figures**: Prefer vector graphics (PDF) for plots and diagrams; place figures and tables at top (`[tb]` / `[t]`); keep Teaser (`\teaser`) explicitly cited in prose; maintain sequential citation order (`Fig. 1` before `Fig. 2`).
- [ ] **Accessibility**: Every `\includegraphics` has descriptive `alt={...}`; avoid baking unreadable tiny text into flattened image collages; ensure clickable URLs/DOIs.
- [ ] **Double-Blind Hygiene**: In `[review]` mode, `\author` / `\affiliation` / `\shortauthor` / self-citations / GitHub URLs / acknowledgments reveal zero author identity.
