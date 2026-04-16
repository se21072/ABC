len,c1,c2 = input().split()
target = input()
for i in range(int(len)):
	if(target[i] != c1):
		print(c2,end='')
	else:
		print(c1,end='')