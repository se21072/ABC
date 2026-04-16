S,A,B,X = map(int,input().split())
ans = 0
turn = 0
time = 0
for i in range(1,X + 1): #0-X s
    if(time == A+B):
        time = 0
    time = time + 1
    if(time >= 0 and time <= A):
        # print(time)
        ans = ans + S
        # print(ans)
    elif(time > A and time <= (A + B)):
        pass
        # print(str(time) + "None")

print(ans)