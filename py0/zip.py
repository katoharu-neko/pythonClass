
import csv

with open("KEN_ALL_ROME.CSV", encoding="shift_jis") as fp:
    table = list(csv.reader(fp))
# 表を1行ずつ処理する。
for row in table:
    print(row[0])
def find(s, t):
    # ある文字列に含まれる部分文字列を発見する。
    n = len(t)
    for i in range(len(s) + 1 - n):
        if s[i:i+n] == t:
            return i
    return -1

for row in table:
    if row 
