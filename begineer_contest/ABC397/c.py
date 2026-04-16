import collections
N = int(input())
list1 = list(map(int,input().split()))
# print(N)
# print(list1)
# print(list1[:0])
# print(list1[:1])
# print(list1[:2])
# print(list1[2:])
summax = 1
# for i in range(N-1):
#     shurui0 = list1[:i+1]
#     set0 = set(shurui0)
#     len0 = len(set0)
#     shurui1 = list1[i+1:]
#     set1 = set(shurui1)
#     len1 = len(set1)
#     if(summax <= len0 + len1):
#         summax = len0 + len1


set0 = set()
set1 = set()
kigen = 1
for i in range(N):
    if(kigen > i):
        set0.add(list[i])
    else:
        set1.add(list[i])
    summax = max(len(set0) +  len(set1),summax)
    print(summax)
    

print(summax)