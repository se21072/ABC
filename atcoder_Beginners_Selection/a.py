count = 0
while(True):
    for i in range(10):
        if(count == 4):
            print(str(count) + "break")
            print(str(i))
            break
        count += 1
