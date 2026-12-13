from collections import deque

grid = open("AOC26_9_in.txt").read().split()
n, m = len(grid), len(grid[0])

SHAPES = {'|': 'UD', '-': 'LR', 'F': 'DR', '7': 'DL', 'L': 'UR', 'J': 'UL'}
COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
STEP = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}

cells = {(i, j) for i in range(n) for j in range(m) if grid[i][j] != '#'}

def nbr(c, d):
    return (c[0] + STEP[d][0], c[1] + STEP[d][1])

def edge(a, b):
    return min(a, b), max(a, b)

# edges to '#' or off the board don't exist, so they are always off
edges = {c: [edge(c, nbr(c, d)) for d in STEP if nbr(c, d) in cells] for c in cells}


class Board:
    def __init__(self, loops):
        self.on = {}        # edge -> True/False; missing means unknown
        self.end = {}       # chain end -> other end of the same chain
        self.count = 0      # number of edges switched on
        self.loops = loops  # part 2: the traces must form one loop
        self.queue = deque(cells)

    def copy(self):
        b = Board(self.loops)
        b.on, b.end, b.count, b.queue = dict(self.on), dict(self.end), self.count, deque()
        return b

    def set(self, e, v):
        """Fix edge e to v. Returns False on a contradiction."""
        if e in self.on:
            return self.on[e] == v
        self.on[e] = v
        self.queue.extend(e)
        if not (v and self.loops):
            return True
        self.count += 1
        a, b = e
        if self.end.get(a) == b:                 # this edge closes a loop...
            return self.count == len(cells)      # ...only fine if it is the whole board
        x, y = self.end.pop(a, a), self.end.pop(b, b)
        self.end[x], self.end[y] = y, x
        f = edge(x, y)
        if f != e and f in edges[x] and self.count + 1 < len(cells):
            return self.set(f, False)            # joining x and y now would close a loop too early
        return True

    def run(self):
        """Each cell has exactly two edges on. Apply that until nothing changes."""
        while self.queue:
            c = self.queue.popleft()
            on = [e for e in edges[c] if self.on.get(e)]
            unknown = [e for e in edges[c] if e not in self.on]
            if len(on) > 2 or len(on) + len(unknown) < 2:
                return False
            if len(on) == 2 or len(on) + len(unknown) == 2:
                if not all(self.set(e, len(on) < 2) for e in unknown):
                    return False
        return True

    def shape(self, c):
        ds = {d for d in STEP if self.on.get(edge(c, nbr(c, d)))}
        return next((s for s, v in SHAPES.items() if set(v) == ds), None)

    def score(self):
        return sum(COST[s] * (1 + i + 1000 * j) for i, j in cells if (s := self.shape((i, j))))


def start(loops):
    b = Board(loops)
    for c in cells:
        s = grid[c[0]][c[1]]
        if s in SHAPES:
            for d in STEP:
                if nbr(c, d) in cells:
                    b.set(edge(c, nbr(c, d)), d in SHAPES[s])
    return b


def search(b):
    if not b.run():
        return None
    e = next((e for c in b.end for e in edges[c] if e not in b.on), None)
    e = e or next((e for c in cells for e in edges[c] if e not in b.on), None)
    if e is None:
        return b
    for v in (True, False):
        c = b.copy()
        if c.set(e, v) and (r := search(c)):
            return r
    return None


p1 = start(loops=False)
p1.run()
print(p1.score())

print(search(start(loops=True)).score())
