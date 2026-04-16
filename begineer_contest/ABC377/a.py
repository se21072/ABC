str = input()
if(str[0] == 'A' and str[1] == 'B' and str[2] == 'C'):
    print("Yes")
elif(str[0] == 'A' and str[1] == 'C' and str[2] == 'B'):
    print("Yes")
elif(str[0] == 'B' and str[1] == 'A' and str[2] == 'C'):
    print("Yes")
elif(str[0] == 'B' and str[1] == 'C' and str[2] == 'A'):
    print("Yes")
elif(str[0] == 'C' and str[1] == 'A' and str[2] == 'B'):
    print("Yes")
elif(str[0] == 'C' and str[1] == 'B' and str[2] == 'A'):
    print("Yes")
else:
    print("No")
