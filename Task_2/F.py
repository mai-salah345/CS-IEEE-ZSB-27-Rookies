import sys
input = sys.stdin.readline

size = int(input())
lst = list(map(int, input().split()))
sorted_lst = sorted(lst)

prefix1 = []
for i in range(size):
    if i == 0:
        prefix1.append(lst[i])
    else:
        prefix1.append(lst[i] + prefix1[i - 1])

prefix2 = []
for i in range(size):
    if i == 0:
        prefix2.append(sorted_lst[i])
    else:
        prefix2.append(sorted_lst[i] + prefix2[i - 1])

m = int(input())
for i in range(m):
    q_type, l, r = map(int, input().split())
    l -= 1
    r -= 1

    if q_type == 1:
        if l == 0:
            total = prefix1[r]
        else:
            total = prefix1[r] - prefix1[l - 1]
    else:
        if l == 0:
            total = prefix2[r]
        else:
            total = prefix2[r] - prefix2[l - 1]

    print(total)