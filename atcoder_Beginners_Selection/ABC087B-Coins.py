kazu_500 = int(input())
kazu_100 = int(input())
kazu_50 = int(input())
target = int(input())
count = 0
for i in range(kazu_500 + 1):
    for j in range(kazu_100 + 1):
        for k in range(kazu_50 + 1):
            if(500 * i + 100 * j + 50 * k == target):
                count += 1

print(count)