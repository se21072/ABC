N,A,B = map(int,input().split())
count = 0
for i in range(1,N+1):
    str_i = str(i)
    len1 = len(str_i)
    sum = 0
    for j in range(len1):
        sum = sum + int(str_i[j])
    if(sum >= A and sum <= B):
        # print(i)
        count += i

print(count)