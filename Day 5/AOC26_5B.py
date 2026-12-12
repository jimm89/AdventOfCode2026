import sys
from itertools import product
from collections import defaultdict 

read = sys.stdin.read

sys.setrecursionlimit(10000000)


f = open("AOC26_5_in.txt")

inp = f.read()[1:-1].split('] [')

ans = set()

vis = set()

mem = defaultdict(int)

def dec_to_oct(n: int) -> str:
    return int(format(n, 'o'))

def ret(op, num):
    p = 0
    if op[0] == '*':
        p = num * int(op[1:])
    elif op[0] == '/':
        p = num // int(op[1:])
    elif '->' in op:
        a, b = op.split('->')
        y = int(str(num).replace(a, b))
        p = int(y)
    elif op == 'oct':
        p = dec_to_oct(int(num))
    elif op == 'bksp':
        if len(str(num)) == 1:
            p = 0
        else:
            p = int(str(num)[:-1])
    else:
        p = int(str(num) + op)
    return p if len(str(p)) <= 4 else 0

def dfs(num):
    if num in vis:
        return
    vis.add(num)
    for x in inp:
        dfs(ret(x, num))

dfs(0)

print(sum(vis))
