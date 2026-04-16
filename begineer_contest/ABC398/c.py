from collections import Counter
def remove_duplicates(lst):
    return list(set(lst))

N = int(input())
list1 = list(map(int,input().split()))
# print(N)
# print(list1)
counter = Counter(list1)
unique_list = [k for k,v in counter.items() if v == 1]
unique_list_sorted = sorted(unique_list,reverse = True)
# print(unique_list)
# print(unique_list_sorted)
if(len(unique_list_sorted) == 0):
    print("-1")
else:
    pass

if(len(unique_list_sorted) >= 1):
    print(list1.index(unique_list_sorted[0]) + 1)

