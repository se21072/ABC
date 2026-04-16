rate,dv = map(int,input().split())
if(dv == 1):
    if(rate >= 1600 and rate <= 2999):
        print("Yes")
    else:
        print("No")
else:
    if(rate >= 1200 and rate <= 2399):
        print("Yes")
    else:
        print("No")
