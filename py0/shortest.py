#shortest.py
import sys
route = [
    ["jiyugaoka",  "denenchofu", 2],
    ["jiyugaoka",  "shibuya",    12],
    ["denenchofu", "oookayama",  4],
    ["jiyugaoka",  "oookayama",  3],
    ["shibuya",    "meguro",     5],
    ["oookayama",  "meguro",     9],
]

# 2点 x, y間の距離 (コスト) を返す。
def getcost(x, y):
    # すべてのエッジを探索する。
    for p in route:
        # p[0] に地点1, p[1] に地点2, p[2] にコストが入っている。
        if ((x == p[0]and y == p[1]) or(x == p[1]and y == p[0])):
            return p[2]
        # 見つからない場合は -1 を返す。
    return -1

# ノード x の隣のノード名一覧を返す。
def neighbors(x):
    a = []
    # すべてのエッジを探索する。
    for p in route:
        # エッジのどちらかが x であれば、相手のノードを返す。
        if x == p[0]:
            a.append(p[1])
        elif x == p[1]:
            a.append(p[0])
    return a

cost = {}
for p in route:
    cost[p[0]] = 9999
    cost[p[1]] = 9999

# 各ノードから goal に到達する最短距離を求める。
def shortest(start, goal):
    # 各ノードのコスト初期化。
    cost = {}
    for p in route:
        cost[p[0]] = 9999
        cost[p[1]] = 9999
    cost[goal] = 0
    # ゴールから始める。
    root = [goal]
    origin = {}
    while 0 < len(root):
        # rootから点をひとつ取り出す。
        p = root[0]
        del root[0]
        # c0: ノード p における総コスト。
        c0 = cost[p]
        #print("node", p, "cost", c0)
        # p の隣のノードをすべて試す。
        for q in neighbors(p):
            # c1: p→q に伸びたときの総コスト。
            c1 = c0 + getcost(p, q)
            #print("neighbor", q, "cost", c1)
            # 従来のコストより小さいか?
            if c1 < cost[q]:
                # コストを更新、根を伸ばす。
                cost[q] = c1
                root.append(q)
                #print("update", q)
                origin[q] = p
    # 各ノードにおける総コスト一覧を表示する。
    #print(cost)
    #print(origin)
    print(start)
    r = start
    while r != goal:
        a = origin[r]
        r = a 
        print(a)
    return

start = sys.argv[1]  # 始点
goal = sys.argv[2]   # 終点
shortest(start, goal)
