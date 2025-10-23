# learn.py

# 訓練データ
train = [
    #  n    素性y   素性m
    ["31", "2016",  "1"],
    ["29", "2016",  "2"],
    ["30", "2016",  "4"],
    ["31", "2016",  "7"],
    ["31", "2016",  "8"],
    ["28", "2017",  "2"],
    ["30", "2017",  "4"],
    ["30", "2017",  "6"],
    ["30", "2017",  "9"],
    ["30", "2017", "11"],
    ["31", "2018",  "1"],
    ["28", "2018",  "2"],
    ["31", "2018",  "3"],
    ["31", "2018", "10"],
    ["31", "2020",  "5"],
    ["31", "2020", "12"],
]

# テストデータ
test = [
    #  n    素性y   素性m
    ["31", "2016",  "5"],
    ["30", "2016",  "9"],
    ["31", "2017",  "1"],
    ["31", "2017", "12"],
    ["30", "2018",  "4"],
    ["30", "2018",  "6"],
    ["29", "2020",  "2"],
    ["31", "2020", "10"],
]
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

# 1番目の素性を使った決定木を作成。
# feature 1
c = {}
for row in train:
    answer = row[0]  # 回答
    f = row[1]       # 素性y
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
    f = row[1]       # 素性yの値
    if (f in rule) and (rule[f] == answer):
        # 規則を使った結果、正しい回答を出せれば得点。
        score = score + 1
print(score)



# 2番目の素性を使った決定木を作成。
c = {}
for row in train:
    answer = row[0]  # 回答
    f = row[2]       # 素性m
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
    f = row[2]       # 素性mの値
    if (f in rule) and (rule[f] == answer):
        # 規則を使った結果、正しい回答を出せれば得点。
        score = score + 1
print(score)
