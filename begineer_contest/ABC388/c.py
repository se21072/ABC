mochi = int(input())
size = []
a = list(map(int, input().split()))
size.append(a)
count = 0
# print(size[0])
# print(size[0][0])
for i in range(mochi):
	for j in range(i,mochi):
		if(size[0][i] <= (size[0][j] / 2)):
			count = count + 1
print(count)