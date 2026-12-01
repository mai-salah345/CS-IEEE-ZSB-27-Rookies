fin = open("bcount.in", "r")
fout = open("bcount.out", "w")

size, q = map(int, fin.readline().split())

lst = []
for i in range(size):
    num = int(fin.readline())
    lst.append(num)

prefix1 = []
prefix2 = []
prefix3 = []

for i in range(size):
    c1 = 0
    c2 = 0
    c3 = 0

    if lst[i] == 1:
        c1 = 1
    elif lst[i] == 2:
        c2 = 1
    else:
        c3 = 1

    if i == 0:
        prefix1.append(c1)
        prefix2.append(c2)
        prefix3.append(c3)
    else:
        prefix1.append(c1 + prefix1[i - 1])
        prefix2.append(c2 + prefix2[i - 1])
        prefix3.append(c3 + prefix3[i - 1])

for i in range(q):
    a, b = map(int, fin.readline().split())
    a -= 1
    b -= 1

    if a == 0:
        total1 = prefix1[b]
        total2 = prefix2[b]
        total3 = prefix3[b]
    else:
        total1 = prefix1[b] - prefix1[a - 1]
        total2 = prefix2[b] - prefix2[a - 1]
        total3 = prefix3[b] - prefix3[a - 1]

    fout.write(str(total1) + " " + str(total2) + " " + str(total3) + "\n")

fin.close()
fout.close()