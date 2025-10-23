import sys
import random
#genmaze : w×hの迷路を生成する。
def genmaze(w, h):
	m=[]
	for i in range(h):
		m.append([0]*w)
	#スタート座標の設定
	#枠から偶数だけ離れた位置に設定することで１マスだけの進行を減らす。
	x0 = int(random.random()*((w-2)//2))*2+1
	y0 = int(random.random()*((h-2)//2))*2+1
	root=[[x0, y0]]
	#ベクトルの設定(4つすすむ場合も考えて大きさが２にベクトルも加えた)
	#３つ目の要素は表示されるべき通路の情報
	vector = [[1, 0, 1], [0, 1, 2], [-1, 0, 1], [0, -1, 2], [2, 0, 1], [0, 2, 2], [-2, 0, 1], [0, -2, 2]]
	while 0 < len(root):
		#root中の座標を一つ取り出す。
		i = int(random.random()*len(root))
		p = root[i]
		x = p[0]
		y = p[1]
		del root[i]
		#ベクトルをシャッフルする。
		vector = shuffle(vector)
		for k in range(8):
			#進む方向のベクトルを取り出す。
			v = vector[k]
			vx = v[0]
			vy = v[1]
			#[vx, vy]の方向に伸ばせるかどうかをチェックする。
			nx = x+2*vx
			ny = y+2*vy
			if (0 <= nx <= w-1) and (0 <= ny <= h-1):
				#４つ進む場合
				if (vx == 2) or (vy == 2) or (vx == -2) or (vy == -2):
					#伸ばした先が壁かを判定する
					#+を通過すると孤立する部分が生じる
					#if (m[y+vy//2][x+vx//2] != v[2]) and (m[ny][nx] == 0):  のようにしても孤立部分はなくせる。しかし、行き止まりが+にならない可能性がある（ただしこのようにした方がクロスする部分は増える）
					if  (m[ny][nx] == 0) and (m[y+vy][x+vx] != 3):
						m[y+vy//2][x+vx//2] = v[2]				#１つ進んだ位置
						m[y+3*vy//2][x+3*vx//2] = v[2]		#３つ進んだ位置
						m[y+vy][x+vx] = v[2]						#２つ進んだ位置
						m[ny][nx] = 3
						root.append([nx, ny])
				#２つ進む場合
				elif m[ny][nx] == 0:
					m[y+vy][x+vx] = v[2]
					m[ny][nx] = 3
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
				s = s + "-"
			elif m[y][x] == 2:
				s = s + "|"
			elif m[y][x] == 3:
				s = s + "+"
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
