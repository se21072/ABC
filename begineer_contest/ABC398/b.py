def remove_duplicates(lst):
    return list(set(lst))


list1 = list(map(int,input().split()))
# print(list1)
list_sorted = sorted(list1)
# print(list_sorted)
count = []
for i in range(7):
    count.append(list_sorted.count(list_sorted[i]))
# print(count)
unique_count = remove_duplicates(count)
# print(unique_count)
unique_count_reverse = sorted(unique_count,reverse = True)
# print(unique_count_reverse)
len1 = len(unique_count_reverse)
if(len1 == 1):
    print("No")
else:
    pass

if(len1 != 1):
    if(unique_count_reverse[0] >= 3 and unique_count_reverse[1] >= 2):
        print("Yes")
    else:
        print("No")
