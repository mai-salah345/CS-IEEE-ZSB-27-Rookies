string = input()

current_count = 0
max_count = 0
char =""

for i in string:
    
    if i == char :
        current_count += 1
    else :
        current_count = 1

    char = i
    if current_count > max_count:
                max_count = current_count    
    

print(max_count)


