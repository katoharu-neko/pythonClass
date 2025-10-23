#postal.py

import csv
with open("KEN_ALL_ROME.CSV", encoding="shift_jis") as fp:
    table = list(csv.reader(fp))

#def h(x):
    #s = 0
    #x = int(x)
    #s = x + 10
    #return s
def h(x):
    x = int(x)
    while x > 0:
        a = 0
        a = a + x % 10
        x = x //10
    return a
        
        
# k個の空の配列を作成する。
k = 100
index = []

for i in range(k):
    index = index + [[]]
    
for row in table:
    key = row[0]
    value = row[1]+row[2]+row[3]
    # キーをハッシュに変換し、k の剰余をとる。
    i = h(key) % k
    a = index[i]
    a.append([key, value])
def lookup(index, key):
    k =100
    # キーの0文字目を数値に直す。
    i = h(key) % k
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


    
import sys
key = sys.argv[1]
lookup(index, key)
