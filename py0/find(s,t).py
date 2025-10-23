
def find(s, t):
    # ある文字列に含まれる部分文字列を発見する
    n = len(t)
    for i in range(len(s) + 1 - n):
        if s[i:i+n] == t:
            return i
            #print("found", i)
            #break
        #elif i == 4:
            #print(-1)
    return -1
        

print(find("VACATION", "CAT"))  # 2
print(find("VACATION", "DOG"))  # -1
