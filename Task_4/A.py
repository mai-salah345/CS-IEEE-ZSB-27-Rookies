import sys
input = sys.stdin.readline

def binary_search(prefix, start_idx, max_time):
    low = start_idx
    high = len(prefix) - 1
    ans = start_idx - 1

    while low <= high:
        mid = (low + high) // 2
        if prefix[mid] <= max_time:
            ans = mid
            low = mid + 1
        else:
            high = mid - 1

    return ans

n, t = map(int, input().split())
books = list(map(int, input().split()))

# مجموع الوقت التراكمي للكتب
prefix = [0] * (n + 1)
for i in range(1, n + 1):
    prefix[i] = prefix[i - 1] + books[i - 1]

max_books = 0

# نجرب نبدأ من كل كتاب وندور على أبعد كتاب يكفّيه الوقت
for i in range(1, n + 1):
    target = prefix[i - 1] + t
    last_book = binary_search(prefix, i, target)
    max_books = max(max_books, last_book - i + 1)

print(max_books)