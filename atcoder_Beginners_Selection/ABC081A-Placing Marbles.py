str = input()
len = len(str)
count = 0
for i in range(len):
    if(str[i] == '1'):
        count += 1
print(count)