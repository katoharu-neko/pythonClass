#perm.py
def perm(a,n):
    if n == 0:
        print(a)
        return
    else:
        for i in range(n):
            b = a.copy()
            b[n - 1] = a[i]
            b[i] = a[n -1]
            perm(b , n-1)
        return

a = ["R","G","B","C","M","Y"]
perm(a,6)
