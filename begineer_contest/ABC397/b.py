a = list(input())
insert_pos = 0
count  = 0
len = len(a)
for i in range(len):
    if(i % 2 == 0):
        if(a[i] == 'o'):
            a.insert(i,'i')
            print("insert" + str(insert_pos))
            count = count + 1
            len = len - 1
        else:
            insert_pos  = insert_pos + 1
    else:
        pass
    if(i % 2 == 1):
        if(a[i] == 'i'):
            a.insert(i,'o')
            print("insert" + str(insert_pos))
            count = count + 1
            len = len + 1
        else:
            insert_pos  = insert_pos + 1

print(count)
