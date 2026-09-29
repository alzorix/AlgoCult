import heapq,sys
data = sys.stdin.read().split()
n, m = int(data[0]), int(data[1])
g = [[] for _ in range(n + 1)]
idx = 2
for _ in range(m):
    a, b, w = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
    idx += 3
    g[a].append((b, w))
    g[b].append((a, w))

INF = float('inf')
dist = [INF] * (n + 1)
parent = [-1] * (n + 1)
dist[1] = 0
pq = [(0, 1)]
while pq:
    d, u = heapq.heappop(pq)
    if d > dist[u]:
        continue
    for v, w in g[u]:
        nd = d + w
        if nd < dist[v]:
            dist[v] = nd
            parent[v] = u
            heapq.heappush(pq, (nd, v))

if dist[n] == INF:
    print(-1)
    exit()
path = []
v = n
while v != -1:
    path.append(v)
    v = parent[v]
print(' '.join(map(str, reversed(path))))