import sys
from collections import Counter

read = sys.stdin.read

f = open("AOC26_1_in.txt")

nums = Counter(list(map(int, f.read().split('\n'))))

lst = list(sorted([(val, key) for (key, val) in nums.items()]))

print(lst[-1][1] * lst[-2][1] * lst[-3][1])