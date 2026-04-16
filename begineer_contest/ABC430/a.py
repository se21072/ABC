A,B,C,D = map(int,input().split())

if(A <= C and B <= D):
    print("No")
elif(A > C):
    print("No")
else:
    print("Yes")