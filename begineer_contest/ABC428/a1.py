S,A,B,X = map(int,input().split())
ans = 0
for i in range(X):
    time = i %(A+B)
    if(time < A):
        ans = ans + S
    else:
        pass

print(ans)