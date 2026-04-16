N, M = map(int, input().split())
# initialize adjacency list: create N+1 independent empty lists (1-indexed)
edge = [[] for _ in range(N + 1)]
color = [[] for _ in range(N + 1)]
for i in range(M):
    edge1,edge2 = map(int,input().split())
    edge[edge1].append(edge2)
    edge[edge2].append(edge1)

print(edge)

#tochuumade
