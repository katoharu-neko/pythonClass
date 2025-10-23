# dice.py
import sys
import random
n = int(sys.argv[1])
a = [0] * (n*6)
for i in range(1000):
    x = 0
    for j in range(n):
        x = x + int(random.random()*6)
    #x = int(random.random()*6)
    #y = int(random.random()*6)
    #z = x + y
    a[x] = a[x] + 1
print(a)
