querynum = int(input())
list1 = []
for i in range(querynum):
    a = list(map(int, input().split()))
    if(a[0] == 1):
        list1.append(a[1])
        # print(list1)
    elif(a[0] == 2):
        list1.sort(reverse=True)
        # print(list1)
        pop = list1.pop()
        print(pop)
