"""Moving-front decision for finite nonnegative additions; see proof sections 2-4."""
from itertools import product
from collections import defaultdict
import json
import sys


def tile(xy):
    x, y = xy
    t, r = divmod(y, 3)
    return t + int(r == 2 and x % 2 == 0)


def height(z, j, a, b):
    x, y = z
    r = y-3*j
    if r == -1:
        return 3*(1-a)
    if r == 0:
        return 3-a*(x % 2)
    if r == 1:
        return 3 if x % 2 else 2+b
    assert r == 2 and x % 2
    return 3*b


def adj(z):
    x, y = z
    return (x+1, y), (x-1, y), (x, y+1), (x, y-1)


def allowed(j, add):
    for a, b in product(range(2), repeat=2):
        marks = set()
        if a == 1 and b == 0:
            marks = {z for z in add if z[1] in (3*j, 3*j+1) and height(z, j, a, b) == 3}
        check = set(add)
        for z in marks:
            check.update(adj(z))
        assert all(tile(z) == j for z in check)
        if all(height(z, j, a, b)+add.get(z, 0)-4*(z in marks)
               + sum(v in marks for v in adj(z)) <= 3 for z in check):
            yield a, b, marks

def solve(additions, queries=()):
    groups = defaultdict(lambda: defaultdict(int))
    for x, y, v in additions:
        if any(type(a) is not int for a in (x, y, v)) or v < 0:
            raise ValueError("integer coordinates and nonnegative integer additions required")
        if v:
            groups[tile((x, y))][x, y] += v
    table = [(i, list(allowed(i, g))) for i, g in sorted(groups.items())]

    def minimum(z):
        def step(j):
            return int(z is not None and (z[1] >= 3*j or
                       (z[1] == 3*j-1 and z[0] % 2 == 0)))
        states = {}
        last = None
        for i, pairs in table:
            if last != i:
                prev = min(states.values(), default=0)
                states = {0: prev, 1: prev+step(i)}
            nxt = {}
            for a, b, marks in pairs:
                if a in states:
                    cost = states[a]+b*step(i+1)+(z in marks)
                    if b not in nxt or cost < nxt[b]:
                        nxt[b] = cost
            if not nxt:
                return None
            states = nxt
            last = i+1
        return min(states.values(), default=0)

    if minimum(None) is None:
        return {"pointwise": False}
    return {"pointwise": True,
            "counts_zero_stack": [minimum(tuple(z)) for z in queries]}


if __name__ == "__main__":
    obj = json.load(sys.stdin)
    print(json.dumps(solve(obj["additions"], obj.get("queries", []))))
