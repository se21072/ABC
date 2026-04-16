N, M, K = map(int, input().split())
c = [0] * (N + 1)
for _ in range(K):
    A, B = map(int, input().split())
    c[A] += 1
    if c[A] == M:
        print(A)

print(c)