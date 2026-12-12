import sys
from itertools import product
from collections import defaultdict, deque
from copy import deepcopy
from fractions import Fraction

read = sys.stdin.read

f = open("AOC26_7_in.txt")

ins = defaultdict(list)

for line in f.read().split('\n'):
    a, b, *c = line.split()
    ins[a].append(deepcopy(c))

# every instruction becomes one equation per coordinate: sum(coef * name) + row[1] == 0
# key 1 holds constant
eqs = [[], []]

for u, cs in ins.items():
    for c in cs:
        for k in range(2):
            row = defaultdict(Fraction)
            if c[0] == 'at':
                row[u] += 1
                row[1] -= list(map(int, c[1].split(',')))[k]
            elif c[0] == 'between':
                row[u] += 2
                row[c[1]] -= 1
                row[c[3]] -= 1
            else:
                # from
                row[u] += 1
                row[c[2]] -= 1
                row[1] -= list(map(int, c[0].split(',')))[k]
            eqs[k].append(row)

# piv[k][u] = expression for u in terms of names that are still free
piv = [{}, {}]

def plug(row, v, e):
    # replace v in row with the expression e
    c = row.pop(v)
    for w, d in e.items():
        row[w] += c * d
        if row[w] == 0:
            del row[w]

for k in range(2):
    for row in eqs[k]:
        for v in [v for v in row if v in piv[k]]:
            plug(row, v, piv[k][v])
        names = [v for v in row if v != 1]
        if not names:
            continue
        p = names[0]
        c = row.pop(p)
        e = defaultdict(Fraction, {w: -d / c for w, d in row.items()})
        for q in piv[k]:
            if p in piv[k][q]:
                plug(piv[k][q], p, e)
        piv[k][p] = e

def find(u):
    if any(u not in piv[k] or set(piv[k][u]) - {1} for k in range(2)):
        return None
    return [int(piv[k][u][1]) for k in range(2)]

print(*find("X"), sep = ',')
