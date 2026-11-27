initial_W = int(input())
num_of_types = int(input())
w_of_each_type = list(map(int , input().split()) )
queries = int(input())

parts = []

for i in range(queries):
    part = int(input())
    if part in parts:
        initial_W -= w_of_each_type[part-1]
        print(initial_W)
        parts.remove(part)
    else:
        parts.append(part)
        initial_W += w_of_each_type[part-1]
        print(initial_W)


# 31
# 4
# 15 92 65 35
# 4
# 3
# 1
# 4
# 1

