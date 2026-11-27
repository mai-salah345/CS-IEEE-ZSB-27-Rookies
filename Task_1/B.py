n = int(input())

total_sum = (n * (n +1) ) //2

sum1 = []
sum2 = []

if total_sum % 2 == 0:
    print("YES")
    target = total_sum //2

    for i in range(n,0,-1):
        if i <= target:
            sum1.append(i)
            target -= i
        else:
            sum2.append(i)

    print(len(sum1))
    print(*sum1)

    print(len(sum2))
    print(*sum2)
else :
    print("NO")





