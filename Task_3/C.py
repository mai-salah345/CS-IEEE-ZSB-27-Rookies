import sys

heads, bodies, robots = map(int, input().split())
H_weight = list(map(int, input().split()))
B_weight = list(map(int, input().split()))
H_weight.sort()
B_weight.sort()

# ناخد أتقل K أجسام (من آخر القائمة المرتبة)
heaviest_bodies = B_weight[bodies - robots:]

#اخف راس مع اخف جسم بعض ما شيلت الاجسام الخفيفه اللى فى الاول اللى ملهاش لازمه
for i in range(robots):
    if H_weight[i] > heaviest_bodies[i]:
        print("No")
        sys.exit()

print("Yes")