"""
演習1: pandas 3.0 の文字列型（str dtype）の挙動を検証するスクリプト。
ライブで実行・編集しながら確認してください。
"""
import pandas as pd

print("=== 1. 文字列の Series の dtype ===\n")
ser = pd.Series(["a", "b", "c"])
print(ser)
print(f"dtype: {ser.dtype}")
# pandas 3.0 では str（2.x では object）

print("\n=== 2. DataFrame で文字列列を作った場合 ===\n")
df = pd.DataFrame({"name": ["Alice", "Bob"], "score": [80, 90]})
print(df)
print(f"name の dtype: {df['name'].dtype}")
# pandas 3.0 では str

print("\n=== 3. dtype が object かどうかのチェック（影響を受けるコード例） ===\n")
# 昔よくあった書き方: 文字列列かどうかを object で判定
is_object = df["name"].dtype == object
print(f"df['name'].dtype == object → {is_object}")
# 3.0 では False になるので、文字列列の判定は object に依存しないようにする
from pandas.api.types import is_string_dtype

print(f"is_string_dtype(df['name']) → {is_string_dtype(df['name'])}")

print("\n=== 4. str 列に非文字列を代入すると？ ===\n")
try:
    # .loc で一発代入（CoW のチェーン代入ではない）→ str 型の制約だけが効く
    df.loc[0, "name"] = 123  # 数値を代入
    print("代入できた:", df["name"])
except Exception as e:
    print(f"エラー: {type(e).__name__}: {e}")
# str 型では文字列または欠損のみ許可される

print("\n=== 5. 欠損値は NaN ===\n")
ser_na = pd.Series(["x", None, "z"])
print(ser_na)
print(f"欠損の型: {type(ser_na.iloc[1])}")
# 文字列列の欠損は NaN（np.nan）で、pd.NA ではない
