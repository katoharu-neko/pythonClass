#triangle.py
import sys
a = sys.argv
n = int(a[1])

def showbar(n):               #ｎ個の"*"を返す
    if n == 0:                #ｎが０の場合　―　空文字を連結
        return ""
    else:                     #それ以外－　"*"を連結
        return "*" + showbar(n-1)

def triangle(m):              #三角形の表示
    if m == 0:                #ｍ＝０の場合　―　終了
        return
    else:                     #それ以外－　ｍ＝１から順に表示される。
        triangle(m-1)
        print(showbar(m))
        return
triangle(n)
          
          
