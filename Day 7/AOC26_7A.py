import sys
from itertools import product
from collections import defaultdict, deque
from copy import deepcopy

read = sys.stdin.read

f = open("AOC26_7_in.txt")

ins = defaultdict(str)

for line in f.read().split('\n'):
    a, b, *c = line.split()
    ins[a] = deepcopy(c)

pos = defaultdict(list)

def dfs(u):
    if u in pos:
        return
    if u not in ins:
        return
    if ins[u][0] == 'at':
        x, y = list(map(int, ins[u][1].split(',')))
        pos[u] = [x, y]
        return
    if ins[u][0] == 'between':
        a, b = ins[u][1], ins[u][3]
        dfs(a)
        dfs(b)
        if a not in pos or b not in pos:
            return
        pos[u] = [(pos[a][0] + pos[b][0]) // 2, (pos[a][1] + pos[b][1]) // 2]
        return
    # from
    x, y = list(map(int, ins[u][0].split(',')))
    v = ins[u][2]
    dfs(v)
    if v not in pos:
        return
    p, q = pos[v]
    pos[u] = (p + x, q + y)
    return

for key, val in ins.items():
    dfs(key)

print(*pos["SHOVEL"], sep = ',')