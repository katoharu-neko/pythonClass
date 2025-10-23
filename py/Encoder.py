#encoder.py

a_code = 97
def encorder(plain, key):
    cipher = ""
    
    for p in plain:
        p_code = ord(p)
        if p_code != 32:
            p_diff = p_code - a_code 
            if 0 <= p_diff and p_diff < 26:
                if (p_diff % 2) == 0:
                    c_code = (p_diff - (key * 2)) % 26
                else:
                    c_code = (p_diff - (key * 4)) % 26
            c_code = c_code + a_code
        else:
            c_code = 32
        c = chr(c_code)
        cipher += c
    
    return cipher

key = int(input("key:"))
plain = input("plain:")
print(encorder(plain, key))
