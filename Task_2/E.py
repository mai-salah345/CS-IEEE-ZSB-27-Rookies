import sys
input = sys.stdin.readline

n, k, q = map(int, input().split())

MAX_TEMP = 200002
diff = [0] * MAX_TEMP

for i in range(n):
    l, r = map(int, input().split())
    diff[l] += 1
    diff[r + 1] -= 1

recipes_count = []
for i in range(MAX_TEMP):
    if i == 0:
        recipes_count.append(diff[i])
    else:
        recipes_count.append(diff[i] + recipes_count[i - 1])

prefix = []
for i in range(MAX_TEMP):
    valid = 0
    if recipes_count[i] >= k:
        valid = 1

    if i == 0:
        prefix.append(valid)
    else:
        prefix.append(valid + prefix[i - 1])

for i in range(q):
    a, b = map(int, input().split())
    total = prefix[b] - prefix[a - 1]
    print(total)