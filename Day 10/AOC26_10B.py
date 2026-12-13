import sys
from itertools import product, combinations
from collections import defaultdict, deque
from copy import deepcopy
from heapq import heappush, heappop

read = sys.stdin.read

f = open("AOC26_10_in.txt")

grids = f.read().split('\n\n')

ans = 1

dirs = [(0, -1), (-1, 0), (1, 0), (0, 1)]

# Robot k always ends on shelter k (both in reading order), so the goal is one exact state.
# A* over all robots at once. Estimate: for every pair of robots, the exact number of
# broadcasts to get just those two home together (precomputed by BFS backwards from the goal).
# The real answer is at least the worst pair, so the estimate never overshoots.

def solve(grid, n, m):
    # cell (i, j) is numbered i * m + j
    step = [[0] * (n * m) for d in dirs]
    back = [defaultdict(list) for d in dirs]
    for d, (di, dj) in enumerate(dirs):
        for i in range(n):
            for j in range(m):
                c = i * m + j
                x, y = i + di, j + dj
                ok = 0 <= x < n and 0 <= y < m and grid[x][y] != '#'
                step[d][c] = x * m + y if ok else c
                back[d][step[d][c]].append(c)
    starts = tuple([i * m + j for i in range(n) for j in range(m) if grid[i][j] == '@'])
    ends = tuple([i * m + j for i in range(n) for j in range(m) if grid[i][j] == 'S'])
    r = len(starts)

    def backwards(goal):
        # dist from every state of these robots to goal, using the reverse moves
        dist = {goal: 0}
        q = deque([goal])
        while q:
            x = q.popleft()
            for b in back:
                for y in product(*[b[c] for c in x]):
                    if y not in dist:
                        dist[y] = dist[x] + 1
                        q.append(y)
        return dist

    pairs = [(a, b, backwards((ends[a], ends[b]))) for a, b in combinations(range(r), 2)]
    if r == 1:
        pairs = [(0, 0, {(c, c): v for (c,), v in backwards((ends[0],)).items()})]

    def est(x):
        return max(dist.get((x[a], x[b]), 10**9) for a, b, dist in pairs)

    best = {starts: 0}
    pq = [(est(starts), 0, starts)]
    while pq:
        _, l, x = heappop(pq)
        if x == ends:
            return l
        if l > best[x]:
            continue
        for s in step:
            y = tuple([s[c] for c in x])
            if best.get(y, 10**9) > l + 1:
                h = est(y)
                if h < 10**9:
                    best[y] = l + 1
                    heappush(pq, (l + 1 + h, l + 1, y))


for g in grids:
    grid = g.split('\n')
    n, m = len(grid), len(grid[0])
    ans *= solve(grid, n, m)

print(ans)
