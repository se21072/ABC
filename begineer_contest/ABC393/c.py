a = list(map(int, input().split()))
N, M = a[0], a[1]
mat = {}
count = 0

# print(mat)
for i in range(M):
    b = list(map(int, input().split()))
    v1 = b[0]
    v2 = b[1]
    if v1 not in mat:
        mat[v1] = []
    if v2 not in mat:
        mat[v2] = []
    # print(mat)
    if v1 == v2:
        count += 1

    else:
        if v2 not in mat[v1]:
            mat[v1].append(v2)
            mat[v2].append(v1)
        else:
            count += 1
print(mat)
print(count)
