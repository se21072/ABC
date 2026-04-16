N = int(input())
A = [1]
def f(x):
    total = 0
    for i in str(x):
        total = total + int(i)
    return total
for i in range(1,N+1):
    ans = 0
    for A0 in range(0,i):
        ans += f(A[A0])

    A.append(ans)

print(A[-1])
