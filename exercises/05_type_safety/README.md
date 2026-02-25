# 演習5: 型安全とツール連携（ruff / mypy / pyright）

この演習では、pandas 3.0 の変更を「実行時の挙動」だけでなく、
`ruff` / `mypy` / `pyright` と組み合わせて確認します。

## 目的

- `str` dtype 前提のコードを型ヒント付きで書く練習をする
- CoW で壊れやすい書き方を、`.loc` で明示的に直す練習をする
- 「静的解析で検出できること / できないこと」を切り分ける

## 実行

```bash
uv sync --group dev
uv run python exercises/05_type_safety/verify_type_safety.py
uv run ruff check exercises/05_type_safety
uv run mypy exercises/05_type_safety
uv run pyright exercises/05_type_safety
```

## ポイント

- `Series` の要素型（例: `pd.Series[str]`）を関数境界で明示すると、意図が読みやすくなる
- CoW の地雷は静的解析だけで完全には拾えないため、実行デモと併用する
