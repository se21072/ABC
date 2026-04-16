testcase_num = int(input())
ans = 0
for _ in range(testcase_num):
    ans = 0
    a,b,c = map(int, input().split())
    if(a > b and c > b):
        a = a-b
        c = c-b
        ans += b

        if(a >= c):
            sa = a-c
            ans += sa
            a= a- 2*sa
            c=c-sa
            ans += a//3 * 2
        elif(a < c):
            sa = c-a
            ans += sa
            c= c- 2*sa
            a=a-sa
        else:
            pass
        print(ans)
    else:
        min1= min(a,b,c)
        ans += min1
        print(ans)

