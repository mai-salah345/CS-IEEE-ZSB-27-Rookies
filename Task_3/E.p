import sys
input = sys.stdin.readline

def find_closest_distance(towers, city):
    low = 0
    high = len(towers) - 1
    right_idx = len(towers)

    # نجيب أول برج على يمين أو عند المدينة (towers[mid] >= city)
    while low <= high:
        mid = (low + high) // 2
        if towers[mid] >= city:
            right_idx = mid
            high = mid - 1
        else:
            low = mid + 1

    min_dist = float('inf')

    # المسافة لأقرب برج على اليمين (لو موجود)
    if right_idx < len(towers):
        min_dist = min(min_dist, abs(towers[right_idx] - city))

    # المسافة لأقرب برج على الشمال (لو موجود)
    if right_idx > 0:
        min_dist = min(min_dist, abs(towers[right_idx - 1] - city))

    return min_dist

n, m = map(int, input().split())
cities = list(map(int, input().split()))
towers = list(map(int, input().split()))

max_r = 0
for city in cities:
    max_r = max(max_r, find_closest_distance(towers, city))

print(max_r)