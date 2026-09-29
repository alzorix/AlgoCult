import random

def hashes(s, P, M):
    n = len(s)
    h = [0] * (n + 1)
    pw = [1] * (n + 1)
    for i in range(n):
        h[i + 1] = (h[i] * P + ord(s[i])) % M
        pw[i + 1] = pw[i] * P % M
    res = []
    for i in range(n - 1):
        L = n - i - 2
        right = h[n] - h[i + 2] * pw[L]
        res.append((h[i] * pw[L] + right) % M)
    return res

P = random.randint(300, 10**9)
for _ in range(int(input())):
    n = int(input())
    s = input()
    a = hashes(s, P, 10**9 + 7)
    b = hashes(s, P, 998244353)
    print(len(set(zip(a, b))))
