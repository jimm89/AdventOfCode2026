import sys
from itertools import product
from collections import defaultdict, deque
from copy import deepcopy

read = sys.stdin.read

f = open("AOC26_8_in.txt")

inp = [x.split()[-1] for x in f.read().split('\n')]

seed = " " + inp[0]
start = int(inp[1])
l = int(inp[2])

start += 10**14
n = len(seed) - 1

ans = ""

def get(pos):
    # need to know which iteration
    while pos > n:
        L = 0
        R = 10**8
        while R - L > 1:
            M = (R + L) // 2
            if n + (M * (M + 1) // 2) >= pos:
                R = M
            else:
                L = M
        # R iterations got us to pos, so we're dealing with seed[R] to seed[2 * R - 1] reversed
        idx = (n + (R * (R + 1) // 2)) - pos
        pos = R + idx
    
    return seed[pos]
        

for x in range(start, start + l):
    ans += get(x)

print(ans)