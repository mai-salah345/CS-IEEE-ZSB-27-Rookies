import sys
input = sys.stdin.readline

n = int(input())
bars = list(map(int, input().split()))

# مؤشر أليس من الشمال ومؤشر بوب من اليمين
left = 0
right = n - 1

alice_time = 0
bob_time = 0

while left <= right:
    # لو أليس مخلصة قبل بوب أو الاتنين وصلوا لنفس البار في نفس اللحظة، أليس تاخده
    if alice_time <= bob_time:
        alice_time += bars[left]
        left += 1
    else:
        bob_time += bars[right]
        right -= 1

# left هو عدد البارات اللي أليس خدتها، والباقي لبوب
print(left, n - left)