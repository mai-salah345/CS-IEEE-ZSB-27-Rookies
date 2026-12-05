import sys
input = sys.stdin.readline

n, t = map(int, input().split())
machines = list(map(int, input().split()))

low = 1
high = min(machines) * t
ans = high

while low <= high:
    mid = (low + high) // 2

    # نحسب إجمالي المنتجات اللي كل الماكينات تقدر تطلعها في mid ثانية
    total_products = 0
    for k in machines:
        total_products += mid // k
        if total_products >= t:   # نوقف بدري أول ما نوصل للعدد المطلوب
            break

    if total_products >= t:
        ans = mid
        high = mid - 1
    else:
        low = mid + 1

print(ans)