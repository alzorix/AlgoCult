import sys
data = sys.stdin.buffer.read().split()
it = iter(map(int, data))
out = []
for _ in range(next(it)):
    n, m = next(it), next(it) # колво вершин и ребер соотв
    g = [[] for _ in range(n + 1)]
    for _ in range(m):
        u, v = next(it), next(it)
        g[u].append(v)
        g[v].append(u) #ребра
    d = [-1] * (n + 1)
    d[1] = 0
    order = [1]
    for v in order:
        for u in g[v]:
            if d[u] < 0:
                d[u] = d[v] + 1
                order.append(u)
    p = 0 if sum(x % 2 == 0 for x in d[1:]) <= n // 2 else 1
    ans = [v for v in range(1, n + 1) if d[v] % 2 == p]
    out.append(f"{len(ans)}\n{' '.join(map(str, ans))}")
print('\n'.join(out))