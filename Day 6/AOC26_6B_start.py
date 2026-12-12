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

vis_corners = [-1 for x in range(100000)]

corners = []

for x in range(len(G)):
    if len(G[x]) == 2:
        q.append((x, 0))
        corners.append(x)

while q:
    x, l = q.popleft()
    if vis_corners[x] >= 0:
        continue
    vis_corners[x] = l
    for g in G[x]:
        q.append((g, l + 1))

vis = [[-1 for x in range(100000)] for j in range(3)]

for j in range(3):
    q = deque()
    q.append((j + 1, 0))

    while q:
        x, l = q.popleft()
        if vis[j][x] >= 0:
            continue
        vis[j][x] = l
        for g in G[x]:
            q.append((g, l + 1))

coords = [(47, 30), (29, 59), (56, 35)]

def dist(pos1, pos2):
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

def works(x, y):
    return True

cands = []

for x in range(1000):
    for y in range(1000):
        flag = True
        for j in range(3):
            flag = flag and dist(coords[j], (x, y)) == vis[j][2026]
        if flag:
            cands.append((x, y))
            
print(corners)
            
for x, y in cands:
    if works(x, y):
        print(x, y)