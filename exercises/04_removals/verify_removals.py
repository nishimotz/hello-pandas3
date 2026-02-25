"""
演習4: pandas 3.0 で削除された API の代替を確認するスクリプト。
"""
import pandas as pd

print("=== 1. fillna(method=...) は削除 → ffill() / bfill() を使う ===\n")
s = pd.Series([1, None, None, 4])
# 昔: s.fillna(method="ffill")  → 3.0 では method は削除されている
filled = s.ffill()
print("s.ffill():")
print(filled)

print("\n=== 2. read_csv(delim_whitespace=True) は削除 → sep=r'\\s+' ===\n")
from io import StringIO

csv_like = "a  b   c\n1  2   3\n4  5   6"
# 昔: pd.read_csv(StringIO(csv_like), delim_whitespace=True)
df = pd.read_csv(StringIO(csv_like), sep=r"\s+")
print(df)

# 以下は削除された API の例（コメントを外すとエラーになる想定）
# s.fillna(method="ffill")   # TypeError など
# pd.read_csv(StringIO(csv_like), delim_whitespace=True)  # 削除されている

print("\n=== 3. concat の sort は明示推奨 ===\n")
df1 = pd.DataFrame({"a": [1, 2]}, index=pd.DatetimeIndex(["2025-01-02", "2025-01-03"]))
df2 = pd.DataFrame({"b": [3, 4]}, index=pd.DatetimeIndex(["2025-01-01", "2025-01-02"]))
# sort を指定しないと警告が出る場合がある
concat_result = pd.concat([df1, df2], axis=1, sort=False)
print(concat_result)
