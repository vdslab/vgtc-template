# VGTC LaTeX Authoring Patterns

Copy-ready patterns adhering to `vgtc.cls [2026/07/17]`, one-sentence-per-line formatting, and semantic number-free naming.

---

## 1. Metadata & Double-Blind Anonymization (`document.tex`)

```tex
% Review submission:
% \documentclass[review]{vgtc}
% Camera-ready conference paper:
\documentclass{vgtc}

\onlineid{0}
\vgtccategory{Research}
\vgtcinsertpkg

\title{Descriptive Paper Title in Title Case}

% In review mode, comment out \author and \affiliation or set anonymous placeholders;
% vgtc.cls automatically replaces \shortauthor with "anonymous authors" in PDF metadata.
\author{First Author\thanks{e-mail: first@example.org}\\ \scriptsize University A %
\and Second Author\thanks{e-mail: second@example.org}\\ \scriptsize University B}
\shortauthor{First Author and Second Author}
```

### TVCG Journal Track Header & Appendix Pattern (after copying `tvcg/*` to root)

```tex
% Review submission:
% \documentclass[review,journal]{vgtc}
% Camera-ready TVCG / Journal Track paper:
\documentclass[journal]{vgtc}

\graphicspath{{figs/}{./}} % Ensure diamondrule.pdf is discoverable.
\onlineid{0}
\vgtccategory{Research}

% Do NOT call \vgtcinsertpkg or \shortauthor in TVCG journal mode (\vgtcinsertpkg errors).
\title{Descriptive Paper Title in Title Case}

\author{%
  \authororcid{First Author}{0000-0000-0000-0000} and
  Second Author
}

\authorfooter{
  \item First Author is with University A. E-mail: first@example.org.
  \item Second Author is with University B. E-mail: second@example.org.
}

% After \bibliography{reference}, optional appendices use:
% \appendix
% \crefalias{section}{appendix}
```

---

## 2. Dataset / Identifier Wrapping (`\nolinkurl`)

Prevent margin overflows on long underscored identifiers (e.g., `web-NotreDame`, `germany_osm`) by defining a helper macro in the preamble (requiring `\usepackage{xurl}` or `\url` loaded by `vgtc.cls`):

```tex
\DeclareRobustCommand{\graph}[1]{{\def\UrlBreaks{\do\_\do\-}\nolinkurl{#1}}}
```

---

## 3. Teaser Figure (4-Move Caption, Semantic Label)

```tex
\teaser{
  \centering
  \includegraphics[width=\linewidth, alt={Side-by-side layout comparison of three benchmark networks showing reduced clutter under the proposed method.}]{teaser-layout-comparison.pdf}
  \caption{Comparison of large-graph layouts on \graph{belgium_osm}, \graph{germany_osm}, and \graph{italy_osm}.
Colors encode normalized shortest-path distance from a fixed source vertex.
Whereas the baseline collapses dense communities, our method separates local neighborhoods while preserving global structure.
See \Cref{sec:eval-scalability} for runtime breakdowns.}
  \label{fig:teaser-layout-comparison}
}
```

---

## 4. Equation Sandwiching & Symbol Definitions

```tex
Given a connected undirected graph $G = (V, E)$ with $n = |V|$ vertices and $m = |E|$ edges, we seek two-dimensional coordinates $\mathbf{X} = [\mathbf{x}_1, \ldots, \mathbf{x}_n]^\top \in \mathbb{R}^{n \times 2}$ minimizing the stress objective
\begin{equation}
\label{eq:stress-objective}
S(\mathbf{X}) = \sum_{i < j} w_{ij} \bigl(\|\mathbf{x}_i - \mathbf{x}_j\|_2 - d_{ij}\bigr)^2,
\end{equation}
where $d_{ij}$ denotes the graph-theoretic shortest-path distance between vertices $i$ and $j$, $w_{ij} = d_{ij}^{-2}$ is the pair weight, and $\|\cdot\|_2$ denotes the Euclidean norm.
```

---

## 5. Figures & `booktabs` Tables (Top Placement, Semantic Labels)

```tex
\begin{figure}[tb]
  \centering
  \includegraphics[width=\linewidth, alt={Log-log plot comparing runtime versus vertex count across four methods, showing linear scaling for the proposed solver.}]{runtime-scaling.pdf}
  \caption{End-to-end runtime as a function of vertex count across 30 benchmark graphs.
Both axes use logarithmic scales, and markers indicate median values across three seeds.
Lower values indicate faster computation, showing that the proposed method scales linearly beyond $10^5$ vertices.}
  \label{fig:runtime-scaling}
\end{figure}

\begin{table}[tb]
  \centering
  \caption{Summary of neighborhood preservation and runtime across benchmark suites.
Bold entries denote the best value per suite, and dashes indicate out-of-memory failures.}
  \label{tab:benchmark-summary}
  \begin{tabular}{@{}lrrr@{}}
    \toprule
    Method & Quality ($\uparrow$) & Time (s, $\downarrow$) & Peak RSS (MiB, $\downarrow$) \\
    \midrule
    Baseline A~\cite{keyA} & 0.562 & 67.9 & 2{,}330 \\
    Proposed Method & \textbf{0.639} & \textbf{20.7} & \textbf{525} \\
    External Limit B~\cite{keyB} & --- & --- & --- \\
    \bottomrule
  \end{tabular}
\end{table}
```

---

## 6. Cross-References & Stepwise Enumeration

```tex
\Cref{fig:runtime-scaling} summarizes scaling behavior across all tested graphs, and \Cref{tab:benchmark-summary} reports the aggregate metrics.
As established in Section~\ref{sec:method-formulation} and Eq.~\eqref{eq:stress-objective}, each update modifies only disjoint coordinate slots.
Algorithm~\ref{alg:bounded-twohop-extraction} summarizes the two-step extraction procedure, which proceeds in three stages:
\begin{enumerate}
  \item \textbf{Neighborhood Marking:} Mark the source vertex and its one-hop neighbors in a timestamp array.
  \item \textbf{Bounded Sampling:} Exhaustively collect two-hop neighbors when potential degree is small, or draw bounded zero-bounce walks otherwise.
  \item \textbf{CSR Symmetrization:} Sort and deduplicate extracted pairs into symmetric affinity storage.
\end{enumerate}
```
