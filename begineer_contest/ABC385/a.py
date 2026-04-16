a, b, c = map(int, input().split())
# print(a)
# print(b)
# print(c)
flag = 0

if a + b == c:
    flag = 1
elif a + c == b:
    flag = 1
elif b + c == a:
    flag = 1
elif a == b and b == c and a == c:
    flag = 1
else:
    pass

if(flag == 1):
    print("Yes")
else:
    print("No")
