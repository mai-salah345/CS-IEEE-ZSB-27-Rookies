import sys
input = sys.stdin.readline

t = int(input())

for _ in range(t):
    n = int(input())
    w = list(map(int, input().split()))

    left = 0
    right = n - 1
    alice_sum = 0
    bob_sum = 0
    ans = 0

    while left <= right:
        # اللي مجموع وزنه أقل ياخد البونبوناية اللي عليه الدور
        if alice_sum <= bob_sum:
            alice_sum += w[left]
            left += 1
        else:
            bob_sum += w[right]
            right -= 1

        # أول ما يتساووا في الوزن، نحدث أكبر عدد بونبوني وصلناله
        if alice_sum == bob_sum:
            ans = left + (n - 1 - right)

    print(ans)