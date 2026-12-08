import sys
input = sys.stdin.readline

n, x = map(int, input().split())
a = list(map(int, input().split()))

left = 0
curr_sum = 0
ans = 0

for right in range(n):
    curr_sum += a[right]

    # لو المجموع زاد عن x، نصغر من الشمال
    while curr_sum > x and left <= right:
        curr_sum -= a[left]
        left += 1

    # لو المجموع ساوى x بالظبط، نزود العداد
    if curr_sum == x:
        ans += 1

print(ans)