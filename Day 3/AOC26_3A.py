import sys

read = sys.stdin.read

f = open("AOC26_3_in.txt")

inp = f.read().split('\n')

n, m = len(inp), len(inp[0])

ans = 0

for i in range(n):
    for j in range(m):
        if inp[i][j] != '#': continue
        for k in range(i + 1, n):
            l = k - i + j
            if l >= m: continue
            if inp[k][l] != '#': continue
            ans += (inp[i][l] == '#') * (inp[k][j] == '#')

print(ans)