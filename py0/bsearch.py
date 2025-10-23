# bsearch.py
#import sys
#a = sys.argv[1]
#x = sys.argv[2]
def bsearch(a, x, i0, i1):
    i = (i0+i1)//2
    if a[i] == x:
        print("found", i)
    elif a[i] < x:
        bsearch(a, x, i, i1)
    else:  # x < a[i]
        bsearch(a, x, i0, i)
    return
a = [-6, 2, 5, 7, 10, 14, 25, 37, 63, 92, 108]
x = 2
bsearch(a, x, 0, len(a))
