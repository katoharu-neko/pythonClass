def enum1(n, s):
    if n == 0:
        print(s)
        return
    else:
        enum1(n-1, s+"0")
        enum1(n-1, s+"1")
        return

enum1(5, "")
