N = int(input())
A = list(map(int, input().split()))
count = 0
flag = False
flag1 = True
numlist = [i for i in range(1, N + 1)]
# print(numlist)

for i in range(N):
    # print(str(i) + ": " + str(A[i]))
    if A[i] == -1:
        count += 1
    else:
        if A[i] in numlist:
            numlist.remove(A[i])
            flag1 = True
        else:
            # print("NO")
            flag1 = False

len1 = len(numlist)  # consider 0
# print(numlist)
# print(len1)
if count <= len1:
    flag = True
    # print("YES")

if flag and flag1:
    print("Yes")
    anslist = []
    for i in range(N):
        if A[i] == -1:
            a = numlist.pop()
            anslist.append(a)
        else:
            anslist.append(A[i])
    print(*anslist)
else:
    print("No")
