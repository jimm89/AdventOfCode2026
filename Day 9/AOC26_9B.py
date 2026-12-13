import sys
from itertools import product
from collections import defaultdict, deque
from copy import deepcopy

read = sys.stdin.read

sys.setrecursionlimit(100000)

f = open("AOC26_9_in.txt")

grid = [list(x) for x in f.read().split('\n') if x]

n = len(grid)
m = len(grid[0])

# poss[i][j] = shapes cell (i, j) could still be
# propagate: drop any shape that doesn't fit with what its neighbours could be
# when stuck, guess the cell with the fewest options and recurse
# reject any guess that closes a loop before every trace is on it

ops = defaultdict(list)

ops['F'] = [(1, 0), (0, 1)]
ops['7'] = [(1, 0), (0, -1)]
ops['L'] = [(-1, 0), (0, 1)]
ops['J'] = [(-1, 0), (0, -1)]
ops['|'] = [(-1, 0), (1, 0)]
ops['-'] = [(0, -1), (0, 1)]

vals = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

dirs = [(-1, 0), (0, -1), (0, 1), (1, 0)]

total = sum(grid[i][j] != '#' for i in range(n) for j in range(m))

poss = [[[] for j in range(m)] for i in range(n)]

for i in range(n):
    for j in range(m):
        if grid[i][j] == '.':
            poss[i][j] = list(ops.keys())
        elif grid[i][j] != '#':
            poss[i][j] = [grid[i][j]]

def fits(poss, i, j, c, v):
    # does shape c at (i, j) agree with the neighbour in direction v?
    di, dj = v
    out = v in ops[c]
    if 0 <= i + di < n and 0 <= j + dj < m and grid[i + di][j + dj] != '#':
        # some option for the neighbour must connect back exactly when c connects out
        return any(((-di, -dj) in ops[g]) == out for g in poss[i + di][j + dj])
    return not out

def propagate(poss, q):
    while q:
        i, j = q.popleft()
        if grid[i][j] == '#':
            continue
        cands = [c for c in poss[i][j] if all(fits(poss, i, j, c, v) for v in dirs)]
        if not cands:
            return False
        if len(cands) < len(poss[i][j]):
            poss[i][j] = cands
            for di, dj in dirs:
                if 0 <= i + di < n and 0 <= j + dj < m:
                    q.append((i + di, j + dj))
    return True

def loop_ok(poss):
    # follow every chain of decided cells; a closed loop is only allowed if it covers everything
    seen = set()
    for i in range(n):
        for j in range(m):
            if len(poss[i][j]) != 1 or (i, j) in seen:
                continue
            seen.add((i, j))
            pi, pj = i, j
            di, dj = ops[poss[i][j][0]][0]
            ci, cj = i + di, j + dj
            size = 1
            while (ci, cj) != (i, j) and len(poss[ci][cj]) == 1:
                seen.add((ci, cj))
                size += 1
                ni, nj = [(ci + a, cj + b) for a, b in ops[poss[ci][cj][0]] if (ci + a, cj + b) != (pi, pj)][0]
                pi, pj, ci, cj = ci, cj, ni, nj
            if (ci, cj) == (i, j) and size < total:
                return False
    return True

def search(poss, q):
    if not propagate(poss, q) or not loop_ok(poss):
        return None
    open_cells = [(len(poss[i][j]), i, j) for i in range(n) for j in range(m) if len(poss[i][j]) > 1]
    if not open_cells:
        return poss
    _, i, j = min(open_cells)
    for c in poss[i][j]:
        nposs = deepcopy(poss)
        nposs[i][j] = [c]
        res = search(nposs, deque((i + di, j + dj) for di, dj in dirs if 0 <= i + di < n and 0 <= j + dj < m))
        if res:
            return res
    return None

res = search(poss, deque((i, j) for i in range(n) for j in range(m)))

ans = 0

for i in range(n):
    for j in range(m):
        if grid[i][j] == '#':
            continue
        fac = 1 + i + j * 1000
        ans += vals[res[i][j][0]] * fac

print(ans)
