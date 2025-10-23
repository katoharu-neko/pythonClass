# mushroom2.py

# CSVファイルを読み込む。
import csv
with open("agaricus-lepiota.data") as fp:
    table = list(csv.reader(fp))

import random
def shuffle(a):
    n = len(a)
    for k in range(n):
        i = int(random.random()*n)
        j = int(random.random()*n)
        t = a[i]
        a[i] = a[j]
        a[j] = t
    return a

# 読み込んだCSVの行をシャッフルする。
shuffle(table)
# 最初の7000件を訓練データとして使う。
train = table[:7000]
# 残りをテストデータとして使う。
test = table[7000:]

# 与えられた配列でもっとも頻出の要素を返す。
def topvote(a):
    # すべての要素の数を数える。
    c = {}
    for x in a:
        if not (x in c):
            c[x] = 0
        else:
            c[x] = c[x] + 1  
        

    # 最頻出の要素を見つける。
    best = a[0]
    for x in a:
        if c[best] < c[x]:
            best = x

    return best
bestscore = 0
# 2種類の素性の組み合わせをすべて試す。
for i in range(22):
    for j in range(22):
        # (i,j) と (j,i) を2度やらないように、i < j のケースだけ考える。
        if i < j:
            # (i+1)番目と(j+1)番目の素性を使った決定木を作成。
            c = {}
            for row in train:
                answer = row[0]  # 回答
                f1 = row[i+1]  # (i+1)番目の素性
                f2 = row[j+1]  # (j+1)番目の素性
                f = f1+","+f2  # 連結した素性
                if not (f in c):
                    # キーが存在しないとき、空の配列から始める。
                    c[f] = []
                c[f].append(answer)
            # できた決定木の正しさを測定する。
            rule = {}
            for f in c.keys():
                rule[f] = topvote(c[f])
                
            score = 0
            for row in test:
                answer = row[0]  # 回答
                f1 = row[i+1]  # (i+1)番目の素性
                f2 = row[j+1]  # (j+1)番目の素性
                f = f1+","+f2  # 連結した素性
                if (f in rule) and (rule[f] == answer):
                    # 規則を使った結果、正しい回答を出せれば得点。
                    score = score + 1
            # 使った素性の番号とスコアを表示する。
            print("使った素性:", i+1, j+1, "スコア:",score )
            if bestscore < score:
                bestscore = score
                
print(bestscore)
                
            

