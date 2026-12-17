import sys
from itertools import product
from collections import defaultdict, deque
from copy import deepcopy

read = sys.stdin.read

f = open("AOC26_11_in.txt")

acc = 2026

inp = f.read().split('\n')

for i, x in enumerate(inp):
    if 'if' in x:
        a, b = x.split(' if ')
        inp[i] = (a, b)

for ins in inp:
    if len(ins) == 2:
        a, b = ins
        if eval(b):
            exec(a)
    else:
        exec(ins)

print(acc)