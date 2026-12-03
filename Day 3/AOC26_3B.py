import sys
from collections import defaultdict

read = sys.stdin.read

f = open("AOC26_3_in.txt")

inp = f.read().split('\n')

lookup = defaultdict(lambda: defaultdict(int))

n, m = len(inp), len(inp[0])

for i in range(n):
    for j in range(m):
        if inp[i][j] == '#':
            lookup[i][j] = 1

ans = 0

# set of 4 points such that P1 = x, y, P2 = x + i, y + j, P3 = x + i + j, y + j - i, P4 = x + j, y - i

for i in range(n):
    for j in range(m):
        if not lookup[i][j]: continue
        # move clockwise, restrict to a down-right or right edge
        for dx in range(n):
            for dy in range(1, m):
                if not (0 <= i + dx < n and 0 <= j + dy < m and lookup[i + dx][j + dy]): continue
                if not (0 <= i + dx + dy < n and 0 <= j + dy - dx < m and lookup[i + dx + dy][j + dy - dx]): continue
                if not (0 <= i + dy < n and 0 <= j - dx < m and lookup[i + dy][j - dx]): continue
                ans += 1

print(ans)