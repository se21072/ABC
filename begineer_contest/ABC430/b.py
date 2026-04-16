N,M = map(int,input().split())

S = []
for i in range(N):
    S.append(list(input()))
ans = []

print(S)
print(S[0])
print(S[0][0])

tmp = []
for i in range(N-M+1):
    for j in range(N-M+1):
        tmp = []
        for k in range(N-M+1):
            if(j+k < N):
                tmp.extend(S[j+k][i:i+M])

            if(k == N-M):
                ans.append(tmp)
                print("ans appended is", tmp)
                print(ans)

ans1 = []
print(ans[0])
print(*ans[0])
print(len(ans))
for i in range(len(ans)):
    st = ''
    for j in range(len(ans)):
        st = st + str(ans[i][j])
        if(j == len(ans)-1):
            ans1.append(st)
print(set(ans1))
print(len(set(ans1)))