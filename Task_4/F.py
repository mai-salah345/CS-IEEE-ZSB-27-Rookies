import sys
input = sys.stdin.readline

n, x = map(int, input().split())
a = list(map(int, input().split()))

# نخزن (القيمة، المكان الأصلي من 1) عشان منضيعش الأماكن بعد الترتيب
arr = []
for i in range(n):
    arr.append((a[i], i + 1))

arr.sort()

left = 0
right = n - 1

while left < right:
    curr_sum = arr[left][0] + arr[right][0]

    if curr_sum == x:
        print(arr[left][1], arr[right][1])
        sys.exit()
    elif curr_sum < x:
        left += 1
    else:
        right -= 1

print("IMPOSSIBLE")