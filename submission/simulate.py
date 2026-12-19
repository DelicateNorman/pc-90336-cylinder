"""Legal-firing lower witnesses in boxes, independent of interface expansion."""
from collections import Counter, deque
from itertools import product
from random import Random
from pathlib import Path
from runpy import run_path

solve = run_path(str(Path(__file__).with_name("front.py")))["solve"]
rand = Random(309190336)


def box(add, bits, R, cap):
    # Open box with sink. The same firings are legal on the plane.
    L = 2*R+1
    levels = []
    for y in range(-R, R+1):
        t = (y+2)//3
        pattern = ([3, 3, 3, 0, 2, 3] if not bits[t % len(bits)]
                   else [3, 2, 0, 3, 3, 3])
        levels.extend(pattern[2*(3*t-y)+(x % 2)] for x in range(-R, R+1))
    def at(x, y):
        return L*(R+y)+R+x
    pending = deque()
    for x, y, w in add:
        i = at(x, y)
        levels[i] += w
        pending.append(i)
    u = [0]*len(levels)
    while pending:
        i = pending.popleft()
        if levels[i] < 4:
            continue
        a, levels[i] = divmod(levels[i], 4)
        u[i] += a
        if u[i] > cap:
            return None
        for j in (i-L, i+L, i-1, i+1):
            if 0 <= j < L*L and (abs(i-j) != 1 or i//L == j//L):
                levels[j] += a
                if levels[j] >= 4:
                    pending.append(j)
    return lambda x, y: u[at(x, y)]


def run():
    cases = [[(x, y, r)] for x, y, r in product(range(2), range(-2, 4), range(1, 10))]
    for _ in range(128):
        cases.append([(rand.randint(-3, 3), rand.randint(-5, 5), rand.randint(1, 3))
                      for _ in range(rand.randint(2, 5))])
    queries = list(product(range(-2, 3), range(-5, 6)))
    tally = Counter()
    for add in cases:
        out = solve(add, queries)
        cap = 2*len({(x, y) for x, y, v in add})+1
        for bits in [[0], [1], [0, 1, 0]]:
            for R in [10, 20, 40, 80]:
                counts = box(add, bits, R, cap)
                if out["pointwise"]:
                    assert counts is not None, (add, bits, out)
                    if bits != [0] or [counts(*z) for z in queries] == out["counts_zero_stack"]:
                        break
                elif counts is None:
                    break
            else:
                raise AssertionError((add, bits, out, R))
            tally[out["pointwise"], R] += 1
    print("inputs", len(cases), "stack tests", sum(tally.values()), sorted(tally.items()))
    assert solve([(1, 0, 1)], [(1, 0), (0, -1), (1, -1), (0, 9999)])["counts_zero_stack"] == [1, 1, 0, 1]
    assert not solve([(1, 0, 2)])["pointwise"]
    # Here the isolated high correction really is required.
    assert solve([(0, 0, 1)], [(0, 0), (1, 0)])["counts_zero_stack"] == [2, 1]
    assert not solve([(0, 0, 5)])["pointwise"]
    z = 10**60
    assert solve([(1, -3*z, 1), (1, 3*z, 1)], [(1, 0), (1, 3*z)])["counts_zero_stack"] == [1, 2]
    assert not solve([(1, 0, 1), (1, 0, 1)])["pointwise"]
    print("front, isolated firing, huge gaps and duplicate coordinates passed")


run()
