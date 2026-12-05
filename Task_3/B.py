def binary_search(arr, key):
    low = 0
    high = len(arr) - 1
    ans = -1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] <= key:
            ans = mid          # المحل ده نقدر نشتري منه، نشوف لو في أغلى منه لسه في حدود فلوسنا
            low = mid + 1
        else:
            high = mid - 1     # السعر أغلى من فلوسنا، نرجع للأسعار الأرخص

    return ans + 1             #  عشان الترقيم بيبدأ من 0 


# number of shops
n = int(input())

# price of the drink in each shop
prices = list(map(int, input().split()))

# number of days
q = int(input())

prices.sort()

for i in range(q):
    # number of coins
    m = int(input())
    x = binary_search(prices, m)
    print(x)