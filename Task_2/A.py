size, q = map(int, input().split())
lst = list( map(int , input().split() ))

prefix = []
for i in range(size):
    if i == 0:
        prefix.append( lst[i])
    else:
        prefix.append( lst[i] + prefix[i-1] )

for i in range(q):
    a, b = map(int, input().split())
    a -= 1
    b -= 1

    if a==0 :
        total = prefix[b]
    else:
        total = prefix[b] - prefix[a-1]
    print(total)

# 8 4
# 1 2 3 4  5  6  7  8  index
# 3 2 4 5  1  1  5  3
# 3 5 9 14 15 16 21 24
# 2 4     11        
# 5 6     2
# 1 8     24
# 3 3     4
