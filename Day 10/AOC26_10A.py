import sys
from itertools import product
from collections import defaultdict, deque
from copy import deepcopy

read = sys.stdin.read

f = open("AOC26_10_in.txt")

grids = f.read().split('\n\n')

ans = 1

dirs = [(0, -1), (-1, 0), (1, 0), (0, 1)]

def bfs(i0, j0, n, m, grid):
    q = deque()
    q.append((i0, j0))
    dist = [[10**9 for j in range(m)] for i in range(n)]
    dist[i0][j0] = 0
    while q:
        i, j = q.popleft()
        for di, dj in dirs:
            x, y = i + di, j + dj
            if 0 <= x < n and 0 <= y < m and grid[x][y] != '#' and dist[x][y] > dist[i][j] + 1:
                dist[x][y] = dist[i][j] + 1
                q.append((x, y))
                if grid[x][y] == 'S':
                    return dist[x][y]
        

def solve(grid, n, m):
    return sum([bfs(i, j, n, m, grid) for i in range(n) for j in range(m) if grid[i][j] == '@'])

for g in grids:
    grid = g.split('\n')
    n, m = len(grid), len(grid[0])
    ans *= solve(grid, n, m)

print(ans)