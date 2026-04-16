N = int(input())
ans = 0
i = 0
tmp = 0
for i in range(1,N+1):
    if i % 2 == 1:
        tmp += i ** 3
        tmp *= -1
        ans += tmp
        tmp = 0
    else:
        ans += i ** 3
print(ans)