kaz = int(input())
Alice = 0
Bob = 0
num = list(map(int,input().split()))
num_sorted = sorted(num,reverse=True)
# print(num_sorted)
for i in range(kaz):
    if(i % 2 == 0):
        Alice += num_sorted[i]
    else:
        Bob += num_sorted[i]
# print(Alice)
# print(Bob)
print(abs(Alice-Bob))
    