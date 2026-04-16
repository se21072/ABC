str = input()
count = 0
len = len(str)
for i in range(len):
    if(str[i] == '2'):
        count = count + 1
# print(count)
for j in range(count):
    print(2,end ="")