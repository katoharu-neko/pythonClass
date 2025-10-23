#postal3.py
import csv
with open("KEN_ALL_ROME.CSV", encoding="shift_jis") as fp:
    table = list(csv.reader(fp))
postal = {}
# 郵便番号 → 住所に対応させるハッシュテーブル(辞書)を作成。
for row in table:
    key = row[0]
    value = row[1] + row[2] + row[3]
    postal[key] = 


# 実際に検索する。
import sys
key = sys.argv[1]
print(postal)
