"""
演習3: pandas 3.0 の datetime/timedelta 解像度の挙動を検証するスクリプト。
"""
import pandas as pd
import numpy as np

print("=== 1. 文字列から to_datetime → 解像度は？ ===\n")
ts = pd.to_datetime(["2024-03-22 11:36:00"])
print(ts)
print(f"dtype: {ts.dtype}")
# 3.0 では datetime64[us] になることが多い（2.x では [ns] が多かった）

print("\n=== 2. マイクロ秒まで含む文字列 ===\n")
ts_us = pd.to_datetime(["2024-03-22 11:43:01.123456"])
print(f"dtype: {ts_us.dtype}")

print("\n=== 3. 整数に変換すると値が変わる（解像度に依存） ===\n")
# マイクロ秒解像度だと、astype(int64) はマイクロ秒エポックになる
s = pd.Series(pd.to_datetime(["2024-01-01 00:00:00"]))
print(f"dtype: {s.dtype}")
as_int = s.astype("int64")
print(f"astype('int64'): {as_int.values}")
# 解像度が [us] なら 1e6 倍、[ns] なら 1e9 倍のスケールになる
# コードで「ナノ秒」を前提にしていると壊れるので、as_unit() で明示する

print("\n=== 4. as_unit で解像度を明示 ===\n")
s_ns = s.dt.as_unit("ns")
print(f"as_unit('ns') の dtype: {s_ns.dtype}")
print(f"as_unit('ns').astype('int64'): {s_ns.astype('int64').values}")
