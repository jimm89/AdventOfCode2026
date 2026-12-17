import sys
from itertools import product
from collections import defaultdict, deque
from copy import deepcopy

read = sys.stdin.read

f = open("AOC26_11_in.txt")

inp = f.read().split('\n')

INF = 10**18

# undo the program from the bottom up, keeping the set of possible values as a list of [lo, hi] intervals

def undo(op, lo, hi):
    # every v with f(v) in [lo, hi]
    a, b, c = op.split()[2:5]
    if a == 'acc':
        x = int(c)
        return [lo - x, hi - x]
    x = int(a)
    return [x - hi, x - lo]

def cut(ivs, lo, hi):
    # keep only the parts of ivs inside [lo, hi]
    return [[max(a, lo), min(b, hi)] for a, b in ivs if max(a, lo) <= min(b, hi)]

def merge(ivs):
    out = []
    for a, b in sorted(ivs):
        if out and a <= out[-1][1] + 1:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out

S = [[2026, 2026]]

for x in reversed(inp):
    if ' if ' in x:
        a, b = x.split(' if ')
        y = int(b.split()[2])
        if '<' in b:
            yes, no = [-INF, y - 1], [y, INF]
        else:
            yes, no = [y + 1, INF], [-INF, y]
        S = merge(cut([undo(a, lo, hi) for lo, hi in S], *yes) + cut(S, *no))
    else:
        S = merge([undo(x, lo, hi) for lo, hi in S])

print(sum(hi - lo + 1 for lo, hi in S))