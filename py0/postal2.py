import csv
with open("KEN_ALL_ROME.CSV", encoding="shift_jis") as fp:
    table = list(csv.reader(fp))
	
def h(key):
	return int(int(key)/100000)
	
k = 100
index = []
for i in range(k):
    index = index + [[]]
for row in table:
    key = row[0]
    value = row[1]+row[2]+row[3]
    i = h(key) % k
    a = index[i]
    a.append([key, value])
	
def lookup(index, key):
    k = len(index)
    i = h(key) % k
    a = index[i]
    for pair in a:
        k = pair[0]
        v = pair[1]
        if k == key:
            print(v)
            return
    print("not found")
    return
	
import sys
key = sys.argv[1]
lookup(index, key)