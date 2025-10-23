# genmaze: w×h の迷路を生成する。
import sys
import random

def shuffle(a):
    # 配列の要素数ぶんだけ繰り返す。
    n = len(a)
    for k in range(n):
        # i, j: a中のランダムな位置
        i = int(random.random()*n)
        j = int(random.random()*n)
        # a[i] と a[j]を入れ替える。
        q = a[i]
        a[i] = a[j]
        a[j] = q
    return a

def genmaze(w, h):
    #配列の組み立て
    m = []
    for i in range(h):
        m.append([1]*w)
    #スタート座標の設定。スタート地点もランダムに取る（工夫）
    #枠から偶数だけ離れた位置に設定することで１マスだけの進行を減らす。
    x0 = int(random.random()*((w-2)//2))*2+1
    y0 = int(random.random()*((h-2)//2))*2+1
    root=[[x0, y0]]
    
    while 0 < len(root):
        #root 中の座標ひとつを取り出す。
        i = int(random.random()*len(root))
        p = root[i]
        x = p[0]
        y = p[1]
        m[y][x] = 0
        del root[i]
        #方向ベクトルの設定
        dirs = [[0,-1], [0,+1], [-1,0], [+1,0]]
        #shuffle関数を利用してベクトルの順番をシャッフル
        shuffle(dirs)
        #隣接する座標のうち、まだ伸びていない場所に対して:
        for i in range(4): 
            v = dirs[i]
            vx = v[0]
            vy = v[1]
            #[nx,ny]が一ます先の座標、予め用意
            ny = y + vy
            nx = x + vx
            #[n2x,n2y]が２ます先の座標、予め用意
            n2y = y + 2*vy
            n2x = x + 2*vx
            # [vx,vy] の方向に伸ばせるかどうかチェックする。
            #枠の形を残すため端に来たら進行を止める条件を加える。
            if 0 <=ny and ny < h and 0 <=nx and nx < w and 0 <=n2y and n2y < h and 0 <=n2x and n2x < w:
                #予め奇数の枠にしているため２マス先が壁であるかを見るだけで良い。突き抜けてしまわないになっている。（工夫）
                if m[n2y][n2x] == 1:
                    # 壁があるときの処理
                    #１マス先と２マス先に新しく根を伸ばす。（掘る）
                    m[ny][nx] = 0
                    m[n2y][n2x] = 0
                    #root に入れる。
                    root.append([n2x, n2y])
    return m

   

# showmaze: 与えらえた迷路を表示する。
def showmaze(m):
    for y in range(len(m)):
        # 空の文字列を用意し、1文字ずつ足していく。
        s = ""
        for x in range(len(m[y])):
            # 座標 (x,y) に壁があるかどうかを判定する。
            if m[y][x] == 1:
                s = s + "#"
            else:
                s = s + " "
        print(s)
    return

width = int(sys.argv[1])
#横幅をコマンド引数から取り込む
if width % 2 ==1:
    w = width
else:
    #奇数のときしかきれいな迷路は生成しないので無理やり奇数にする（工夫）
    w = width + 1

height = int(sys.argv[2])
#高さをコマンド引数から取り込む
if height % 2 == 1:
    h = height
else:
    #奇数のときしかきれいな迷路は生成しないので無理やり奇数にする（工夫）
    h = height + 1
m = genmaze(w, h)
showmaze(m)
