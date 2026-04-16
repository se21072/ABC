from collections import Counter
S=input()
dist = Counter(S)
print(min(dist,key = dist.get))