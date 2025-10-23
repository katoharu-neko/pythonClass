def fact(n):
    print("fact", n)  #この文を入れると途中の様子が表示される。
    if n == 0:    # n が 0 の場合
        return 1
    else:         # それ以外
        return n * fact(n-1)
x = input("Please Input Number: ")
n = int(x)
print(fact(n))
