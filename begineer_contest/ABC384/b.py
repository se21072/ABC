N,R = input().split()
DA = []
for _ in range(int(N)):
    a = list(map(int, input().split()))
    DA.append(a)
R = int(R)

for i in range(int(N)):
    if(DA[i][0] == 1):
    	if(1600 <= R  and 2799 >= R):
            R = R + DA[i][1]
    elif(1200 <= R  and 2399 >= R):
            R = R + DA[i][1]
# print(A[0][0])
print(R)