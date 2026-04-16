def search_WA(string):
    # print(string)
    # print("replaced")
    string1 = string
    len1 = len(string1)
    founded = 0
    for i in range(0,len(string)-1):
        if(founded == 0):
            if(string1[i] == "W" and string1[i+1] == "A"):
                string1 = list(string1)
                string1[i] = "A"
                string1[i+1] = "C"
                string1 = "".join(string1)
                founded = 1
    if(string1 != string):
        # print(replace_str)
        return string1
    else:
        return 0

str = input()
result = str
kekka = str
while(1):
    result = search_WA(result)
    if(result != 0):
        result = result
        kekka = result
    else:
        print(kekka)
        break

