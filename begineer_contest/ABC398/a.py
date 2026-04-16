N = int(input())
if(N % 2 == 1):
    for i in range( (N-1) // 2):
        print('-',end = "")
    print("=", end="")
    for i in range((N - 1) // 2):
        print("-", end="")
else:
    for i in range((N-2) // 2):
        print("-", end="")
    print("==", end="")
    for i in range((N - 2) // 2):
        print("-", end="")
