S = input()
reverseS = S[::-1]
reversed_word_list = ["maerd", "remaerd", "esare", "resare"]
# print(reverseS)
# print(reversed_word_list)
while(len(reverseS) >= 5):
    # print(reverseS)
    if(reverseS[0:5] == reversed_word_list[0] or reverseS[0:5] == reversed_word_list[2]):
        # print(5)
        reverseS = reverseS[5:]
        # print("after erased:" + reverseS)
    elif(reverseS[0:6] == reversed_word_list[3]):
        # print(6)
        reverseS = reverseS[6:]
        # print("after erased:" + reverseS)
    elif(reverseS[0:7] == reversed_word_list[1]):
        # print(7)
        reverseS = reverseS[7:]
        # print("after erased:" + reverseS)
    else:
        break

if(len(reverseS) == 0):
    print("YES")
else:
    print("NO")
