X = int(input())
N = int(input())

W = list(map(int,input().split()))
W_exist = [0] * (N+1)
# print(W_exist)
Q = int(input())
ans = X
# print(W)
for i in range(Q):
    query = int(input())
    if(W_exist[query - 1] == 0):
        W_exist[query - 1] = 1
        ans += W[query - 1]
    else:
        W_exist[query - 1] = 0
        ans -= W[query - 1]

    print(ans)
