N = int(input())
it,ix,iy = 0,0,0
answerflag = False
for i in range(N):
    t,x,y = map(int,input().split())
    dt = t-it
    dx = abs(x-ix)
    dy = abs(y-iy)
    if((dx+dy) % 2 != dt % 2 or dx+dy > dt):
        answerflag = False
        break
    else:
        answerflag = True
    it,ix,iy = t,x,y

print("Yes" if answerflag else "No")