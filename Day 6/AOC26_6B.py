import sys
from itertools import product
from collections import defaultdict, deque

read = sys.stdin.read

f = open("AOC26_6_in.txt")

inp = f.read().split('\n')

MAX = len(inp) * 10

G = [[] for x in range(MAX)]

for x in inp:
    a, b = x.split('-')
    a = int(a)
    b = map(int, b.split(','))
    for c in b:
        G[a].append(c)
        G[c].append(a)


def bfs(node):
    q = deque()
    q.append((node, 0))
    dist = [-1 for x in range(MAX)]
    dist[node] = 0
    while q:
        x, l = q.popleft()
        for y in G[x]:
            if dist[y] < 0:
                dist[y] = l + 1
                q.append((y, l + 1))
    return dist
            
def man_dist(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])
    
corner_dists = [bfs(x) for x in range(MAX) if len(G[x]) == 2]

coords = [(), (47, 30, 1), (29, 59, 2), (56, 35, 3)]

# Take the dist array from point 2026
# Get the candidate points by locating the points such that the distances to the known coords are correct
# Check each candidate against all of the corner_dists

D = bfs(2026)

cands = []

for i in range(100):
    for j in range(100):
        flag = True
        for k in range(1, 4):
            flag &= man_dist(coords[k][:2], (i, j)) == D[k]
        if flag:
            cands.append((i, j))

for i, j in cands:
    
    coords.append((i, j, 2026))
    FLAG = True
    
    for c_dist in corner_dists:
        poss = []
        for x in range(100):
            for y in range(100):
                flag = True
                for k in range(1, 5):
                    flag &= man_dist(coords[k][:2], (x, y)) == c_dist[coords[k][2]]
                if flag:
                    poss.append((i, j))
        FLAG &= len(poss) > 0
    
    if FLAG:
        print(i, j)
            
    coords.pop()
