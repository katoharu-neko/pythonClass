import sys
import random
#genmaze : w×hの迷路を生成する。
def genmaze(w, h):
	m=[]
	for i in range(h):
		m.append([1]*w)
	#スタート座標の設定
	#枠から偶数だけ離れた位置に設定することで１マスだけの進行を減らす。
	x0 = int(random.random()*((w-2)//2))*2+1
	y0 = int(random.random()*((h-2)//2))*2+1
	root=[[x0, y0]]
	#ベクトルの設定
	vector = [[1, 0], [0, 1], [-1, 0], [0, -1]]
	while 0 < len(root):
		#root中の座標を一つ取り出す。
		i = int(random.random()*len(root))
		p = root[i]
		x = p[0]
		y = p[1]
		del root[i]
		#ベクトルをシャッフルする。
		vector = shuffle(vector)
		for k in range(4):
			#進む方向のベクトルを取り出す。
			v = vector[k]
			vx = v[0]
			vy = v[1]
			#[vx, vy]の方向に伸ばせるかどうかをチェックする。
			nx = x+2*vx
			ny = y+2*vy
			if (0 < nx <= w-1) and (0 < ny <= h-1):
				if m[ny][nx] == 1:
					m[y+vy][x+vx] = 0	
					#枠の形を残すために端にきたら進行をストップ
					if (0 < nx < w-1) and (0 < ny < h-1):
						m[ny][nx] = 0
						root.append([nx, ny])
	return m

#showmaze : 与えられた迷路を表示する。
def showmaze(m):
	for y in range(len(m)):
		#空の文字列を用意し、１文字ずつ足していく。
		s=""
		for x in range(len(m[y])):
			#座標(x, y)に壁があるかどうかを判定する。
			if m[y][x] == 1:
				s = s + "#"
			else:
				s = s + " "
		print(s)
	return

def shuffle(a):
	#配列の要素数分だけ繰り返す。
	n = len(a)
	for k in range(n):
		#i, j: aの中のランダムな位置
		i = int(random.random()*n)
		j = int(random.random()*n)
		#a[i]とa[j]を入れ替える。
		a[i], a[j] = a[j], a[i]
	return a

width = int(sys.argv[1])
height = int(sys.argv[2])
m = genmaze(width, height)
showmaze(m)