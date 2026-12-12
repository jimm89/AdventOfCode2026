import sys
from itertools import product

read = sys.stdin.read

f = open("AOC26_5_in.txt")

inp = f.read()[1:-1].split('] [')

def dec_to_oct(n: int) -> str:
    return str(format(n, 'o'))

def ret(op, num):
    if op[0] == '*':
        return str(int(num) * int(op[1:]))
    elif op[0] == '/':
        return str(int(num) // int(op[1:]))
    elif '->' in op:
        a, b = op.split('->')
        y = num.replace(a, b)
        return y
    elif op == 'oct':
        return dec_to_oct(int(num))
    elif op == 'bksp':
        if len(num) == 1:
            return '0'
        return num[:-1]
    return num + op

def process(x, num):
    for a in x:
        num = ret(a, num)
    return int(num)

ans = set()

for x in product(inp, repeat = 3):
    ans.add(process(x, '0'))

print(sum(ans))
    