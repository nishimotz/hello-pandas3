# 演習1: 文字列型（str dtype）のデフォルト化

## 旧コード → 何が起きる → 原因 → 修正

**旧コード例（よくある判定）**

```python
if s.dtype == object:
    # 文字列列の想定で処理
    ...
```

**3.0 で起きること**

- 文字列列でも `dtype == object` が **False** になり、分岐が外れる

**原因**

- 文字列列のデフォルト dtype が `object` ではなく **`str`** になった

**修正（推奨）**

```python
from pandas.api.types import is_string_dtype

if is_string_dtype(s):
    ...
```

## 何が変わるか

- **pandas 2.x まで**: 文字列の列は `dtype: object` で、どんな Python オブジェクトも入れられた
- **pandas 3.0 から**: 文字列として推論された列は **`dtype: str`** になる（内部は PyArrow または object）
  - **str 型には文字列と欠損値しか入れられない** → 数値などを代入するとエラーになることがある
  - 欠損値の表現は **NaN**（`pd.NA` ではない）

## 検証のポイント

1. `pd.Series(["a", "b"])` の `dtype` が `str` になっているか
2. `df["col"] = 123` のように非文字列を代入するとどうなるか
3. 既存コードで `dtype == object` で分岐していると影響を受ける

## 実行

```bash
# デフォルト（pandas 3）
uv run python verify_string_dtype.py

# pandas 2.3 で比較（uv 利用時）
uv run --with pandas==2.3 --with pyarrow python verify_string_dtype.py
```

## 2.3 と 3.0 の出力の違い（比較のポイント）

| 項目 | pandas 2.3 | pandas 3.0 |
|------|------------|-------------|
| 文字列列の dtype | `object` | `str` |
| `dtype == object` | `True` | `False` |
| 数値（例: 123）の代入 | できる | `TypeError` |
| 欠損値の表現 | `None` (NoneType) | `NaN` (float) |

## 旧教材の置き換えメモ

- `dtype == object` で文字列判定している教材は **`is_string_dtype`** に置き換える
