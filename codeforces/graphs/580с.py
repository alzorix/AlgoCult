
trees, max_cats = map(int, input().split())
cat_list = [0] + list(map(int, input().split()))

g = [[] for _ in range(trees + 1)]
for _ in range(trees - 1):
    x, y = map(int, input().split())
    g[x].append(y)
    g[y].append(x)


ans = 0
stack = [(1,0,cat_list[1])]

while stack:
    v,parent,cats =stack.pop()
    if cats > max_cats:
        continue
    if v!= 1 and len(g[v]) == 1:
        ans +=1
        continue
    for u in g[v]:
        if u != parent:
            new_cats = cats + 1 if cat_list[u] else 0
            stack.append((u, v, new_cats))
print(ans)