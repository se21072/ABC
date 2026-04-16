maisuu,total = map(int,input().split())
k10000 = 0
k5000 = 0
k1000 = 0
ans10000 = -1
ans5000 = -1
ans1000 = -1
patturn = []
#first,think about 1000yen level
level1000 = total % 10000 #show 1000yenlevel
# total = total - level1000 * 1000 #later,calcurate 1000yen level,so substract level1000 from total
# print(level1000)
patturn.append(level1000//1000)
if(level1000 >= 5000):
    patturn.append((level1000 - 5000) // 1000)

patturn.append(0)
# print(patturn) #num of 1000yen per 1000level


for i in patturn:
    for j in range(maisuu+1): #10000 if maisuu 4,wanna think 0,1,2,3,4 so,range +1
        for k in range(maisuu+1): #5000
            total_cp = total
            maisuu_cp = maisuu
            maisuu_cp -= i
            total_cp -= i*1000

            total_cp -= j*10000
            maisuu_cp -= j

            total_cp -= k*5000
            maisuu_cp -= k

            i += maisuu_cp #i,j,k de amatta maisuu convert to 1000yen
            total_cp -= maisuu_cp*1000
            maisuu_cp -= maisuu_cp
            if(total_cp == 0 and maisuu_cp == 0):
                # print("1000:" + str(i) + " 5000:" + str(k) + " 10000:" + str(j))
                if(j >= 0 and k >= 0 and i >= 0):
                    ans10000 = j
                    ans5000 = k
                    ans1000 = i
if(ans1000 >= -1):
    print(ans10000,ans5000,ans1000)
else:
    print("-1 -1 -1")



