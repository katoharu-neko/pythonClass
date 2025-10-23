#splice.py
# データを読み込む。
import csv
with open("splice.data") as fp:
    table = list(csv.reader(fp))
    
for row in table:
    # 2列目の空白を除去。
    row[2] = row[2].strip()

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


# シャッフル後、訓練データとテストデータを作成。
shuffle(table)
train = table[:-1000]
test = table[-1000:]

bestscore = 0
# 2種類の素性の組み合わせをすべて試す。
for i in range(59):
    for j in range(59):
        if i < j:
            # i文字目とj文字目の素性を使った決定木を作成。
            c = {}
            for row in train:
                answer = row[0]  # 回答
                seq = row[2]     # 塩基配列
                f1 = seq[i:i+2]  # i文字目の素性
                f2 = seq[j:j+2]  # j文字目の素性
                f = f1+","+f2    # 連結した素性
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
                seq = row[2]     # 塩基配列
                f1 = seq[i:i+2]  # i文字目の素性
                f2 = seq[j:j+2]  # j文字目の素性
                f = f1+","+f2    # 連結した素性
                if (f in rule) and (rule[f] == answer):
                    # 規則を使った結果、正しい回答を出せれば得点。
                    score = score + 1
            # 使った素性の番号とスコアを表示する。
            #print("使った素性:", i+1, j+1, "スコア:",score )
            if bestscore < score:
                bestscore = score
                best_i = i
                best_j = j
print("使った素性:", best_i+1, best_j+1, "スコア:",bestscore )         
