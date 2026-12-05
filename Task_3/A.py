#هو عايز اقل عدد من اسطر الكود ابدأ بيها بحيث اخلص العدد المطلوب منى قبل ما اروح فى النوم
n, k = map(int, input().split())  

low = 1
high = n
ans = n

while low <= high:
    mid = (low + high) // 2

    total = 0 #بنجمع فيه كل خطوه و نقارنه بعدين
    current = mid
    while current > 0:
        total += current
        current = current // k

    # نشوف الرقم ده كفى ولا لأ
    if total >= n:
        ans = mid          # لو الرقم نفع يبقى احنا تمام بس احنا عايزين اصغر رقم فهنرجع ندخل اللوب من تانى
        high = mid - 1
    else: #which means total<n so we need to start with a bigger number 
        low = mid + 1      # منفعش يبقى الرقم الصحيح اكبر منه 

print(ans)