"""
演習5: pandas 3.0 と静的解析ツールの相性を確認するスクリプト。
"""

import pandas as pd
from pandas.api.types import is_string_dtype


def normalize_names(names: pd.Series[str]) -> pd.Series[str]:
    """空白を除去して title case 化した Series[str] を返す。"""
    return names.str.strip().str.title()


def update_with_loc(df: pd.DataFrame, mask: pd.Series[bool]) -> None:
    """CoW を意識して DataFrame 本体へ直接代入する。"""
    df.loc[mask, "score"] = 100


print("=== 1. str dtype と Series[str] の対応 ===\n")
df = pd.DataFrame({"name": [" alice ", "BOB", None], "score": [80, 90, 75]})
print(df)
print(f"name dtype: {df['name'].dtype}")
print(f"is_string_dtype(name): {is_string_dtype(df['name'])}")

name_series: pd.Series[str] = df["name"].fillna("")
normalized = normalize_names(name_series)
print("\nnormalize_names() 後:")
print(normalized)

print("\n=== 2. CoW で安全な代入パターン ===\n")
df2 = pd.DataFrame({"a": [1, 2, 3], "score": [70, 80, 90]})
mask = df2["a"] >= 2

# 悪い例（静的解析で常に検出できるとは限らない）
df2[df2["a"] >= 2]["score"] = 0
print("チェーン代入後（更新されない）:")
print(df2)

update_with_loc(df2, mask)
print("\n.loc 代入後（更新される）:")
print(df2)
