import sys
from itertools import product
from collections import defaultdict, deque
from copy import deepcopy

read = sys.stdin.read

f = open("AOC26_8_in.txt")

inp = [x.split()[-1] for x in f.read().split('\n')]

seed = inp[0]
start = int(inp[1])
l = int(inp[2])

n = 1

while len(seed) < start + l:
    
    seed = seed + seed[n - 1: 2 * n - 1][::-1]
    
    n += 1
    
print(seed)

D = defaultdict(list)

for i, x in enumerate(list(seed)):
    D[x].append(i)
    
print(D)

print(seed[start - 1: start - 1 + l])