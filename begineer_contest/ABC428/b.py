N,K = map(int,input().split())
S = input()
substringlist = []
for i in range(N-K+1):
    substringlist.append(S[i:i+K])

substringlist = list(set(substringlist))
dict = {i : 0 for i in substringlist}
# print(dict)
# print(substringlist)
for i in substringlist:
    for j in range(N-K+1):
        # print(i,S[j:j+K])
        if(i == S[j:j+K]):
            dict[i] = dict[i] + 1
            # print(dict)

print(max(dict.values()))
ans = [kv for kv in dict.items() if kv[1] == max(dict.values())]
ans.sort(key=lambda kv: kv[0])
# print(ans)
# print(ans[0])
# print(len(ans))
for i in range(len(ans)):
    print(ans[i][0],end = " ")

    #jishogata wakanai