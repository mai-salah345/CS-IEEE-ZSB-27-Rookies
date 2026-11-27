# size = int(input())
# numbers = list( map(int , input().split()) )

# ans = []
# ans.append(0)
# for i in range(1,len(numbers)):
#     if numbers[i] > numbers[i-1]:
#         ans.append(i)
#     else:
#         for j in range(i-1,-1,-1):
#             if numbers[i] > numbers[j]:
#                     ans.append(j+1)
#                     break
#             elif j==0:
#                 ans.append(0)

# print(*ans)

size = int(input())
numbers = list(map(int, input().split()))

ans = []
stack = [] 

for i in range(size):
    while stack and numbers[stack[-1]] >= numbers[i]:    #stack[-1] is the last element in the stack
        stack.pop()
    
    if not stack:
        ans.append(0)
    else:
        ans.append(stack[-1] + 1)  #index +1
    
    stack.append(i)  #بنخزن فى الاستاك الانديكس بتاع الرقم الاقل

print(*ans)

