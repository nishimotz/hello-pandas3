# 演習4: 削除された API（Removals）

## 旧コード → 何が起きる → 原因 → 修正

**旧コード例（典型）**

```python
s.fillna(method="ffill")
pd.read_csv(path, delim_whitespace=True)
```

**3.0 で起きること**

- `TypeError` / `AttributeError` で落ちる

**原因**

- これらのキーワード引数が削除された

**修正（推奨）**

```python
s.ffill()
pd.read_csv(path, sep=r"\s+")
```

## 何が変わるか

pandas 3.0 で**削除**された主なオプション・キーワードの例です。  
既存コードで使っていると **AttributeError** や **TypeError** になります。

| 削除されたもの | 代替 |
|----------------|------|
| `fillna(method="ffill")` | `ffill()` または `fillna(method="ffill")` は不可なので `obj.ffill()` |
| `read_csv(..., delim_whitespace=True)` | `read_csv(..., sep=r"\s+")` |
| `mode.use_inf_as_na` | 事前に `inf` を `NaN` に置換する |
| `Series.replace(..., method="pad")` の `method` | 別の方法で置換 |

※ 実際の移行時は [What's new in 3.0.0 - Removals](https://pandas.pydata.org/docs/dev/whatsnew/v3.0.0.html) を参照してください。

## 実行

```bash
python verify_removals.py
```

実行すると「新しい書き方」だけが動くことを確認できます。  
コメントを外すと、削除された API でエラーになる様子を体験できます。

## 旧教材の置き換えメモ

- `fillna(method="ffill")` は **`ffill()`** に置き換える
- `read_csv(delim_whitespace=True)` は **`sep=r"\\s+"`** に置き換える
