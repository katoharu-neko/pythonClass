import csv
with open("KEN_ALL_ROME.CSV", encoding="shift_jis") as fp:
    table = list(csv.reader(fp))


# まず 10個の (空の配列からなる) 配列を作成。
index = [[], [], [], [], [], [], [], [], [], []]
for row in table:
    key = row[0]
    value = row[1]+row[2]+row[3]
    # キーの0文字目を数値に直す。
    i = int(key[0])
    # i番目の配列にキーとバリューの組を追加する。
    a = index[i]
    a.append([key, value])

def lookup(index, key):
    # キーの0文字目を数値に直す。
    i = int(key[0])
    # i番目の配列をとりだす。
    a = index[i]
    # その配列に対して逐次探索をおこなう。
    for pair in a:
        # キーとバリューの組をとりだす。
        k = pair[0]
        v = pair[1]
        if k == key:
            print(v)
            return
    # 見つからなかった。
    print("not found")
    return
for a in index:
    print(len(a))

import sys
key = sys.argv[1]
lookup(index, key)

