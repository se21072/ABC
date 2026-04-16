# python
a = [[] for _ in range(3)]
b = [[]] * 3

print([id(x) for x in a])  # 3つとも異なる id
print([id(x) for x in b])  # 3つとも同じ id

a[0].append(1)
b[0].append(2)
print(a)  # -> [[1], [], []]
print(b)  # -> [[2], [2], [2]]  同じオブジェクトが共有されているため