#inport.py
import sys 

def insort(a):
    for i in range(len(a)):
        key = a[i]
        p = i
        while p > 0 and key < a[p - 1]:
            a[p] = a[p - 1]
            p -= 1
        a[p] = key
    return
a = []
for i in range(len(sys.argv)-1):
    v = int(sys.argv[i+1])
    a = a + [v]
insort(a)
print(a)
