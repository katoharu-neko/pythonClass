
# bsearch.py (改良版)
def bsearch(a, x, i0, i1):
    print("bsearch", a, x, i0, i1)
    i = (i0+i1) // 2
    if i0 == i1:
        print("not found")
    elif a[i] == x:
        print("found", i)
    elif a[i] < x:
        bsearch(a, x, i+1, i1)
    else:  # x < a[i]
        bsearch(a, x, i0, i)
    return

a = [0,1,4,6,9]
bsearch(a, 3, 0, len(a))
