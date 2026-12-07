#!/usr/bin/env python3
"""Zero-dependency manuscript linter for VGTC conference LaTeX papers.

Checks:
  1. One sentence per line in English prose, abstract, and multi-sentence captions.
  2. Semantic, number-free naming for figs/, tables/, scripts/, and \\label{...}.
  3. Duplicate \\label{...} keys.
  4. Deprecated \\usepackage{tabu}.
  5. Straight ASCII double quotes in prose (allowing LaTeX \\" umlauts).
  6. Mid-sentence em-dash (---) abuse in prose/captions.
  7. Cross-reference & tie hygiene (\\autoref, bare \\eqref, missing ~ before \\cite/\\ref/\\eqref).
  8. Banned AI buzzwords / promotional clichés.
  9. Internal experiment version tokens (e.g., v3, v5.5) in prose.
 10. Missing alt={...} accessibility attribute on \\includegraphics.
 11. Orphan floats and out-of-order first citations of figures/tables.
 12. Informational sentence length & non-subject opener rhythm diagnostics.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Set, Tuple


ABBREVS = (
    r"et\s+al\.",
    r"Fig\.",
    r"Figs\.",
    r"Tab\.",
    r"Tabs\.",
    r"Table\.",
    r"Eq\.",
    r"Eqs\.",
    r"Sec\.",
    r"Secs\.",
    r"Sect\.",
    r"Alg\.",
    r"Algs\.",
    r"Prop\.",
    r"Cor\.",
    r"Thm\.",
    r"Def\.",
    r"App\.",
    r"e\.g\.",
    r"i\.e\.",
    r"vs\.",
    r"cf\.",
    r"etc\.",
    r"approx\.",
    r"ca\.",
    r"Dr\.",
    r"Prof\.",
    r"Mr\.",
    r"Mrs\.",
    r"Ms\.",
    r"No\.",
    r"Vol\.",
    r"pp\.",
    r"p\.",
    r"Inc\.",
    r"Ltd\.",
    r"Co\.",
    r"Corp\.",
)

ABBREV_RE = re.compile(r"\b(?:" + "|".join(ABBREVS) + r")", re.IGNORECASE)

NUMBERED_NAME_RE = re.compile(
    r"(?:^|[:/_\-.])(?:fig(?:ure)?|tab(?:le)?|sec(?:tion)?|chap(?:ter)?|eq(?:uation)?|alg(?:orithm)?)[_\-.:]?\d+[a-z]?(?:$|[:/_\-.])",
    re.IGNORECASE,
)

BANNED_AI_PHRASES = [
    r"\bdelve(?:\s+into)?\b",
    r"\btapestry\b",
    r"\btestament\s+to\b",
    r"\bgroundbreaking\b",
    r"\brevolutionary\b",
    r"\bcutting-edge\b",
    r"\bseamless(?:ly)?\b",
    r"\bmeticulous(?:ly)?\b",
    r"\bpivotal\b",
    r"\bparamount\b",
    r"\bunprecedented\b",
    r"\bcrucial\s+role\b",
    r"\bit\s+is\s+worth\s+noting(?:\s+that)?\b",
    r"\bit\s+should\s+be\s+emphasized(?:\s+that)?\b",
    r"\bneedless\s+to\s+say\b",
    r"\bpave\s+the\s+way\b",
    r"\bunlock\s+the\s+full\s+potential\b",
]
BANNED_AI_RE = re.compile("|".join(BANNED_AI_PHRASES), re.IGNORECASE)

INTERNAL_VERSION_RE = re.compile(r"\bv\d+(?:\.\d+)*\b")

NON_SUBJECT_OPENERS = (
    "to ",
    "however,",
    "whereas ",
    "while ",
    "although ",
    "even though ",
    "despite ",
    "in contrast",
    "conversely,",
    "instead,",
    "rather,",
    "therefore,",
    "consequently,",
    "thus,",
    "hence,",
    "as a result,",
    "because ",
    "since ",
    "given ",
    "specifically,",
    "in particular,",
    "for example,",
    "for instance,",
    "first,",
    "second,",
    "third,",
    "finally,",
    "furthermore,",
    "moreover,",
    "additionally,",
    "in addition,",
    "collectively,",
    "overall,",
    "together,",
    "in summary,",
    "by ",
    "through ",
    "using ",
    "with ",
    "without ",
    "across ",
    "within ",
    "under ",
    "when ",
    "if ",
    "after ",
    "before ",
    "during ",
    "unlike ",
    "compared with ",
    "similar to ",
    "depending on ",
)

SKIP_ENVS = {
    "equation",
    "equation*",
    "align",
    "align*",
    "gather",
    "gather*",
    "multline",
    "multline*",
    "eqnarray",
    "eqnarray*",
    "tabular",
    "tabular*",
    "tabularx",
    "algorithmic",
    "verbatim",
    "lstlisting",
    "minted",
    "tikzpicture",
}


@dataclass
class Issue:
    severity: str  # ERROR, WARN
    code: str
    file: str
    line: int
    message: str


def strip_latex_comment(line: str) -> str:
    """Remove unescaped % comment to end of line."""
    i = 0
    while i < len(line):
        if line[i] == "\\":
            i += 2
            continue
        if line[i] == "%":
            return line[:i]
        i += 1
    return line


def detect_root_tex(explicit_files: Sequence[str]) -> List[Path]:
    if explicit_files:
        return [Path(f) for f in explicit_files]
    tex_files = sorted(Path(".").glob("*.tex"))
    roots: List[Path] = []
    for p in tex_files:
        try:
            text = p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for raw in text.splitlines():
            clean = strip_latex_comment(raw)
            if re.search(r"\\documentclass\b", clean):
                roots.append(p)
                break
    if roots:
        return [roots[0]]
    return tex_files[:1]


def expand_inputs(root: Path, visited: Optional[Set[Path]] = None) -> List[Tuple[Path, int, str]]:
    """Return ordered list of (path, 1-based line_no, raw_line) following \\input/\\include."""
    if visited is None:
        visited = set()
    resolved = root.resolve()
    if resolved in visited or not root.exists():
        return []
    visited.add(resolved)

    rows: List[Tuple[Path, int, str]] = []
    lines = root.read_text(encoding="utf-8", errors="replace").splitlines()
    for idx, line in enumerate(lines, start=1):
        rows.append((root, idx, line))
        clean = strip_latex_comment(line)
        for m in re.finditer(r"\\(?:input|include)\{([^}]+)\}", clean):
            target_str = m.group(1).strip()
            if target_str.startswith("tables/"):
                continue
            target = (root.parent / target_str)
            if not target.suffix:
                target = target.with_suffix(".tex")
            if target.exists():
                rows.extend(expand_inputs(target, visited))
    return rows


def mask_brace_command(text: str, cmd_names: Tuple[str, ...], token: str) -> str:
    """Replace \\cmd{...} (supporting nested braces) with token."""
    pattern = re.compile(r"\\(?:" + "|".join(cmd_names) + r")(?:\[[^\]]*\])?\{")
    out: List[str] = []
    pos = 0
    while pos < len(text):
        m = pattern.search(text, pos)
        if not m:
            out.append(text[pos:])
            break
        out.append(text[pos:m.start()])
        depth = 1
        i = m.end()
        while i < len(text) and depth > 0:
            if text[i] == "\\" and i + 1 < len(text):
                i += 2
                continue
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        out.append(token)
        pos = i
    return "".join(out)


def mask_inline_math(text: str) -> str:
    """Replace $...$ and \\(...\\) with MATH placeholder."""
    text = re.sub(r"\\\(.*?\\\)", "MATH", text)
    out: List[str] = []
    i = 0
    in_math = False
    while i < len(text):
        if text[i] == "\\" and i + 1 < len(text):
            if not in_math:
                out.append(text[i:i + 2])
            i += 2
            continue
        if text[i] == "$":
            if in_math:
                out.append("MATH")
                in_math = False
            else:
                in_math = True
            i += 1
            continue
        if not in_math:
            out.append(text[i])
        i += 1
    if in_math:
        out.append("MATH")
    return "".join(out)


def strip_prose_noise(line: str) -> str:
    """Normalize a prose line for sentence-boundary and lexical checks."""
    s = mask_inline_math(line)
    s = mask_brace_command(s, ("label",), "")
    s = mask_brace_command(
        s,
        ("url", "nolinkurl", "texttt", "graph", "cite", "ref", "cref", "Cref", "eqref", "pageref", "autoref", "includegraphics"),
        "REF",
    )
    s = mask_brace_command(s, ("href",), "HREF")
    return s


def count_sentences_in_line(line: str) -> int:
    """Estimate number of English sentences on a single prose/caption line."""
    s = strip_prose_noise(line).strip()
    if not s:
        return 0
    # Strip trailing closing braces or formatting wrappers like \caption{...}
    s = re.sub(r"^(?:\\caption|\\abstract|\\item(?:\[[^\]]*\])?)\{?\s*", "", s)
    s = re.sub(r"\\(?:textbf|emph|textit|textrm)\{([^}]*)\}", r"\1", s)
    s = re.sub(r"[{}]+", " ", s).strip()
    if not s:
        return 0

    # Mask abbreviations, decimals, initials, leading numbering
    s = re.sub(r"^\d+\.\s+", "", s)
    s = re.sub(r"\d+\.\d+", "NUM", s)
    s = ABBREV_RE.sub("ABBR", s)
    s = re.sub(r"\b[A-Z]\.(?=[\s~]+[A-Z])", "INIT", s)
    s = re.sub(r"\\footnote\{[^}]*\}", "", s)

    # Sentence break: end punctuation followed by whitespace and start of next sentence
    breaks = re.findall(r"[.?!](?:''|\"|\)|\])?\s+(?=[A-Z0-9``\"\\(])", s)
    return 1 + len(breaks)


def extract_graphics_calls(rows: List[Tuple[Path, int, str]]) -> List[Tuple[Path, int, str, str]]:
    """Extract (file, line, options, path) for non-commented \\includegraphics calls."""
    results: List[Tuple[Path, int, str, str]] = []
    # Join cleaned lines with line offsets
    full_parts: List[str] = []
    line_spans: List[Tuple[int, int, Path, int]] = []
    offset = 0
    for p, lno, raw in rows:
        clean = strip_latex_comment(raw) + "\n"
        full_parts.append(clean)
        line_spans.append((offset, offset + len(clean), p, lno))
        offset += len(clean)
    full_text = "".join(full_parts)

    def locate(idx: int) -> Tuple[Path, int]:
        for start, end, p, lno in line_spans:
            if start <= idx < end:
                return p, lno
        return rows[0][0], 1

    for m in re.finditer(r"\\includegraphics\b", full_text):
        i = m.end()
        while i < len(full_text) and full_text[i].isspace():
            i += 1
        opts = ""
        if i < len(full_text) and full_text[i] == "[":
            depth = 1
            j = i + 1
            while j < len(full_text) and depth > 0:
                if full_text[j] == "{":
                    depth += 1
                elif full_text[j] == "}":
                    depth -= 1
                elif full_text[j] == "]" and depth == 1:
                    depth = 0
                    break
                j += 1
            opts = full_text[i + 1 : j]
            i = j + 1
            while i < len(full_text) and full_text[i].isspace():
                i += 1
        path_arg = ""
        if i < len(full_text) and full_text[i] == "{":
            j = full_text.find("}", i + 1)
            if j != -1:
                path_arg = full_text[i + 1 : j].strip()
        p, lno = locate(m.start())
        results.append((p, lno, opts, path_arg))
    return results


def is_structural_only_line(clean: str) -> bool:
    s = clean.strip()
    if not s:
        return True
    if re.match(r"^\\(?:documentclass|usepackage|renewcommand|newcommand|DeclareRobustCommand|graphicspath|onlineid|vgtccategory|vgtcinsertpkg|preprinttext|ieeedoi|title|shortauthor|author|affiliation|keywords|nocopyrightspace|begin|end|label|centering|bibliographystyle|bibliography|input|include|firstsection|section|subsection|subsubsection|paragraph|maketitle|clearpage|newpage|FloatBarrier|toprule|midrule|bottomrule|hline|caption|REQUIRE|ENSURE|STATE|FOR|ENDFOR|IF|ELSE|ELSIF|ENDIF|RETURN|COMMENT)\b", s):
        # Note: \item or \caption{text} may carry inline prose and is handled separately
        return True
    if s in ("{", "}", "];", ");", "\\\\"):
        return True
    if re.match(r"^\\includegraphics\b", s):
        return True
    return False


def check_manuscript(roots: Sequence[Path], figs_dir: Path, tables_dir: Path, scripts_dir: Path) -> Tuple[List[Issue], Dict[str, float]]:
    issues: List[Issue] = []
    rows: List[Tuple[Path, int, str]] = []
    for r in roots:
        rows.extend(expand_inputs(r))

    if not rows:
        issues.append(Issue("ERROR", "NO_TEX_INPUT", str(roots[0] if roots else "."), 1, "No LaTeX input files found."))
        return issues, {}

    # 1. Check file naming in figs/, tables/, scripts/
    for folder, label_kind in ((figs_dir, "figure"), (tables_dir, "table"), (scripts_dir, "script")):
        if folder.is_dir():
            for child in sorted(folder.rglob("*")):
                if child.is_file() and child.name != ".gitkeep":
                    rel = child.relative_to(folder).as_posix()
                    if NUMBERED_NAME_RE.search(child.stem):
                        issues.append(
                            Issue(
                                "ERROR",
                                "NUMBERED_FILENAME",
                                str(child),
                                1,
                                f"Positional numbered {label_kind} filename '{rel}' is forbidden; use a semantic number-free name.",
                            )
                        )

    # 2. Scan document lines for structure, labels, refs, prose rules
    in_body = False
    env_stack: List[str] = []
    brace_block: Optional[str] = None  # "abstract" or "caption"
    brace_depth = 0
    display_math = False

    labels_seen: Dict[str, Tuple[str, int]] = {}
    float_defs: List[Tuple[str, str, str, int]] = []  # (kind: fig|tab, key, file, line)
    float_refs: List[Tuple[str, str, int]] = []  # (key, file, line)

    prose_em_dashes: List[Tuple[str, int]] = []
    prose_words_per_sentence: List[int] = []
    non_subject_sentence_count = 0

    for p, lno, raw in rows:
        fname = str(p)
        clean = strip_latex_comment(raw)
        stripped = clean.strip()

        if not stripped:
            continue

        # Deprecated tabu check anywhere
        if re.search(r"\\usepackage(?:\[[^\]]*\])?\{[^}]*\btabu\b[^}]*\}", clean):
            issues.append(Issue("ERROR", "DEPRECATED_TABU", fname, lno, "Deprecated 'tabu' package is forbidden; use 'booktabs' and standard 'tabular'."))

        if re.search(r"\\begin\{document\}", clean):
            in_body = True
        if re.search(r"\\end\{document\}", clean):
            in_body = False

        # Track environment stack
        for m in re.finditer(r"\\begin\{([^}]+)\}", clean):
            env_stack.append(m.group(1))
        for m in re.finditer(r"\\end\{([^}]+)\}", clean):
            ename = m.group(1)
            if ename in env_stack:
                for idx in range(len(env_stack) - 1, -1, -1):
                    if env_stack[idx] == ename:
                        env_stack.pop(idx)
                        break

        # Track \[ ... \] or $$ ... $$ display math
        if "\\[" in clean and "\\]" not in clean:
            display_math = True
        elif "\\]" in clean:
            display_math = False
        if clean.count("$$") % 2 == 1:
            display_math = not display_math

        # Track \abstract{...} or \caption{...} blocks across lines
        entering_block = False
        if brace_block is None:
            m_abs = re.search(r"\\abstract\{", clean)
            m_cap = re.search(r"\\caption(?:\[[^\]]*\])?\{", clean)
            if m_abs:
                brace_block = "abstract"
                brace_depth = 0
                entering_block = True
                start_pos = m_abs.start()
            elif m_cap:
                brace_block = "caption"
                brace_depth = 0
                entering_block = True
                start_pos = m_cap.start()

        # Labels & duplicates
        for m in re.finditer(r"\\label\{([^}]+)\}", clean):
            key = m.group(1).strip()
            if key in labels_seen:
                prev_f, prev_l = labels_seen[key]
                issues.append(Issue("ERROR", "DUPLICATE_LABEL", fname, lno, f"Duplicate \\label{{{key}}} (previously defined at {prev_f}:{prev_l})."))
            else:
                labels_seen[key] = (fname, lno)
            if NUMBERED_NAME_RE.search(key):
                issues.append(Issue("ERROR", "NUMBERED_LABEL", fname, lno, f"Positional numbered \\label{{{key}}} is forbidden; use a semantic label."))
            if key.startswith("fig:"):
                float_defs.append(("fig", key, fname, lno))
            elif key.startswith("tab:"):
                float_defs.append(("tab", key, fname, lno))

        # References (collect from body or teaser caption)
        for m in re.finditer(r"\\(?:Cref|cref|ref|pageref|autoref)\{([^}]+)\}", clean):
            for k in m.group(1).split(","):
                ks = k.strip()
                if ks.startswith("fig:") or ks.startswith("tab:"):
                    float_refs.append((ks, fname, lno))

        # Cross-reference command hygiene
        if re.search(r"\\autoref\{", clean):
            issues.append(Issue("ERROR", "AUTOREF_USED", fname, lno, "Use \\Cref{...}/\\cref{...} or capitalized nouns (Section~\\ref{...}) instead of \\autoref{...}."))

        for m in re.finditer(r"\\eqref\{[^}]+\}", clean):
            prefix = clean[max(0, m.start() - 16) : m.start()]
            if not re.search(r"(?:Eqs?\.|Equations?)[~\s]$", prefix):
                issues.append(Issue("ERROR", "BARE_EQREF", fname, lno, "Never use bare \\eqref{...}; write Eq.~\\eqref{...} or Equation~\\eqref{...}."))
            elif re.search(r"(?:Eqs?\.|Equations?)\s$", prefix):
                issues.append(Issue("ERROR", "MISSING_TIE", fname, lno, "Use a non-breaking space '~' before \\eqref{...} (Eq.~\\eqref{...})."))

        for m in re.finditer(r"(?<![~(\[{,])\s+\\(?:cite|ref)\{", clean):
            if clean[: m.start()].strip():
                issues.append(Issue("ERROR", "MISSING_TIE", fname, lno, f"Insert non-breaking space '~' before '{m.group(0).strip()}' instead of plain whitespace."))

        # Check prose lines (body prose, abstract, or caption content)
        in_skip_env = any(e in SKIP_ENVS for e in env_stack)
        is_prose = False
        prose_text = clean

        if brace_block is not None:
            is_prose = True
            if entering_block:
                prose_text = clean[start_pos:]
            # Update brace depth across clean fragment
            i = start_pos if entering_block else 0
            while i < len(clean):
                ch = clean[i]
                if ch == "\\":
                    i += 2
                    continue
                if ch == "{":
                    brace_depth += 1
                elif ch == "}":
                    brace_depth -= 1
                    if brace_depth <= 0:
                        if entering_block:
                            prose_text = clean[start_pos:i]
                        else:
                            prose_text = clean[:i]
                        brace_block = None
                        break
                i += 1
            if entering_block:
                prose_text = re.sub(r"^\\(?:abstract|caption(?:\[[^\]]*\])?)\{", "", prose_text).strip()
        elif in_body and not in_skip_env and not display_math and not is_structural_only_line(clean):
            is_prose = True

        if is_prose and prose_text.strip():
            # Straight double quotes outside alt={...}, \url, \nolinkurl, and \" accents
            quote_check = mask_brace_command(prose_text, ("url", "nolinkurl", "texttt"), "REF")
            quote_check = re.sub(r'\\"', "", quote_check)
            if re.search(r'(?<!\\)"', quote_check):
                issues.append(Issue("ERROR", "STRAIGHT_QUOTES", fname, lno, "Use LaTeX quotes ``...'' or \\emph{...} instead of straight ASCII double quotes '\"'."))

            # Mid-sentence em-dash check (ignore missing table marker cells or keywords)
            em_check = mask_brace_command(prose_text, ("url", "nolinkurl", "texttt", "graph"), "REF")
            if "---" in em_check and not re.search(r"\\keywords\b", clean):
                prose_em_dashes.extend([(fname, lno)] * em_check.count("---"))

            # Banned AI phrases
            for ai_m in BANNED_AI_RE.finditer(prose_text):
                issues.append(Issue("ERROR", "BANNED_AI_PHRASE", fname, lno, f"Eliminate AI cliché/hype phrase '{ai_m.group(0)}'."))

            # Internal version tokens in plain prose
            ver_check = strip_prose_noise(prose_text)
            ver_m = INTERNAL_VERSION_RE.search(ver_check)
            if ver_m:
                issues.append(Issue("ERROR", "INTERNAL_VERSION_TOKEN", fname, lno, f"Avoid internal version identifier '{ver_m.group(0)}' in manuscript prose."))

            # One sentence per line check
            n_sent = count_sentences_in_line(prose_text)
            if n_sent > 1:
                issues.append(Issue("ERROR", "MULTIPLE_SENTENCES_PER_LINE", fname, lno, f"Found {n_sent} sentences on one line; format strictly one sentence per line."))

            # Rhythm statistics (single sentence lines)
            plain = strip_prose_noise(prose_text).strip()
            plain = re.sub(r"\\(?:item|textbf|emph|textit|textrm)\{?|\}", "", plain)
            plain = re.sub(r"^\d+\.\s+", "", plain).strip()
            words = re.findall(r"[A-Za-z0-9_'-]+", plain)
            if words:
                prose_words_per_sentence.append(len(words))
                low = plain.lower()
                if any(low.startswith(op) for op in NON_SUBJECT_OPENERS):
                    non_subject_sentence_count += 1

    # Flag em-dashes (>1 error, 1 warn)
    if len(prose_em_dashes) > 1:
        for fname, lno in prose_em_dashes:
            issues.append(Issue("ERROR", "EM_DASH_ABUSE", fname, lno, "Repeated mid-sentence em-dash ('---') parentheticals; replace with commas, parentheses, or separate clauses."))
    elif len(prose_em_dashes) == 1:
        fname, lno = prose_em_dashes[0]
        issues.append(Issue("WARN", "EM_DASH_PRESENT", fname, lno, "Mid-sentence em-dash ('---') detected; prefer commas or parentheses per PacificVis reviewer guidance."))

    # 3. Check all \includegraphics calls for alt={} and numbered paths
    for p, lno, opts, path_arg in extract_graphics_calls(rows):
        fname = str(p)
        if NUMBERED_NAME_RE.search(path_arg):
            issues.append(Issue("ERROR", "NUMBERED_GRAPHICS_PATH", fname, lno, f"Positional numbered graphics filename '{path_arg}' is forbidden; use a semantic name."))
        if not re.search(r"\balt\s*=\s*\{[^}]+\}", opts) and not re.search(r"\balt\s*=\s*[^,\]]+", opts):
            issues.append(Issue("ERROR", "MISSING_ALT_TEXT", fname, lno, f"\\includegraphics{{{path_arg}}} is missing accessibility alt={{...}} text."))

    # 4. Orphan floats & sequential float citation order
    ref_order_fig: List[str] = []
    ref_order_tab: List[str] = []
    referenced_keys = {k for k, _, _ in float_refs}
    for k, f, lno in float_refs:
        if k.startswith("fig:") and k not in ref_order_fig:
            ref_order_fig.append(k)
        elif k.startswith("tab:") and k not in ref_order_tab:
            ref_order_tab.append(k)

    def_order_fig = [k for kind, k, _, _ in float_defs if kind == "fig"]
    def_order_tab = [k for kind, k, _, _ in float_defs if kind == "tab"]

    for kind, key, fname, lno in float_defs:
        if key not in referenced_keys:
            issues.append(Issue("ERROR", "ORPHAN_FLOAT", fname, lno, f"Float \\label{{{key}}} is never referenced in the manuscript."))

    if len(ref_order_fig) > 1:
        expected_figs = [k for k in def_order_fig if k in ref_order_fig]
        if ref_order_fig != expected_figs:
            issues.append(Issue("ERROR", "FLOAT_ORDER_MISMATCH", str(roots[0]), 1, f"Figures are cited out of definition order: cited {ref_order_fig}, defined {expected_figs}."))
    if len(ref_order_tab) > 1:
        expected_tabs = [k for k in def_order_tab if k in ref_order_tab]
        if ref_order_tab != expected_tabs:
            issues.append(Issue("ERROR", "FLOAT_ORDER_MISMATCH", str(roots[0]), 1, f"Tables are cited out of definition order: cited {ref_order_tab}, defined {expected_tabs}."))

    stats: Dict[str, float] = {}
    if prose_words_per_sentence:
        n = len(prose_words_per_sentence)
        stats = {
            "sentences": float(n),
            "mean_words": sum(prose_words_per_sentence) / n,
            "short_pct": 100.0 * sum(1 for w in prose_words_per_sentence if w <= 10) / n,
            "long_pct": 100.0 * sum(1 for w in prose_words_per_sentence if w >= 35) / n,
            "non_subject_opener_pct": 100.0 * non_subject_sentence_count / n,
        }
    return issues, stats


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Lint IEEE VGTC LaTeX manuscripts for style, naming, and formatting rules.")
    parser.add_argument("files", nargs="*", help="Root .tex file(s) to check (auto-detected if omitted).")
    parser.add_argument("--figs-dir", default="figs", help="Figures directory to scan for semantic filenames.")
    parser.add_argument("--tables-dir", default="tables", help="Tables directory to scan for semantic filenames.")
    parser.add_argument("--scripts-dir", default="scripts", help="Scripts directory to scan for semantic filenames.")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors.")
    args = parser.parse_args(argv)

    roots = detect_root_tex(args.files)
    issues, stats = check_manuscript(roots, Path(args.figs_dir), Path(args.tables_dir), Path(args.scripts_dir))

    errors = [i for i in issues if i.severity == "ERROR"]
    warnings = [i for i in issues if i.severity == "WARN"]

    for iss in issues:
        print(f"[{iss.severity}] {iss.file}:{iss.line} ({iss.code}): {iss.message}")

    if stats:
        print(
            "[INFO] Rhythm diagnostics: "
            f"sentences={int(stats['sentences'])}, "
            f"mean_words={stats['mean_words']:.1f} (target 18-23), "
            f"short<=10w={stats['short_pct']:.1f}% (target <10%), "
            f"long>=35w={stats['long_pct']:.1f}% (target <10%), "
            f"non_subject_openers={stats['non_subject_opener_pct']:.1f}% (target 25-30%)"
        )

    if errors or (args.strict and warnings):
        print(f"Lint failed: {len(errors)} error(s), {len(warnings)} warning(s).", file=sys.stderr)
        return 1
    print(f"Lint passed: 0 errors, {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
