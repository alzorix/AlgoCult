import sys
data = sys.stdin.buffer.read().split()
n = int(data[0])
v = list(map(int, data[1:1 + n]))
u = sorted(v)

p1 = [0] * (n + 1)
p2 = [0] * (n + 1)
for i in range(n):
    p1[i + 1] = p1[i] + v[i]
    p2[i + 1] = p2[i] + u[i]

m = int(data[1 + n])
pos = 2 + n
out = []
for _ in range(m):
    t = data[pos]
    l = int(data[pos + 1])
    r = int(data[pos + 2])
    pos += 3
    p = p1 if t == b'1' else p2
    out.append(p[r] - p[l - 1])
print("\n".join(map(str, out)))