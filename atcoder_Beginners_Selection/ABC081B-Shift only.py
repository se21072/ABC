kazu = int(input())
num = list(map(int,input().split()))
# print(num)
# odd_exist = False
count = 0
loop = 0
while(loop < 1000):
    odd_exist = False
    for i in num:
        if(i % 2 == 1):
            # print("break")
            odd_exist = True
            loop = 10000
        else:
            # print(i)
            pass
    if(odd_exist == False):
        count += 1
    else:
        pass
    num = [x / 2 for x in num]
print(count)