# hello-pandas3

pandas 3.0 の **breaking changes** をライブコーディングで検証する勉強会用の教材リポジトリです。

## 目的

- pandas 3.0（2026年1月リリース）で変わった挙動を、手を動かして確認する
- 既存コードの移行時にハマりやすいポイントを事前に把握する

## 前提

- Python 3.11+（pandas 3.0 の要件）
- pandas 3.0 以上（推奨: まず 2.3 で警告を解消してから 3.0 へ）

**移行の推奨手順**（公式）:

1. いったん pandas 2.3 にアップグレード
2. 警告なしで動くように修正
3. その後 pandas 3.0 へアップグレード

## 環境構築

[uv](https://docs.astral.sh/uv/) で **`uv run`** を使う想定です。**`--with pandas==2.3`** でバージョン指定すると、2.3 と 3.0 を並べて試せます。

```bash
uv sync
uv run python exercises/01_string_dtype/verify_string_dtype.py
uv run --with pandas==2.3 --with pyarrow python exercises/01_string_dtype/verify_string_dtype.py
uv run ruff check .
uv run mypy exercises
uv run pyright
```

未インストール時: `curl -LsSf https://astral.sh/uv/install.sh | sh`

## Cursor / VS Code での使い方

このリポジトリには `.vscode/` の設定が入っています。

1. **仮想環境**: `uv sync` で `.venv` ができるので、**「Python インタープリターを選択」** で `.venv` を選ぶ。
2. **演習を実行する**
   - 開いている `verify_*.py` を **右クリック → Run Python File in Terminal** で実行。
   - または **F5** で実行。ドロップダウンで「Python: 演習1 文字列型」なども選べる。
3. **uv でバージョン比較する**: ターミナルで上記の `uv run --with pandas==2.3 ...` と `uv run python ...` を交互に実行するか、**Cmd+Shift+B** または「タスクの実行」で **「uv: 現在のファイルを pandas 2.3 で実行」** / **「uv: 現在のファイルを pandas 3.0 で実行」** を選ぶと、開いているスクリプトを指定バージョンで実行できる。

推奨拡張機能は Cursor がプロジェクトを開いたときに案内されます（Python, debugpy）。

## 進め方（ライブコーディング）

各演習は `exercises/` 以下のフォルダにあります。**順番に**以下をやってみてください。

1. フォルダ内の **README** で「何が変わるか」を読む
2. **Python スクリプト** を実行して挙動を確認する
3. スクリプトのコメントやコードをいじって、意図的に「古い書き方」を試し、エラーや無視される挙動を体験する

## 演習一覧

| # | テーマ | 内容 |
|---|--------|------|
| 1 | [文字列型（str dtype）](exercises/01_string_dtype/) | 文字列列が `object` ではなく `str` になる・欠損は NaN |
| 2 | [Copy-on-Write（CoW）](exercises/02_copy_on_write/) | チェーン代入が効かなくなる・`.loc` で直接代入 |
| 3 | [datetime 解像度](exercises/03_datetime_resolution/) | 文字列からの datetime がデフォルトでマイクロ秒解像度になる |
| 4 | [削除された API](exercises/04_removals/) | `fillna(method=...)`, `read_csv(delim_whitespace)` など |
| 5 | [型安全とツール連携](exercises/05_type_safety/) | `ruff` / `mypy` / `pyright` と pandas 3.0 の相性を体験 |

## 型安全（ruff / mypy / pyright）

この教材は、挙動の差分確認に加えて、静的解析ツールとの連携も試せます。

- `ruff`: import 整理・基本的な静的チェック
- `mypy`: 型ヒントベースのチェック（`pandas-stubs` 利用）
- `pyright`: エディタ連携向けの型チェック

実行例:

```bash
uv sync --group dev
uv run ruff check .
uv run mypy exercises
uv run pyright
```

注意:

- CoW のチェーン代入問題（`df[df["a"] > 0]["b"] = 1`）は、静的解析だけで必ず検出できるわけではありません。
- そのため、型チェックに加えて実行デモ・テストで挙動を確認する前提です。

## 参考リンク

- [What's new in pandas 3.0.0](https://pandas.pydata.org/docs/dev/whatsnew/v3.0.0.html)
- [Copy-on-Write ユーザーガイド](https://pandas.pydata.org/docs/dev/user_guide/copy_on_write.html)
- [文字列型の移行（migration）](https://pandas.pydata.org/docs/dev/user_guide/migration.html#string-migration-guide)

## ライセンス

教材として自由に利用・改変してかまいません。
