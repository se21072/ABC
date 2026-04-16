def distancea(x, y, midx, midy):
    close = 0
    ris = []
    print("from distance", x, y)
    print("from distance middle", midx, midy)
    if abs(x - midx) < abs(y - midy):
        close = abs(x - midx)
        print(close)
        print("x is closer")
        x = abs(x - midx) - close
        y = abs(y - midy) - close
        close = close + y
        print(close)
        ris.append(close)
    else:
        close = abs(y - midy)
        print(close)
        print("y is closer")
        x = abs(x - midx) - close
        y = abs(y - midy) - close
        close = close + x
        print(close)
        ris.append(close)
    return close


N = int(input())
l1 = []
ris = []
middlepoints = []
distance = []
x = 0
y = 0
for i in range(N):
    a = list(map(int, input().split()))
    x = x + a[0]
    y = y + a[1]
    l1.append(a)
print("x sum ", x)
print("y sum ", y)
# middlepoints = [round(x/N), round(y/N)]]
min_r = min(p[0] for p in l1)
max_r = max(p[0] for p in l1)
min_c = min(p[1] for p in l1)
max_c = max(p[1] for p in l1)
middlepoints = [(min_r + max_r) // 2, (min_c + max_c) // 2]
print("l1 is", l1)
print("middlepoints is", middlepoints)
print(a[0], a[1])
print(middlepoints[0], middlepoints[1])
for i in range(N):
    a = l1[i]
    ret = distancea(a[0], a[1], middlepoints[0], middlepoints[1])
    # print(type(ris))
    ris.append(ret)
# ris = distancea(a[0],a[1],middlepoints[0],middlepoints[1])
print("ris is", ris)
print(max(ris))
