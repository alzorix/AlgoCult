import sys
from collections import Counter

data = sys.stdin.read().split()
t = int(data[0])
position = 1

ans = []

for _ in range(t):
    n = int(data[position])
    position +=1

    numbers = data[position: position+n]
    position+=n

    count = Counter(int(x) -i for i,x in enumerate(numbers))

    ans.append(sum(k*(k-1)//2 for k in count.values()))

print("\n".join(map(str, ans)))
