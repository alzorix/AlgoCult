

n = int(input())
p = [0] + [int(input()) for _ in range(n)]

ans = 0
for i in range(1, n + 1):
    depth = 0
    v = i
    while v != -1:
        depth += 1
        v = p[v]
    ans = max(ans, depth)

print(ans)