loop = int(input())
a = []
len = []
for i in range(loop):
    sum = 0
    a = [int(x) for x in input().split()]
    # print(a)
    if a[0] == 1:
        len.append(a[1])
    elif a[0] == 2:
        len.pop(0)
    elif a[0] == 3:
        for i in range(a[1] - 1):
            sum = sum + len[i]
        print(sum)
    # print("len", len)
    # print("len[0]", len[0])
