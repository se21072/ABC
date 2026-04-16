H,W,X,Y = map(int,input().split())
list = [['*']*H]*W
print(list)
for i in range(H):
	list[i] = input()
T = input()
print(type(T))
print(type(len(T)))
print(list)
X = X - 1
Y = Y - 1
count = 0
already = 0
A = H + 2
B = W + 2
already = [[0]*A]*B
# already = [[0] * H] * W
print(type(already[0][0]))
print(already)
for i in range(len(T)):
    if T[i] == "L":
        if list[X][Y - 1] != "#":
            print("aa")
            # if(list[X][Y - 1])
            Y = Y - 1
            if list[X][Y - 1] == "@":
                if(already[X][Y-1] == 0):
                    count += 1
                else:
                    pass
                already[X][Y - 1] = 1
        else:
            pass

    if T[i] == "R":
        if list[X][Y + 1] != "#":
            Y = Y + 1
            if list[X][Y+1] == "@":
                if already[X][Y + 1] == 0:
                    count += 1
                else:
                    pass
            already[X][Y + 1] = 1
        else:
            pass

    if T[i] == "D":
        if list[X + 1][Y] != "#":
            X = X + 1
            if list[X+1][Y] == "@":
                if already[X+1][Y] == 0:
                    count += 1
                else:
                    pass
                already[X+1][Y] = 1
        else:
            pass
    if T[i] == "U":
        if list[X-1][Y] != "#":
            X = X - 1
            if list[X-1][Y] == "@":
                if already[X-1][Y] == 0:
                    count += 1
                else:
                    pass
                already[X - 1][Y] = 1
        else:
            pass
    print(X+1,Y+1,count)
    print(already)

    # elif T[i] == "R":
    # 	if list[X][Y + 1] != "*":
    #         Y = Y + 1
    # 	else:
    #         pass

    # if T[i] == "D":
    # 	if list[X+1][Y] != "*":
    # 		X = X + 1
    # 	else:
    # 		pass

    # if T[i] == "U":
    # 	if list[X-1][Y] != "*":
    # 		X = X-1
    # 	else:
    # 		pass

    # else:
    # 	pass
