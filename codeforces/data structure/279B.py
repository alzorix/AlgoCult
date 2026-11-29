import sys

data = sys.stdin.read().split()
n, t = int(data[0]), int(data[1])
a = list(map(int, data[2:2 + n]))

ans = 0
s = 0
l = 0
for r in range(n):
    s += a[r]
    while s > t:
        s -= a[l]
        l += 1
    ans = max(ans, r - l + 1)

print(ans)