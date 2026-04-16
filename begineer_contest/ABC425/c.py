def sigma(l, r):
    ans = 0
    a = 0
    head = count % len1
    head1 = head
    # print(head)
    for i in range(r-l+1): #kaisuu
        head1 = (head + l - 1 + i) % len1
        # print("head1:",head1)
        ans += A[head1]
            
    return ans


ans = 0
pop = 0
tmp = []
N,Q = map(int,input().split())
A = list(map(int,input().split()))
len1 = len(A)
count = 0
for i in range(Q):
    queuelist = list(map(int,input().split()))
    # print(queuelist)
    if(queuelist[0] == 1):
        count += queuelist[1]
        # print(A)
    elif(queuelist[0] == 2):
        Ans = sigma(queuelist[1],queuelist[2])
        print("ans",Ans)
