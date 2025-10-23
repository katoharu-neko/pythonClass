# mergesort3.py
import sys

# merge(p, q): あらかじめソートされた配列 p と q をまとめる。
def merge(p, q):
    i = 0
    j = 0
    r = []
    while i < len(p) and j < len(q):
        # p[i] と q[j] を比較し、
        # 小さいほうを r に加える。
        # その後、i または j をひとつ進める。
        if p[i] <= q[j]:
            r.append(p[i])
            i += 1
        else:
            r.append(q[j])
            j += 1
            
    if i < len(p):
        r.extend(p[i])
    if j < len(q):
        r.extend(q[j])
        print(r)
    return r

# mergesort(a): 配列 a をマージソートしたものを返す。
def mergesort(a):
    if len(a) <= 1:
        return a
    else:
        mid = len(a) // 2  # ここで分割を行う
        p = a[:mid]
        q = a[mid:]

    # 再帰的に分割を行う
    p = mergesort(p)
    q = mergesort(q)

    # returnが返ってきたら、結合を行い、結合したものを次に渡す
    return merge(p, q)

# コマンド引数をすべて配列にする。
a = []
for i in range(len(sys.argv)-1):
    v = int(sys.argv[i+1])
    a = a + [v]
# ソートを実行し、結果を表示する。
print(mergesort(a))
