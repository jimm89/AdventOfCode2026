import sys
from itertools import product
from collections import defaultdict, deque
from copy import deepcopy

read = sys.stdin.read

f = open("AOC26_10_in.txt")

grids = f.read().split('\n\n')

ans = 1

dirs = [(0, -1), (-1, 0), (1, 0), (0, 1)]
seen = set()

# BFS from starting positions but all together

def bfs(starts, ends, n, m, grid):
    q = deque()
    q.append((starts, 0))
    seen.add(starts)
    while q:
        x, l = q.popleft()
        for di, dj in dirs:
            y = list(x)
            for k in range(len(y)):
                i, j = y[k]
                if 0 <= i + di < n and 0 <= j + dj < m and grid[i + di][j + dj] != '#':
                    y[k] = (i + di, j + dj)
            y = tuple(y)
            if y not in seen:
                seen.add(y)
                q.append((y, l + 1))
            if y == ends:
                return l + 1
            
                
            
                    
                
    
        

def solve(grid, n, m):
    starts = tuple([(i, j) for i in range(n) for j in range(m) if grid[i][j] == '@'])
    ends = tuple([(i, j) for i in range(n) for j in range(m) if grid[i][j] == 'S'])
    print(ends)
    return bfs(starts, ends, n, m, grid)

for g in grids:
    grid = g.split('\n')
    n, m = len(grid), len(grid[0])
    ans *= solve(grid, n, m)

print(ans)