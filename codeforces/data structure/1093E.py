import sys
from operator import itemgetter


class Node:
    __slots__ = ("point", "axis", "left", "right", "parent",
                 "size", "lx", "hx", "ly", "hy")

    def __init__(self, point, axis, parent=None):
        self.point = point
        self.axis = axis
        self.left = None
        self.right = None
        self.parent = parent
        self.size = 1
        self.lx = self.hx = point[0]
        self.ly = self.hy = point[1]


class KDTree:
    REBUILD_EVERY = 1000

    def __init__(self, pts):
        self.node_of = [None] * (len(pts) + 1)
        self.updates = 0
        self.root = self._build(list(pts), 0, None)

    def _build(self, pts, depth, parent):
        axis = depth & 1
        pts.sort(key=itemgetter(axis))
        mid = len(pts) >> 1
        x, y, v = pts[mid]
        node = Node((x, y), axis, parent)
        self.node_of[v] = node
        if mid > 0:
            node.left = self._build(pts[:mid], depth + 1, node)
        if mid + 1 < len(pts):
            node.right = self._build(pts[mid + 1:], depth + 1, node)
        self._pull(node)
        return node

    @staticmethod
    def _pull(node):
        x, y = node.point
        size = 1
        lx = hx = x
        ly = hy = y
        c = node.left
        if c is not None:
            size += c.size
            if c.lx < lx: lx = c.lx
            if c.hx > hx: hx = c.hx
            if c.ly < ly: ly = c.ly
            if c.hy > hy: hy = c.hy
        c = node.right
        if c is not None:
            size += c.size
            if c.lx < lx: lx = c.lx
            if c.hx > hx: hx = c.hx
            if c.ly < ly: ly = c.ly
            if c.hy > hy: hy = c.hy
        node.size = size
        node.lx = lx
        node.hx = hx
        node.ly = ly
        node.hy = hy

    def move(self, v, new_y):
        node = self.node_of[v]
        node.point = (node.point[0], new_y)
        while node is not None:
            self._pull(node)
            node = node.parent

    def tick(self):
        self.updates += 1
        if self.updates >= self.REBUILD_EVERY:
            self.updates = 0
            pts = []
            for v in range(1, len(self.node_of)):
                x, y = self.node_of[v].point
                pts.append((x, y, v))
            self.root = self._build(pts, 0, None)


    def count(self, la, ra, lb, rb):
        cnt = 0
        stack = [self.root]
        while stack:
            node = stack.pop()
            if node.hx < la or node.lx > ra or node.hy < lb or node.ly > rb:
                continue  # прямоугольник поддерева не пересекается с запросом
            if la <= node.lx and node.hx <= ra and lb <= node.ly and node.hy <= rb:
                cnt += node.size  # поддерево целиком внутри
                continue
            x, y = node.point
            if la <= x <= ra and lb <= y <= rb:
                cnt += 1
            if node.left is not None:
                stack.append(node.left)
            if node.right is not None:
                stack.append(node.right)
        return cnt



data = sys.stdin.buffer.read().split()
n = int(data[0])
m = int(data[1])

pa = [0] * (n + 1)
pb = [0] * (n + 1)
b = [0] * (n + 1)
for i in range(n):
    pa[int(data[2 + i])] = i + 1
for i in range(n):
    v = int(data[2 + n + i])
    b[i + 1] = v
    pb[v] = i + 1

sys.setrecursionlimit(10000)
tree = KDTree([(pa[v], pb[v], v) for v in range(1, n + 1)])

out = []
pos = 2 + 2 * n
for _ in range(m):
        if data[pos] == b"1":
            la = int(data[pos + 1])
            ra = int(data[pos + 2])
            lb = int(data[pos + 3])
            rb = int(data[pos + 4])
            pos += 5
            out.append(tree.count(la, ra, lb, rb))
        else:
            x = int(data[pos + 1])
            y = int(data[pos + 2])
            pos += 3
            u = b[x]
            w = b[y]
            b[x] = w
            b[y] = u
            tree.move(u, y)
            tree.move(w, x)
            tree.tick()

sys.stdout.write("\n".join(map(str, out)) + "\n")