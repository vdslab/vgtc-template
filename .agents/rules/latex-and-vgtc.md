# LaTeX Authoring & IEEE VGTC Formatting Rules

All `.tex` files in this repository MUST adhere to these authoring, typesetting, accessibility, and submission rules.

---

## 1. Repository & Template Invariants

- **Single-File Manuscript (`document.tex`)**: Keep the full manuscript in [document.tex](../../document.tex) and citations in [reference.bib](../../reference.bib). Do not split sections into separate `.tex` files unless explicitly requested.
- **Immutable Class & Bibliography Styles**: Never modify root `vgtc.cls`, `tvcg/vgtc.cls`, `tvcg/diamondrule.pdf`, or any `abbrv-doi*.bst` file.
- **Track Scope & Bundled TVCG Switch**: Root `vgtc.cls` (`2026/07/17`) is for IEEE VGTC conferences (IEEE VIS Short Papers/Posters, IEEE PacificVis Conference/VisNotes/Posters, IEEE VR). For **IEEE TVCG / IEEE VIS or PacificVis Journal Track**, switch to the bundled [tvcg/](../../tvcg/) template (`cp tvcg/vgtc.cls tvcg/diamondrule.pdf tvcg/abbrv-doi*.bst .`), follow [tvcg/template.tex](../../tvcg/template.tex), remove conference-only `\vgtcinsertpkg` (which triggers `\ClassError` in TVCG `vgtc.cls`) and `\shortauthor`, adopt `\authororcid` + `\authorfooter` instead of `\affiliation`, keep `diamondrule.pdf` accessible (`{./}` in `\graphicspath` or root), and use `hideappendix` or `protectagainstpdfendlink` options as needed.
- **Single Standardized Build Environment**: Build exclusively via Docker (`texlive/texlive:latest`) using `make pdf` / `make check` (no local TeX fallback).
- **Synced PDF Output**: Rebuild and verify [document.pdf](../../document.pdf) (`make check` or `make pdf`) after manuscript edits so the committed PDF always matches [document.tex](../../document.tex).
- **Avoid Obsolete Packages**: Never load deprecated `\usepackage{tabu}` (removed from VGTC 2026); use `booktabs` and standard `tabular`/`tabularx`. Never add `% !TeX program = pdflatex` comments that override `latexmk` / `.latexmkrc`.

---

## 2. One Sentence Per Line (`1行1文`) — Mandatory

- Write **exactly one sentence per line** throughout all English prose, the `\abstract{...}`, and multi-sentence `\caption{...}` blocks.
- Break the line immediately after every sentence-ending `.`, `?`, or `!`.
- Do **not** hard-wrap long sentences mid-sentence (e.g., at 80 columns).
- Separate paragraphs using **one blank line**. Consecutive lines without a blank line belong to the same paragraph in LaTeX.

---

## 3. Typography, Headings, Quotes & Citations

1. **Title & Section Headings**:
   - Use **Title Case** for the paper title and `\section` / `\subsection` headings (lowercase minor articles, coordinating conjunctions, and short prepositions unless first or last word).
2. **Quotation Marks & Identifiers**:
   - Always use LaTeX typographic quotes `` ``...'' `` or `\emph{...}` — **never** straight ASCII double quotes `"..."` (explicitly flagged by PacificVis reviewers).
   - Wrap dataset names or code identifiers containing underscores (`_`) in `\nolinkurl{...}` or `\texttt{...\_...}` (or a `\graph{...}` macro using `\nolinkurl`) so lines wrap cleanly without margin overflow.
3. **Cross-References & Ties (`~`)**:
   - Use `\Cref{...}` at the beginning of sentences, and `\cref{...}` or explicit capitalized nouns (`Section~\ref{...}`, `Eq.~\eqref{...}`, `Algorithm~\ref{...}`, `Table~\ref{...}`) mid-sentence.
   - **Never** use `\autoref{...}` on `\subsection` / `\subsubsection` (`vgtc.cls` renders it lowercase as `subsection X.Y`).
   - **Never** use bare `\eqref{...}` without a preceding noun (`by (1)`); always write `by Eq.~\eqref{...}` or `by Equation~\eqref{...}`.
   - Always insert a non-breaking tie `~` before `\cite{...}`, `\ref{...}`, `\eqref{...}`, and between numbers and units (`24~GiB`, `4.48~s`, `300~DPI`).
4. **Citation Hygiene**:
   - Merge adjacent citations into one command (`\cite{key1,key2}` instead of `\cite{key1}\cite{key2}`; `\usepackage{cite}` sorts and compresses them automatically).
   - When re-mentioning an existing method by name in later sections (e.g., Method or Evaluation), re-attach its `\cite{...}` so readers need not flip back to Related Work.
   - Disambiguate authors sharing a surname with initials (`Y.~Wang et al.~\cite{...}` vs. `Z.~Wang et al.~\cite{...}`).
   - Ensure BibTeX entries in `reference.bib` have complete metadata, protected capitalization (`{{...}}` where needed), and DOI / official URL fields.

---

## 4. Math, Tables, Figures, Accessibility & Anonymization

1. **Mathematics ("Equation Sandwiching")**:
   - Define every symbol, set, and variable before or immediately after its first equation.
   - Maintain uniform notation across the paper (e.g., `\|\mathbf{x}_i - \mathbf{x}_j\|_2` for Euclidean norms rather than single bars `|...|`).
   - Punctuate displayed equations as grammatical parts of sentences: end with `,` when followed immediately by `where ...` (with no blank line before `where`), or `.` at sentence end.
   - Never place subscript underscores directly inside `\text{...}`; use `\mathrm{...}` or math mode (`$\mathrm{MAE}_{\mathrm{log}}$`).
2. **Tables (`booktabs`)**:
   - Use `\toprule`, `\midrule`, `\bottomrule` with **zero vertical lines (`|`)** and zero `\hline`.
   - Place `\caption{...}` and `\label{tab:...}` **above** `\begin{tabular}{...}`.
   - Left-align text (`l`), right-align numbers (`r`), format large integers with commas (`1,000,000`), and render missing/OOM/timeout cells as `---` (never `0`).
3. **Figures & Float Integrity**:
   - Prefer top placement (`[tb]` or `[t]`). Never leave **orphan floats**: every `figure`, `figure*`, `table`, `algorithm`, and `\teaser` MUST be explicitly referenced and discussed in the body text.
   - Cite figures and tables in **sequential numbering order** (`Fig. 1` before `Fig. 2`, etc.).
   - Never define duplicate `\label{...}` keys.
   - Write self-contained multi-sentence captions (what is compared, axes/units/scales/encodings, improvement direction, and main takeaway).
4. **Accessibility (`alt={...}`)**:
   - Provide descriptive `alt={...}` text on every `\includegraphics[alt={...}]{...}`.
   - Prefer vector graphics (PDF) for plots/diagrams and avoid baking illegible small text into flattened multi-panel raster collages.
5. **Double-Blind Anonymization (`[review]` mode)**:
   - Update `\shortauthor{...}` alongside `\author{...}` (`vgtc.cls` replaces `\shortauthor` with `anonymous authors` automatically in `[review]` mode).
   - Remove or anonymize identifying URLs, repo names, self-citations (`Previous work~\cite{...}` rather than `Our previous work~\cite{...}`), acknowledgments, and check PDF metadata before submission.
