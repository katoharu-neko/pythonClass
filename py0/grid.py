# grid.py
import sys
a = sys.argv[1]
n = int(a)
m = []
for i in range(n):
    m = m + [[0]*n]

for i in range(n):
    m[i][i] = 1
    m[i][n-1-i]=1
for i in range(len(m)):
    print(m[i])
