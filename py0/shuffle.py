import random
def shuffle(a):
    # 配列の要素数ぶんだけ繰り返す。
    n = len(a)
    for k in range(n):
        # i, j: a中のランダムな位置
        i = int(random.random()*n)
        j = int(random.random()*n)
        # a[i] と a[j]を入れ替える。
        p = a[i]
        a[i] = a[j]
        a[j] = p
    return a

dirs = [[0,-1], [0,+1], [-1,0], [+1,0]]
shuffle(dirs)
print(dirs)
