"""Finite checks of the symbol, folding, hinges and the alternating board."""
from itertools import product
from sympy import Matrix, eye, cancel, symbols, factor, zeros


def symbol(q, basis):
    z = symbols('z')
    a, b, c, d = basis  # the two stencil generators are (a,b), (c,d)
    assert abs(a*d-b*c) == 1
    S = Matrix(q, q, lambda i, j: int((j-i) % q == 1 % q))
    D = sum((z**h*S**v + z**(-h)*S**(-v)-2*eye(q)
             for h, v in [(a, b), (c, d)]), zeros(q))
    # Leading coefficient in det at the only singular unit frequency.
    assert cancel(D.det()/(z-1)**2).subs(z, 1) != 0
    A = D.inv()
    for L in [(z-1)**2*eye(q), S-eye(q)]:
        R = (L*A).applyfunc(cancel)
        assert all(cancel(v).as_numer_denom()[1].subs(z, 1) != 0 for v in R)
        assert (R*D-L).applyfunc(cancel) == zeros(q)


for q, mat in product([1, 2, 3], [(1, 0, 0, 1), (1, 1, 1, 0), (2, 1, 3, 2)]):
    symbol(q, mat)
print("9 exact cylinder symbols, both cancellations")


def hinge(x):
    return max(0, x)


def delta(f, i, a, c):
    return f(i-a)+f(i+a)+f(i-c)+f(i+c)-4*f(i)


for a, c in product(range(-5, 6), repeat=2):
    for i in range(-10, 11):
        d = delta(hinge, i, a, c)
        assert d >= 0
        if i == 0:
            assert d == abs(a)+abs(c)
print("2541 hinge checks")
# Column minimum concavity expressed after multiplying by 2.
for x, y, z in product(range(-10, 11), repeat=3):
    T2 = x+6*y+z
    D2 = 2-abs(2-T2)
    bound = abs(x)-2*abs(y)+abs(z)
    assert D2 <= bound
    if D2 == bound:
        assert y in (0, 1)
print("9261 column comparisons")
# A diagonal witness and the failure of a quadratic with incorrect parity.
f = {0: 0, 1: 0}
for t in range(1, 40):
    f[t+1] = 2*f[t]-f[t-1]+t % 2
for t in range(0, -40, -1):
    f[t-1] = 2*f[t]-f[t+1]+t % 2
for i in range(-38, 39):
    b = 3-2*(i % 2)
    assert b+delta(f.get, i, 1, 1) == 3
    assert f[i+2]-2*f[i]+f[i-2] == 2
    if i % 2 == 0:
        assert b+delta(lambda x: f[x+1], i, 1, 1) > 3
# A single high column correction and a five-grain negative control.
def V(x, y):
    return int(x == 0 and y % 2 == 0)


def peak(mass):
    return max(3-2*((x+y) % 2)+mass*V(x, y)-4*V(x, y)
               +V(x+1, y)+V(x-1, y)+V(x, y+1)+V(x, y-1)
               for x, y in product(range(-2, 3), range(2)))


assert peak(4) == 3 and peak(5) == 4
print("diagonal and width-two checks including wrong-phase control")
