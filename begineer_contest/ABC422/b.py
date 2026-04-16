H, W = map(int, input().split())
list1 = []
list1.append(["."] * (W+2))
# print("list1",list1)
kekka = True
for i in range(H):
    a = list(input())
    a.insert(0,".")
    a.append(".")
    list1.append(a)
list1.append(["."] * (W+2))
# for i in range(H+2):
    # print("list1",list1[i])
for i in range(1,H+1):
    for j in range(1,W+1):
        count = 0
        if(list1[i][j] == "#"):
            # print(i,j)
            if(list1[i - 1][j] == "#"):
                count += 1
            if list1[i + 1][j] == "#":
                count += 1
            if list1[i][j - 1] == "#":
                count += 1
            if list1[i][j + 1] == "#":
                count += 1
            if(count != 2) and (count != 4):
                kekka = False
                break

if(kekka):
    print("Yes")
else:
    print("No")
