# Scientific Integrity, Conciseness, and Anti-AI Prose Rules

Every manuscript authored in this repository must meet the scientific rigor expected by IEEE VIS and IEEE PacificVis reviewers.

---

## 1. Strict Scope-to-Evidence Alignment

1. **Match Claim Strength to Evidence**:
   - State every claim at the exact scope established by your proofs or measurements. Never generalize from a single dataset topology (e.g., web graphs alone), synthetic generator, or single hardware platform without explicit evidence.
   - Distinguish clearly in verb choice between:
     - **Measured empirical fact**: `achieves a 2.3x geometric mean speedup for N >= 1,000`, `reduces median error by 18%`.
     - **Theoretical / analytical guarantee**: `reduces space complexity from O(N^2) to O(N)`, `guarantees vertex-disjoint writes within each step`.
     - **Mechanistic hypothesis**: `This divergence is likely attributable to...`, `This trend suggests that...`.
   - Never call a global or heuristic relaxation "algebraically equivalent" to per-instance exact optimization; state the exact theoretical reduction first, then describe the relaxation explicitly.
2. **Zero Fabrication & Code-to-Prose Parity**:
   - Never invent experimental findings, baselines, authors, affiliations, or citations. Leave undecided content empty or commented.
   - Reject `dirty=true` or preliminary pilot runs; cite only verified, committed experiments whose parameters, complexity bounds, shader/kernel behavior, and dataset counts (`|V|`, `|E|`) match the actual source code and logs.
   - Never mix measurements across unannounced software versions or varying RNG consumption patterns under a single table without isolating and disclosing the factor.
   - Never expose internal experiment tags or solver IDs (e.g., `v3`, `v5.5`, `budget-lpt`) in prose, captions, tables, or figure artwork; use finalized method names consistently.

---

## 2. Analytical Framing of Trade-Offs & Limitations

1. **Report Overhead and Failures Candidly**:
   - Never conceal unfavorable outcomes (preprocessing dominance, fixed initialization overhead on small inputs, OOM/dispatch limits, quality drops on skewed topologies, or runtime regressions).
   - Where aggregate averages hide opposing regimes (e.g., small vs. large inputs), report **both** the overall metric and the regime-stratified breakdown cleanly.
2. **Avoid Self-Negating Paragraph Endings**:
   - Do **not** end every subsection with an apologetic disclaimer (`However, our method fails on X, which is a limitation.`).
   - Frame trade-offs **analytically** by pairing the operating regime with its algorithmic or architectural cause:
     - *Bad (Apologetic)*: `Our method is faster on large graphs. However, on small graphs it is slower than the baseline, which is a weakness.`
     - *Bad (Overclaimed)*: `Our method consistently outperforms the baseline across the benchmark.`
     - *Good (Analytical)*: `Whereas fixed GPU initialization overhead (~10.5~ms) exceeds millisecond-scale CPU execution on small instances (n < 1,000), parallel execution amortizes this cost on larger graphs, yielding a 4.60x end-to-end speedup for n >= 1,000.`
   - Consolidate hardware bounds, baseline omissions, and scope boundaries into a dedicated **Discussion and Limitations** section rather than scattering apologies throughout Results.

---

## 3. Conciseness & Anti-AI Prose Rules

1. **Zero Cross-Section Redundancy**:
   - Never dump the same full set of raw benchmark numbers across Abstract, Introduction, Evaluation, and Conclusion.
   - Keep the **Abstract** concise (130–190 words) with at most **2–4 headline numbers**. Put detailed metrics and per-dataset breakdowns in Evaluation tables/text, and synthesize high-level takeaways in Conclusion without repeating tabular cells.
2. **Banned AI Buzzwords & Filler**:
   - Never use promotional clichés: `delve`, `delve into`, `tapestry`, `testament to`, `beacon`, `symphony`, `unlock the full potential`, `pave the way`, `paradigm shift` (unless proving a formal equivalence shift), `realm`, `landscape` (unless referring to an optimization surface), `groundbreaking`, `revolutionary`, `cutting-edge`, `seamless`, `seamlessly`, `meticulous`, `meticulously`, `pivotal`, `paramount`, `unprecedented`, `vital`, `crucial role`.
   - Remove throat-clearing filler (`It is worth noting that`, `It should be emphasized that`, `Needless to say`, `In order to`, `plays a critical role in`).
3. **Banned Punctuation & Structural Habits**:
   - **Ban mid-sentence em-dash (`---`) parenthetical asides**: PacificVis reviewers explicitly flag em-dashes as intrusive. Use commas, parentheses, or separate clauses instead (reserve `---` solely for VGTC `\keywords` Index Terms separators or missing table cells).
   - **Avoid formulaic adverb openers**: Do not chain consecutive paragraphs starting with `Crucially,`, `Notably,`, `Importantly,`, `Remarkably,`, or `Interestingly,`. Use them sparingly (<= 2–3 times across an entire paper) and only at genuine quantitative inflection points.
   - **Limit `not only ... but also ...`**: At most once per manuscript; prefer direct coordination or explicit contrast (`Whereas ..., ...`).
   - **Avoid vague participial tails**: Never close sentences with empty summaries (`..., thereby advancing the field and offering deeper insights.`). End with concrete, falsifiable technical outcomes.
   - **Attach summary nouns to `This` openers**: Write `This synchronization overhead...` or `This scheduling constraint...` instead of ambiguous bare `This shows...` or `This is because...`.
   - **Eliminate choppy lab-note chains**: Do not string 4–5 short bare-subject sentences (`We tested X. X has Y. Table 1 shows Z.`). Integrate conditions and causes cleanly using subordinate clauses and functional transitions.

---

## 4. Publication Ethics, Copyright & AI Disclosure

- **Prior Work & Copyright**: When extending an earlier conference or VisNotes publication, write fresh prose and generate fresh figures; never copy text or figures verbatim from IEEE-copyrighted versions without permission.
- **No Third-Party PDFs**: Never commit downloaded third-party reference PDFs to Git.
- **AI Disclosure**: Disclose generative AI usage in `\acknowledgments{...}` only as required by the target venue, and verify every mathematical proof, algorithm detail, numeric value, and citation independently.
