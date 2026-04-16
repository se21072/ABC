import itertools
point = []
for _ in range(1):
    a = list(map(int, input().split()))
    point.append(a)

name = [
    ["A", int(0)],
    ["B", int(0)],
    ["C", int(0)],
    ["D", int(0)],
    ["E", int(0)],
    ["AB", int(0)],
    ["AC", int(0)],
    ["BC", int(0)],
    ["AD", int(0)],
    ["BD", int(0)],
    ["AE", int(0)],
    ["CD", int(0)],
    ["BE", int(0)],
    ["CE", int(0)],
    ["DE", int(0)],
    ["ABC", int(0)],
    ["ABD", int(0)],
    ["ACD", int(0)],
    ["ABE", int(0)],
    ["BCD", int(0)],
    ["ACE", int(0)],
    ["BCE", int(0)],
    ["ADE", int(0)],
    ["BDE", int(0)],
    ["CDE", int(0)],
    ["ABCD", int(0)],
    ["ABCE", int(0)],
    ["ABDE", int(0)],
    ["ACDE", int(0)],
    ["BCDE", int(0)],
    ["ABCDE", int(0)],
]
# print(name[0])
# print(point[0][1])
for i in range(31):
	if 'A' in name[i][0]:
		name[i][1] = int(name[i][1]) + point[0][0]
	if 'B' in name[i][0]:
		name[i][1] = int(name[i][1]) + point[0][1]
	if 'C' in name[i][0]:
		name[i][1] = int(name[i][1]) + point[0][2]
	if 'D' in name[i][0]:
		name[i][1] = int(name[i][1]) + point[0][3]
	if 'E' in name[i][0]:
		name[i][1] = int(name[i][1]) + point[0][4]
# print(sorted(name,key = lambda name:name[1],reverse=True))
name.sort(key=lambda name: name[1], reverse=True)
# print(name)
# print(name[0][0])
# print(name[0][1])
# print(name[1][0])
for i in range(31):
	if(i <= 30):
		if (name[i][1] == name[i + 1][1]):
			if(name[i][0] > name[i + 1][0]):
				name[i + 1][0], name[i][0] = name[i][0], name[i+1][0]
	print(name[i][0])
