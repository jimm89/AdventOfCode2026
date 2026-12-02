import sys
from collections import Counter

read = sys.stdin.read

f = open("AOC26_2_in.txt")

inp = f.read()
ref = "roygbv"
curr = "r"
ans = 0

for let in inp:
    if let == curr:
        ans += 6
    else:
        ans += (ref.index(let) - ref.index(curr) + 6) % 6
    curr = let

print(ans)