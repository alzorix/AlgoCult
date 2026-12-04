import sys


class XorOrTree:
    def __init__(self, n, values):
        self.n = n
        self.size = 2 ** n
        self.t = [0] * (2 * self.size)
        self.t[self.size:] = values
        self._build()

    @staticmethod
    def _combine(level, x, y):
        return (x | y) if level % 2 == 1 else (x ^ y)

    def _build(self):
        length = self.size // 2
        for level in range(1, self.n + 1):
            for i in range(length, 2 * length):
                self.t[i] = self._combine(level, self.t[2 * i], self.t[2 * i + 1])
            length //= 2

    def update(self, pos, value):
        i = self.size + pos - 1
        self.t[i] = value
        level = 1
        i //= 2
        while i >= 1:
            self.t[i] = self._combine(level, self.t[2 * i], self.t[2 * i + 1])
            i //= 2
            level += 1

    @property
    def root(self):
        return self.t[1]


data = sys.stdin.buffer.read().split()
n, m = int(data[0]), int(data[1])
size = 2 ** n

values = list(map(int, data[2:2 + size]))
tree = XorOrTree(n, values)

out = []
pos = 2 + size
for _ in range(m):
    p = int(data[pos])
    b = int(data[pos + 1])
    pos += 2
    tree.update(p, b)
    out.append(tree.root)

sys.stdout.write("\n".join(map(str, out)) + "\n")


