#montecarlo.py
import sys
n = int(sys.argv[1])
import random
def montecarlo(n):
    a = 0
    for i in range(n):
        x = random.random()
        y = random.random()
        if (x**2) + (y**2) <1:
            a = a + 1
    r = a*4/n
    return r
print(montecarlo(n))
