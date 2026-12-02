import sys
from collections import Counter

read = sys.stdin.read

f = open("AOC26_2_in.txt")

inp = f.read()
ref = "oygbvr"

c = Counter(inp)

# we optimise so that each letter goes to the next block of 6 except when we switch letters from r to v

num_jumps = len(inp)

if inp != 'r' * len(inp):
    num_jumps -= 1

final_pos = (min([ref.index(l) for l, n in c.items()]) + 1) % 6

ans = 6 * num_jumps + final_pos

print(ans)