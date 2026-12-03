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

for i in range(n):
    for j in range(m):
        if not lookup[i][j]: continue
        for k in range(i + 1, n):
            l = k - i + j
            if l >= m: continue
            if not lookup[k][l]: continue
            ans += lookup[i][l] * lookup[k][j]

print(ans)