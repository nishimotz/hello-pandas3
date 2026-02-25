"""
演習5用: 意図的に静的解析でエラーになるコード。
mypy / ruff / pyright をかけるとエラーが表示される。

  uv run mypy   exercises/05_type_safety/intentional_errors.py
  uv run ruff   check exercises/05_type_safety/intentional_errors.py
  uv run pyright exercises/05_type_safety/intentional_errors.py
"""
import os  # 未使用 import → ruff F401

import pandas as pd

# --- pandas 3 まわりで ruff PD が指摘する例 ---
# PD002: inplace=True は非推奨の方向（CoW 時代は特に）
# PD003: .isnull() より .isna() を推奨
# PD004: .notnull() より .notna() を推奨
# PD015: pd.merge() より df.merge() を推奨（メソッドチェーンしやすい）


def _pandas_antipatterns() -> None:
    """ruff PD ルールで引っかかる pandas の古い書き方。"""
    df = pd.DataFrame({"a": [1, None, 3], "b": [4, 5, 6]})
    df.drop(columns=["b"], inplace=True)  # PD002: inplace=True
    mask_null = df["a"].isnull()  # PD003: .isnull() → .isna()
    mask_valid = df["a"].notnull()  # PD004: .notnull() → .notna()
    df2 = pd.DataFrame({"c": [7, 8]})
    merged = pd.merge(df, df2, left_index=True, right_index=True)  # PD015: df.merge()
    _ = mask_null
    _ = mask_valid
    _ = merged


def normalize_names(names: pd.Series[str]) -> pd.Series[str]:
    """型注解どおり str の Series を返す想定。"""
    # 型エラー: int を足して返している（mypy / pyright が検出）
    return names + 1


def take_score(series: pd.Series[str]) -> int:
    """str の Series の先頭を int で返す。"""
    return int(series.iloc[0])


def _dummy() -> None:
    # 未使用の局所変数 → ruff F841
    unused_local = 42


if __name__ == "__main__":
    s = pd.Series([1, 2, 3])  # Series[int]
    # 型エラー: Series[int] を Series[str] を期待する関数に渡している
    normalize_names(s)
    take_score(pd.Series(["10", "20"]))
