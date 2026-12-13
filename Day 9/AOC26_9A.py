import sys
from itertools import product
from collections import defaultdict, deque
from copy import deepcopy

read = sys.stdin.read

f = open("AOC26_9_in.txt")

grid = [list(x) for x in f.read().split('\n')]

n = len(grid)
m = len(grid[0])

# If a shape can only connect in two directions, then we deduce its shape
# Every time we deduce a shape, check its neighbours
# count known
# count poss

q = deque()

ops = defaultdict(list)

ops['F'] = [(1, 0), (0, 1)]
ops['7'] = [(1, 0), (0, -1)]
ops['L'] = [(-1, 0), (0, 1)]
ops['J'] = [(-1, 0), (0, -1)]
ops['|'] = [(-1, 0), (1, 0)]
ops['-'] = [(0, -1), (0, 1)]

vals = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

dirs = [(-1, 0), (0, -1), (0, 1), (1, 0)]

for i in range(n):
    for j in range(m):
        if grid[i][j] == '.':
            q.append((i, j))

def ok(i, j, v):
    di, dj = v
    rdi, rdj = -di, -dj
    if 0 <= i + di < n and 0 <= j + dj < m:
        g = grid[i + di][j + dj]
        if g == '.':
            return True
        if g == '#':
            return False
        return (rdi, rdj) in ops[g]
    return False

def unique(i, j, cand):
    return all(grid[i + di][j + dj] != '.' for (di, dj) in ops[cand])

while q:
    i, j = q.popleft()
    if grid[i][j] != '.':
        continue
    # if two neighbours explicitly connect, then no other cands can be included
    cands = [key for (key, val) in ops.items() if all([ok(i, j, v) for v in val])]
    if len(cands) > 1:
        for cand in cands:
            if unique(i, j, cand):
                cands = [cand]
                break
    if len(cands) == 1:
        grid[i][j] = cands[0]
        for di, dj in dirs:
            if 0 <= i + di < n and 0 <= j + dj < m and grid[i + di][j + dj] == '.':
                q.append((i + di, j + dj))

ans = 0

for i in range(n):
    for j in range(m):
        if grid[i][j] not in vals:
            continue
        fac = 1 + i + j * 1000
        ans += vals[grid[i][j]] * fac
        
print(ans)