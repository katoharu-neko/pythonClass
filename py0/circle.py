# circle.py
import sys
n = int(sys.argv[1])
# 配列を初期化する。
m = []
for i in range(n):
    m = m + [[0]*n]

r = n//2   # 半径
for y in range(n):
    for x in range(n):
        if ((x - ((n - 1)/2)) ** 2) + ((y - ((n - 1)/2)) ** 2) <= r ** 2:
            m[y][x] = 1
        else:
            m[y][x] = 0
# 結果を表示する。
for i in range(n):
    print(m[i])
