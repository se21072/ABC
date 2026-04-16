from collections import deque
import collections
N,M,K = map(int,input().split())
H = list(sorted(map(int,input().split())))
B = list(sorted(map(int,input().split())))

searchleft = 0
for i in range(len(H)):

    for j in range(searchleft, len(B)):
        if(H[i] <= B[j]):
            K = K - 1
            searchleft = j+1
            break
        else:
            pass

    if(K == 0):
        print("Yes")
        exit()
# print(H)
# print(H.popleft())
# print(H)
print("No")