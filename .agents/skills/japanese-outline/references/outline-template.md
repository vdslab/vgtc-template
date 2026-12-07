# Japanese `OUTLINE.md` Templates & Examples

Use this schema strictly when generating `OUTLINE.md`. Notice that **every paragraph slot contains only one single-sentence topic sentence in Japanese**—no `内容` sub-bullets, no multi-sentence drafts, and no positional float numbers.

---

## 1. Standard Schema (`OUTLINE.md`)

```markdown
# 論文タイトル案
- 日本語タイトル: <具体的な技術/知見を表す簡潔なタイトル>
- English Working Title: <Descriptive, Non-Sensational Title>
- 想定トラック: <PacificVis Full (9+2p) / PacificVis VisNotes (6p) / VIS Short / Poster (2p)>
- 研究ジャンル: <Algorithm & Technique / Visual Analytics System / User Study & Empirical>

## Abstract
<1文目: 研究領域の背景と重要性。>
<2文目: 既存手法における本質的な技術的・知覚的ボトルネック。>
<3文目: 提案手法の核心となる着想・機構（手法名を含む）。>
<4文目: 評価範囲と代表的な定量・定性成果（見出し数値は最大2〜4個まで）。>
<5文目: 本研究の学術的・実用的貢献のまとめ。>

## 1. Introduction
- [1-1] <研究対象の問題領域と可視化における重要性を述べる1文。>
- [1-2] <既存手法が抱える具体的な限界とその原因を述べる1文。>
- [1-3] <既存課題を解決する本研究の中心的着想と提案手法の概要を述べる1文。>
- [1-4] <提案手法の実装・評価の全体像と主要な検証結果を先取りする1文。[Fig: teaser-overview]>
- [1-5] <本研究の貢献（最大3点）を明確化する導入の1文。>
- [1-6] <本稿の章構成を案内する1文（必要に応じて1-5と統合可）。>

## 2. Related Work
### 2.1 <テーマ群A（例: 基盤パラダイム）>
- [2-1] <テーマ群Aの代表的手法とその達成範囲を要約する1文。>
- [2-2] <テーマ群Aの手法と本研究との本質的な差分・限界を対比する1文。>

### 2.2 <テーマ群B（例: スケーラビリティ・競合アプローチ）>
- [2-3] <テーマ群Bの代表的アプローチを整理する1文。>
- [2-4] <テーマ群Bに対する本研究の位置付けと優位性・補完関係を明確化する1文。>

## 3. <Method / System / Formulation>
- [3-1] <提案手法（または問題定式化）の全体構成と各節のつながりを示すロードマップの1文。[Fig: pipeline-overview]>
- [3-2] <問題設定・記号・制約条件、または設計目標を定義する1文。>
- [3-3] <提案手法の核となる第1機構の直感と設計原理を述べる1文。>
- [3-4] <第1機構の具体的手順または数理的保証・計算量を述べる1文。>
- [3-5] <第2機構（例: 近似・スケーリング・可視化連携）とトレードオフを述べる1文。>

## 4. Evaluation
- [4-1] <評価で検証するリサーチクエスチョンと全体構成（定量実験・定性比較/事例）を提示する1文。>
- [4-2] <データセット、比較ベースライン、統制条件（シード・環境・指標）の設計根拠を述べる1文。>
- [4-3] <主評価結果1（速度・誤差・タスク成績など）の主要傾向と根拠を述べる1文。[Tab: benchmark-summary]>
- [4-4] <主評価結果2（アブレーション・パラメータ感度・規模別挙動）とメカニズム解釈を述べる1文。[Fig: runtime-scaling]>
- [4-5] <定性的な視覚比較または実データ・ドメイン専門家によるケーススタディの知見を述べる1文。[Fig: visual-comparison]>

## 5. Discussion and Limitations
- [5-1] <実験知見に基づく手法・パラメータ選択の実践的指針をまとめる1文。>
- [5-2] <前処理コストや特定データ特性など、トレードオフの本質を分析的に論じる1文。>
- [5-3] <現在の実装・評価範囲の限界（ハードウェア、メモリ上限、未検証条件など）を率直に示す1文。>

## 6. Conclusion
- [6-1] <研究課題への回答、提案手法の核心、および実験全体の総括を述べる1文。>
- [6-2] <判明した限界に直接対応する具体的な今後の研究課題を提示する1文。>
```

---

## 2. Genre Adjustments (Keep Topic Sentences Only)

- **Visual Analytics System**: Rename Section 3 to `Design Requirements and System Architecture`, ensuring topic sentences cover concrete domain requirements, explicit tool/model orchestration mechanisms (not conceptual hype), and visual encoding/interaction flow. Ensure Section 4 includes structured expert/user feedback or analytical case studies.
- **User Study / Empirical Paper**: Ensure Section 4 explicitly includes topic sentences defining operational metrics, tasks, and participant background **before** reporting results, plus a clear discussion of accuracy-vs-time trade-offs.
- **VisNotes / Short Paper (6 pages)**: Condense Related Work (e.g., 2–3 topic sentences total) and keep one focused case study, while preserving all 5–6 Introduction topic sentences and an explicit Discussion/Limitations paragraph.

---

## 3. Do vs. Don't Example

- **Bad (Bloated draft notes — FORBIDDEN)**:
  ```markdown
  ### 2: 既存手法の問題点
  #### トピックセンテンス
  既存手法AはBに弱い。
  #### 内容
  - 理由1: ...
  - 理由2: ...
  - 次はこれを実験する
  ```
- **Good (Clean single-sentence topic sentence — REQUIRED)**:
  ```markdown
  - [1-2] 既存手法Aは小規模データでは高精度を達成する一方、次数偏りの大きい大規模グラフではメモリ消費と計算時間が過大になり破綻する。
  ```
