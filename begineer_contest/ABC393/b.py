string = input()
a = len(string) - 1
increments = 1
count = 0
while(1):
    for j in range(a):
        if j + 2 * increments <= a:
            if (string[j] == "A" and string[j + increments] == "B" and string[j + 2 * increments] == "C"):
                count += 1
    increments += 1
    if(a/2 < increments):
        break
print(count)
