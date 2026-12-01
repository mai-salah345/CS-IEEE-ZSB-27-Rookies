import math

size = int(input())
lst = list(map(int, input().split()))

prefix = []
for i in range(size):
    if i == 0:
        prefix.append(lst[i])
    else:
        prefix.append(math.gcd(lst[i], prefix[i - 1]))

suffix = [0] * size
for i in range(size - 1, -1, -1):
    if i == size - 1:
        suffix[i] = lst[i]
    else:
        suffix[i] = math.gcd(lst[i], suffix[i + 1])

max_gcd = 0
for i in range(size):
    if i == 0:
        current_gcd = suffix[1]
    elif i == size - 1:
        current_gcd = prefix[size - 2]
    else:
        current_gcd = math.gcd(prefix[i - 1], suffix[i + 1])

    if current_gcd > max_gcd:
        max_gcd = current_gcd

print(max_gcd)