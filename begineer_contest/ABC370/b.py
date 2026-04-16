N = int(input())
list1 = []
for i in range(N):
    list1.append(list(map(int,input().split())))

transformed = 1
# print(transformed)
for i in range(1,N+1):
    if(transformed >= i):
        transformed = list1[transformed-1][i-1]
    else:
        transformed = list1[i-1][transformed-1]

    # print(transformed)/

print(transformed)