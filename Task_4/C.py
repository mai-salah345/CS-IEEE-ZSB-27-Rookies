import sys
input = sys.stdin.readline

t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    # نعد تكرار كل رقم في الأراي كلها
    total_freq = [0] * (n + 1)
    for num in a:
        total_freq[num] += 1

    # لو أي رقم تكراره مبيقبلش القسمة على k، مستحيل نقسمهم بالتساوي
    possible = True
    max_allowed = [0] * (n + 1)
    for v in range(1, n + 1):
        if total_freq[v] % k != 0:
            possible = False
            break
        max_allowed[v] = total_freq[v] // k

    if not possible:
        print(0)
        continue

    # نعد كام subarray مفيش فيه أي رقم عدى الحد المسموح بيه للمجموعة الواحدة
    curr_freq = [0] * (n + 1)
    left = 0
    ans = 0

    for right in range(n):
        val = a[right]
        curr_freq[val] += 1

        # لو الرقم ده زاد عن حده في الـ window، نصغر من الشمال لحد ما يتظبط
        while curr_freq[val] > max_allowed[val]:
            curr_freq[a[left]] -= 1
            left += 1

        # كل البدايات من left لحد right بتعمل subarray سليم ينتهي عند right
        ans += (right - left + 1)

    print(ans)