# myhukugo.py
# 解読プログラム
# 入力: 暗号文の文字列
# 出力: 復号した平文

# 平文を暗号化するサブルーチン
# dec(秘密鍵 k, 暗号文 c) = 平文 m
def dec(k, c):
    code_a = 97                # 文字 a の文字コード
    kosu = 26                  # 英字アルファベットの数
    leng = len(angobun)# 文字列の長さ
    a = [0]*(leng)
    for i in range(leng):
        x = ord(angobun[i])
        a[i] = x   # 文字列から文字コードの配列へ変換
    b = [0]*(leng)        # 暗号文（のコード）格納用配列
    for j in range(leng-1):
        code = a[i]                 # i 文字目のコードを得る
        sa = code - code_a          # 文字 a からの差分
        if 0 <= sa and sa <kosu:
            if (sa % 2) == 0:
                sa = (sa - (k * 2)) % kosu
            else:
                sa = (sa - (k * 4)) % kosu
        b[j] = sa + code_a
    m =               # コードの配列を文字列に直す
    return m
# サブルーチン dec （終）

##### プログラム本文 #####
# 入力と準備
code_a = 97                # 文字 a の文字コード
kosu = 26                  # 英字アルファベットの数
angobun = input("ango:")      # 暗号文を入力（注：入力文字列から改行を除去）
leng = len(angobun)   # 暗号文の長さを leng に格納

hindo = [0]*kosu # 頻度配列の準備

# 頻度配列の作成
for i in range(leng-1):
    code = a[i]              # i 文字目のコードを得る
    sa = code - code_a       # 文字 a からの差分
    if 0 <= sa and sa < kosu:
        hindo[sa] = hindo[sa] + 1
print(hindo)  ## 確認用

# 最頻文字の位置（差分）の確定
max = 0
maxj = -1
for j in range(kosu-1):
    if max <= hindo[j]:
        max = hindo[j]
        maxj = j
print(max, maxj)  ## 確認用
k = (maxj - 4) % kosu                     # maxj から暗号鍵を求める
hirabun = dec(k, angobun)  # この暗号鍵で平文に変換
print(hirabun)              # 解読平文を出力
