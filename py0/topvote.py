# 与えられた配列でもっとも頻出の要素を返す。
def topvote(a):
    # すべての要素の数を数える。
    c = {}
    for x in a:
        if not (x in c):
            c[x] = 0
        else:
            c[x] = c[x] + 1
    print(c)   
        

    # 最頻出の要素を見つける。
    best = a[0]
    for x in a:
        if c[best] < c[x]:
            best = x

    return best
print(topvote([2,1,3,1,2,3,3,2,2]))
