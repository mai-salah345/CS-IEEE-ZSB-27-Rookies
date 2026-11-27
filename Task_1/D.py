# first = list( map(int , input().split() ))
# size = first[0]
# target = first[1]

# numbers = list( map(int , input().split() ))

# seen = {}
# for i in range(size):
#     num = numbers[i]
#     needed = target - num
#     if needed in seen :
#         print(seen[needed] , i+1 )
#         exit()
#     else :
#         seen[num] = i+1
# print("IMPOSSIBLE")


first = list(map(int, input().split()))
size = first[0]
target = first[1]

numbers = list(map(int, input().split()))  #[2, 7, 5, 1]

pairs = []
for i in range(size):
    pairs.append((numbers[i], i + 1))  #(2, 1), (7, 2), (5, 3), (1, 4)]

pairs.sort()            #[(1, 4), (2, 1), (5, 3), (7, 2)]

left = 0
right = size - 1

while left < right:
    current_sum = pairs[left][0] + pairs[right][0]
    
    if current_sum == target:
        print(pairs[left][1], pairs[right][1])
        exit()
    elif current_sum < target:
        left += 1
    else:
        right -= 1

print("IMPOSSIBLE")

