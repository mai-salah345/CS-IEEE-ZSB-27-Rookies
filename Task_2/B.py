test_cases = int(input())

for i in range(test_cases):
    size, q = map(int, input().split())
    lst = list(map(int, input().split()))

    prefix = []
    for i in range(size):
        if i == 0:
            prefix.append( lst[i])
        else:
            prefix.append( lst[i] + prefix[i-1] )

            
    for j in range(q):
        l,r,k = map(int, input().split())

        numbers_changed = r-l+1
        l -= 1
        r -= 1
        subTotal = k*numbers_changed

        if l == 0:
            old_range_sum = prefix[r]
        else:
            old_range_sum = prefix[r] - prefix[l - 1]

        total = prefix[size-1] - old_range_sum + subTotal

        if total % 2 == 0:
            print("NO")
        else:
            print("YES")


    
        

