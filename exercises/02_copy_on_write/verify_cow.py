"""
演習2: pandas 3.0 の Copy-on-Write（CoW）とチェーン代入の挙動を検証するスクリプト。
ライブで実行・編集しながら確認してください。
"""
import pandas as pd

print("=== 1. チェーン代入は効かない（元の df は変わらない） ===\n")
df = pd.DataFrame({"a": [1, 2, 3], "b": [10, 20, 30]})
print("初期:")
print(df)

# 昔よくあった「チェーン代入」→ pandas 3 では元が更新されない
df[df["a"] >= 2]["b"] = 99
print("\n旧コード: df[df['a']>=2]['b'] = 99 では更新されない")

print("\nチェーン代入 df[df['a']>=2]['b'] = 99 の後:")
print(df)
# 期待: b の 20, 30 が 99 になっていない（CoW でコピーに代入しているだけ）

print("\n=== 2. 正しい書き方: .loc で一発代入 ===\n")
df2 = pd.DataFrame({"a": [1, 2, 3], "b": [10, 20, 30]})
df2.loc[df2["a"] >= 2, "b"] = 99
print(df2)
# こちらは元の df2 が更新される

print("\n=== 3. 列を取った Series への代入も元を変えない ===\n")
df3 = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
col_y = df3["y"]  # これは「コピーとして振る舞う」
col_y.iloc[0] = 999
print("df3['y'] に 999 を代入した後:")
print(df3)
# 元の df3 の y は 4,5,6 のまま（999 にならない）

print("\n=== 4. 元を変更したい場合は .loc で df 自体を更新 ===\n")
df4 = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
df4.loc[0, "y"] = 999
print(df4)
