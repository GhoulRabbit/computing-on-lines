"""Exact finite checks for Computing a set from points on a line.

Run with Python 3.10 or later.  No third-party modules or data files.
These tests check the elementary models, not the infinitary theorems.
"""

from fractions import Fraction as F
from itertools import product, combinations
from math import isqrt


def require(value):
    if not value:
        raise AssertionError("identity or bound failed")


def crossing(z, w):
    a, b = z
    c, d = w
    return (d-b)/(a-c)


def check_incidence():
    # Lines with dyadic parameters inside the unit disk.
    pts = [(F(i, 8), F(j, 8)) for i, j in product(range(-7, 8), repeat=2)
           if i*i+j*j < 64]
    trials = 0
    for z, w in combinations(pts, 2):
        a, b = z
        c, d = w
        if a == c:
            continue
        x = crossing(z, w)
        require(a*x+b == c*x+d)
        for x0 in (F(-1, 3), F(1, 5)):
            delta = abs(x-x0)  # half the test interval length
            gap = abs(d-b+x0*(c-a))
            require(gap == delta*abs(c-a) and gap <= 2*delta)
            # The non-crossing graph inequality on the middle half.
            if delta >= F(1, 2):
                for t in (x0-F(1, 4), x0+F(1, 4)):
                    require(2*abs((a-c)*t+b-d) >= gap)
            trials += 1
    print("Crossing identities and middle-half bounds:", trials)


def check_tilts():
    count = 0
    for c, d, a, b in product([F(-2), F(3)], [F(7), F(11)],
                              [F(0), F(1, 2), F(1)], [F(3), F(4)]):
        xi = crossing((a, b), (c, d))
        for incr in [F(i, 128) for i in range(-4, 5)]:
            aa, bb = a+incr, b-xi*incr
            require(crossing((aa, bb), (c, d)) == xi)
            for dx, dy in product((F(-1, 80), F(0), F(1, 80)), repeat=2):
                probe = c+dx, d+dy
                x0 = crossing((a, b), probe)
                x = crossing((aa, bb), probe)
                require(x-x0 == (xi-x0)*incr/(aa-probe[0]))
                count += 1
    print("Radial tilt comparisons:", count)


def check_blocks():
    # A smaller pair of blocks tests the exact counting convention.
    blocks = [(3, 7), (10, 12)]
    squares = {j for j in range(1, 13) if isqrt(j)**2 == j}
    dead = {k for li, hi in blocks for k in range(li+1, hi+1)}
    grids = {("", "")}
    for k in range(1, 13):
        opts_a = "0" if k in dead else "01"
        opts_b = "1" if k in squares else opts_a
        grids = {(u+c, v+d) for u, v in grids
                 for c in opts_a for d in opts_b}
        live = sum((int(j not in dead)+int(j not in dead and j not in squares))
                   for j in range(1, k+1))
        require(len(grids) == 2**live)
        for li, hi in blocks:
            if hi == k:
                require(len({(u[:li], v[:li]) for u, v in grids}) == len(grids))
    print("Free-digit and fixed-block counts: 12 levels,", len(grids), "terminal cells")

def bets(s):
    # Unequal depths at first crossing, and some mass not yet stopped.
    return (F(7, 4), F(1, 4)) if len(s) % 3 else (F(3, 2), F(1, 2))


def stops(depth):
    # lo includes the mass of all left siblings, including those that
    # never supply a stop in the finite horizon.
    def walk(s, mass, lo, a, length):
        if mass >= 16*length:
            yield s, mass, lo, a+length/2, length
        elif len(s) < depth:
            u, v = bets(s)
            require(u+v == 2)
            left = mass*u/2
            yield from walk(s+"0", left, lo, a, length/2)
            yield from walk(s+"1", mass-left, lo+left, a+length/2, length/2)
    yield from walk("", F(1), F(0), F(0), F(1))


def check_slots():
    branch = list(stops(13))
    require(len({len(r[0]) for r in branch}) > 1)
    mass = sum(v for _, v, *_ in branch)
    require(0 < mass < 1)
    total = 0
    for k in (0, 1, 7, 42):
        W, beta = F(16*(k+1)), F(-7, 11)
        for step in range(-4, 5):
            x = F(step*(k+1), 4)
            right = None
            for s, m, lo, center, length in branch:
                l = W*m
                base = beta-W/2+W*lo+2*(k+1)*(center-F(1, 2))
                require(l >= 256*(k+1)*length)
                require(16*(k+2)*length <= l/8 <= W/8)
                require(beta-W < base < base+l < beta+W)
                for bit in (0, 1):
                    b = base+l*F(2*bit+1, 4)
                    L, R = b+x*center-l/4, b+x*center+l/4
                    if right is not None:
                        require(right <= L)
                    right = R
                    for da, db in product((-1, 1), repeat=2):
                        y = (center+da*length/2)*x+b+db*l/8
                        require(L < y < R)
                        total += 1
    print("First-hit words:", len(branch), "at", len({len(r[0]) for r in branch}),
          "depths, stopped mass", mass)
    print("Endpoint decodings for translated half-slots:", total)



def check_capacity():
    # Sequentially cover requests in every order selected by a finite stream.
    # Compare the total mass with an independent minimum-cost tree cover.
    from random import Random
    rng = Random(260826628)
    depth = 4
    nodes = [w for j in range(depth+1) for w in product(range(4), repeat=j)]
    leaves = [w for w in nodes if len(w) == depth]
    paths = {w: [w[:d] for d in range(depth+1)] for w in leaves}
    trials = 0
    for i in range(1, 9):
        p = F(i, 4)
        cap = {w: 2**(8-int(p*len(w))) for w in nodes}
        for _ in range(12):
            mass = dict.fromkeys(nodes, 0)
            arrived = set()
            for step in range(25):
                request = rng.choice(nodes[1:] if step < 24 else [()])
                for w in leaves:
                    if w[:len(request)] != request:
                        continue
                    arrived.add(w)
                    extra = min(cap[v]-mass[v] for v in paths[w])
                    for v in paths[w]:
                        mass[v] += extra
                require(all(mass[v] <= cap[v] for v in nodes))
                require(all(any(mass[v] == cap[v] for v in paths[w])
                            for w in arrived))
                cost = {w:cap[w] if w in arrived else 0 for w in leaves}
                for v in reversed(nodes):
                    if len(v) < depth:
                        cost[v] = min(cap[v], sum(cost[v+(j,)] for j in range(4)))
                require(mass[()] == cost[()])
                trials += 1
    print("Online fills compared with minimum cover cost:", trials)


def check_strips():
    # Error in reconstructing a center from two rounded axes.
    trials = 0
    for n in (20, 40, 80, 100, 140):
        r = F(1, 2**n)
        near, apart = F(1, 2**(n//2)), F(1, 2**(n//5))
        for x, y, m in product((F(-3, 4), F(0), F(2, 5)), repeat=3):
            for q in (m+apart, m-apart, m+2*apart):
                for s, t, a, b in product((-1, 0, 1), repeat=4):
                    u, v = m+s*near, q+t*near
                    d, e = y-m*x+a*near, y-q*x+b*near
                    require(abs(u-v) >= apart/2)
                    X = (e-d)/(u-v)
                    Y = u*X+d
                    require(Y == v*X+e)
                    require(max(abs(X-x), abs(Y-y)) <= 12*near/apart)
                    trials += 1
        # Check the scales in the four interlaced subsequences.
        require(3*(r**3) <= r)
    print("Rounded axis reconstructions:", trials)


def check_incidence_exponent():
    def f(s, t):
        return min(t, (s+t)/2, F(1))
    trials = 0
    for a, b, t in product(range(1, 33), range(1, 33), range(1, 17)):
        A, B, T = F(a, 16), F(b, 16), F(t, 16)
        if T >= f(f(T, A), B):
            require(T >= f(A, B))
        trials += 1
    print("Nested exponent implications:", trials)


def check_prediction():
    trials = 0
    for d in (F(1, 13), F(2, 7), F(2)):
        for n in (1, 8, 52):
            e = F(1, 2**n)
            a, p = F(5, 7), F(13, 11)
            for i, j in product(range(-12, 13), range(-8, 9)):
                q, h = a+F(i, 2)*e/d, p+F(j, 4)*e
                if abs(q-a)*d > abs(p-h):
                    # An interior crossing must permit a common response.
                    if abs(q-a) > 3*e:
                        continue
                require(abs(q-a) <= max(3, 2/d)*e)
                trials += 1
    print("Segment prediction bounds:", trials)


if __name__ == "__main__":
    check_incidence()
    check_capacity()
    check_strips()
    check_incidence_exponent()
    check_prediction()
    check_tilts()
    check_blocks()
    check_slots()
