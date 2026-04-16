num,target = map(int,input().split())
A = list(map(int, input().split()))
targetlist = []
for i in range(1,target+1):
    targetlist.append(i)

# for _ in range(100):
# print(targetlist)
# print(A)
count = 0
while(1):
    # print(A)
    if(len(set(A)) != target):
        print(count)
        break
    else:
        A.pop(-1)
        count = count + 1
        # print("countup")
# if A in targetlist:
# print("ee")
