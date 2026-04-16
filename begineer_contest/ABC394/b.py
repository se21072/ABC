kazu = int(input())
list = []
sort_list = []
for i in range(kazu):
    list.append(input())
# print(list)
sort_list_r = sorted(list,key = len,reverse = True)
sort_list = sorted(list,key = len,reverse = False)
# print(sort_list)
# print(sort_list_r)
# print(sort_list_r[0])
count = 0
for i in sort_list:
    print(sort_list[count],end = "")
    count = count + 1
