list = []
kaz = int(input())
step = 0
lastplaced = 1000
for i in range(kaz):
    list.append(int(input()))
sorted_list = sorted(list,reverse=True)
# print(sorted_list)
for i in sorted_list:
    if(lastplaced > i):
        lastplaced = i
        step += 1
    else:
        pass

print(step)