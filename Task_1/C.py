n = int(input())

numbers = list( map(int , input().split() ))
numbers.sort()

count = 1
pre = numbers[0]

for i in numbers:
    if i != pre :
        count += 1

    pre = i
print(count)
