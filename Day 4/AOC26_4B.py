import sys
from collections import defaultdict

read = sys.stdin.read

f = open("AOC26_4_in.txt")

inp = f.read().split('\n')

def good(f, line):
    sets = [set() for i in range(f)]
    for i, let in enumerate(line):
        if let == '?': continue
        sets[i % f].add(let)
    for s in sets:
        if len(s) > 1:
            return False
    return True
 

def min_instructions(line):
    n = len(line)
    for f in range(1, n + 1):
        if good(f, line):
            return f

whole = ""

for line in inp:
    whole += line

ans = min_instructions(whole)

print(ans)