a = input()
L = len(a)

# print(a)
# print(L)

removeL = (L + 1) // 2
print(a[:removeL-1],end='')
print(a[removeL:])