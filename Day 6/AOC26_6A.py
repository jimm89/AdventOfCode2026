import sys
from itertools import product
from collections import defaultdict, deque

read = sys.stdin.read

f = open("AOC26_6_in.txt")

inp = f.read().split('\n')

G = [[] for x in range(100000)]

for x in inp:
    a, b = x.split('-')
    a = int(a)
    b = map(int, b.split(','))
    for c in b:
        G[a].append(c)
        G[c].append(a)

q = deque()

vis = [-1 for x in range(100000)]

for x in range(len(G)):
    if len(G[x]) == 2:
        q.append((x, 0))

while q:
    x, l = q.popleft()
    if vis[x] >= 0:
        continue
    vis[x] = l
    for g in G[x]:
        q.append((g, l + 1))

print(vis.index(max(vis)))