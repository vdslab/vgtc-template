# IEEE VGTC / TVCG 論文テンプレートリポジトリ

IEEE VGTC 主催の国際会議（IEEE VIS Short Papers / Posters、IEEE PacificVis Conference Track / VisNotes / Posters、IEEE VR など）および **IEEE TVCG / IEEE VIS・PacificVis Journal Track** 向けの LaTeX 論文テンプレートです。

- **会議用テンプレート（既定）**: ルート直下の [vgtc.cls](vgtc.cls)（`2026/07/17`）および `abbrv-doi*.bst` は公式 [ieeevgtc/vgtc_conference_latex](https://github.com/ieeevgtc/vgtc_conference_latex) に準拠しています。
- **TVCG ジャーナル用テンプレート（同梱）**: [tvcg/](tvcg/) フォルダに公式 [ieeevgtc/tvcg-journal-latex](https://github.com/ieeevgtc/tvcg-journal-latex) の一式（`vgtc.cls`、`diamondrule.pdf`、`abbrv-doi*.bst`、`template.tex`）を同梱しています。

---

## ビルド環境のセットアップ（単一方式：Docker）

ローカルの TeX 環境へのフォールバックは行わず、**Docker コンテナ（`texlive/texlive:latest`、`linux/arm64` / `linux/amd64` 両対応）のみ**を標準ビルド環境として統一しています。

### 必要なツール
1. **Docker**
   - macOS（`kagu` など）の場合は Homebrew で `docker` と `colima` を導入し、VM を起動しておきます。
     ```sh
     brew install docker colima
     colima start --cpu 4 --memory 8 --disk 60 --vm-type vz --mount-type virtiofs
     ```
2. **Python 3**（`make lint` による原稿チェックで使用）

### 初回 Docker イメージ取得
```sh
docker pull texlive/texlive:latest
```

---

## ビルド・チェック手順

最新の生成物 [document.pdf](document.pdf) は Git で追跡します。原稿や図表を更新した後は `make check`（または `make pdf`）を実行して `document.pdf` を最新の状態に保ってください。

```sh
make pdf         # Docker (texlive/texlive:latest) で document.pdf をビルド
make watch       # ファイル変更を監視して自動再ビルド
make lint        # Python 3 チェッカーで 1行1文・命名・引用規約・LaTeX 記法を検査
make check       # make lint + クリーンビルド (latexmk -pdf -gg -Werror)
make clean       # 中間ファイルを削除（document.pdf は保持）
make distclean   # 中間ファイルと生成済み PDF を削除（figs/*.pdf は保持）
```

---

## リポジトリ構成

- `document.tex`: 単一ファイルの論文本体（セクションごとの `.tex` 分割は行いません）
- `document.pdf`: 最新のコンパイル済み PDF（Git 追跡対象）
- `reference.bib`: BibTeX 参考文献データベース
- `vgtc.cls`, `abbrv-doi*.bst`: 会議用公式クラス・参考文献スタイル（無改変）
- `tvcg/`: TVCG / Journal Track 用公式テンプレート一式（`vgtc.cls`, `diamondrule.pdf`, `abbrv-doi*.bst`, `template.tex`）
- `bxcjkjatype.sty`: 日本語コメント／下書き用スタイルファイル
- `figs/`: 論文図版（位置番号を含まない意味的なファイル名を使用）
- `scripts/`: 実験データ取得・統計集計・表生成・図版描画スクリプト群（[scripts/README.md](scripts/README.md) 参照）
- `AGENTS.md` / `CLAUDE.md` / `.agents/`: AI コーディングエージェント（Antigravity / Codex / Claude Code）向けの英語指示書・ルール・スキル群

---

## TVCG ジャーナル形式への切り替え手順

IEEE TVCG または IEEE VIS / PacificVis Journal Track に投稿する場合は、ルート直下の会議用クラスを [tvcg/](tvcg/) 内のファイルで置き換えて使用します。

1. TVCG 用のクラス・スタイル・罫線図形をリポジトリルートへコピーする:
   ```sh
   cp tvcg/vgtc.cls tvcg/diamondrule.pdf tvcg/abbrv-doi*.bst .
   ```
2. [tvcg/template.tex](tvcg/template.tex) を参照し、`document.tex` のヘッダと著者表記をジャーナル形式へ書き換える:
   - `\documentclass[journal]{vgtc}`（査読時は `\documentclass[review,journal]{vgtc}`）へ変更する。
   - `\vgtcinsertpkg` と `\shortauthor{...}` を削除する（TVCG 版 `vgtc.cls` では `\vgtcinsertpkg` がエラーになります）。
   - `\author` 内の `\authororcid{...}{...}` と `\authorfooter{...}` 形式に合わせる（`\affiliation` は使用しません）。
   - `diamondrule.pdf` を読み込めるよう、`\graphicspath` に `{./}` を含めるかルート直下に配置した状態を維持する。
   - 必要に応じて `\appendix` と `\crefalias{section}{appendix}`、`hideappendix`・`protectagainstpdfendlink` オプションを利用する。
3. 切り替え完了後、リポジトリを整理したい場合は `tvcg/` フォルダを削除しても構いません。
4. `make check` および `make clean` を実行し、`document.pdf` を更新する。

---

## AI エージェント運用

Antigravity・Codex・Claude Code 向けの標準ルールは英語で [AGENTS.md](AGENTS.md) に集約しています（Claude Code 用に `@AGENTS.md` を参照する [CLAUDE.md](CLAUDE.md) も同梱）。

- **日本語アウトライン作成**（[japanese-outline](.agents/skills/japanese-outline/SKILL.md)）: タイトル・アブストラクト・章立て・各段落のトピックセンテンス 1 文のみから成る `OUTLINE.md` の設計と検証。
- **論文執筆・校正**（[vis-paper-writing](.agents/skills/vis-paper-writing/SKILL.md)）: 承認済み `OUTLINE.md` から `document.tex` への英語展開、PacificVis / VIS 水準の文体・組版規約適用、および `check_manuscript.py` による自動検査。
- **査読者視点レビュー**（[paper-critical-review](.agents/skills/paper-critical-review/SKILL.md)）: 実装・実験ログとの整合性監査、ベースライン公平性確認、科学的誠実性とデスクリジェクト防止チェック。
- **再現可能な図表・データ処理**（[reproducible-figures-and-data](.agents/skills/reproducible-figures-and-data/SKILL.md)）: `scripts/` による来歴記録、表の自動生成、ベクタ図版作成。
- **ビルド・PDF 検証**（[vgtc-build-and-check](.agents/skills/vgtc-build-and-check/SKILL.md)）: Docker 上の TeX Live による厳格ビルドとフォント・メタデータ検査。
