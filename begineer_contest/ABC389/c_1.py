q = int(input())
l = 0
list1 = []

index = 0
levindex = 0
offset = 0
for i in range(q):
    tmp = list(map(int, input().split()))
    if len(tmp) == 1:
        t = 2
    else:
        t, x = tmp[0], tmp[1]
    if t == 1:
        list1.append([index, x])
        index += x
    elif t == 2:
        ll = list1[l]
        levindex += ll[1]
        offset += 1
        l += 1
    else:
        print(list1[x + offset - 1][0] - levindex)
