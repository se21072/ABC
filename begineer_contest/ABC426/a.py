X,Y = input().split()
if(X == "Ocelot"):
    X = 1
elif(X == "Serval"):
    X = 2
else:
    X = 3

if Y == "Ocelot":
    Y = 1
elif Y == "Serval":
    Y = 2
else:
    Y = 3
Ocelot = 1
Serval = 2
Lynx = 3
# print(X,Y)

if(Y - X <= 0):
    print("Yes")
else:
    print("No")
