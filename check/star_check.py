"""Rational certificates for the star comparison and Table 2. Run with python3 -B star_check.py."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter


def incidence():
    dirs = (-3, -2, -1, 1, 2, 3)
    def pairs(t):
        return [(j, k) for j, k in combinations(t, 2) if abs(j) != abs(k)]
    singles = Counter()
    predecessors = Counter()
    for t in combinations(dirs, 5):
        edges = pairs(t)
        assert len(edges) == 8
        assert sorted(Counter(j for edge in edges for j in edge).values()) == [3, 3, 3, 3, 4]
        for edge in edges:
            predecessors[tuple(j for j in t if j not in edge)] += 1
    for t in combinations(dirs, 3):
        edges = pairs(t)
        c = len(edges)
        assert c in (2, 3) and predecessors[t] == c
        for edge in edges:
            i, = (j for j in t if j not in edge)
            singles[c, i] += F(1, c)
    assert all(singles[2, i] == 2 and singles[3, i] == F(4, 3) for i in dirs)


def bounds(n, t, m=24):
    a = F(1)
    s = b = F(0)
    for k in range(m + 1):
        s += a
        b += a / (n + 2*k)
        a *= t*t / (2*(k+1)*(n+2*k))
    ratio = t*t / (2*(m+2)*(n+2*m+2))
    assert 0 < ratio < 1
    tail = a / (1-ratio)
    lo, hi = t*b/(s+tail), t*(b+tail/(n+2*m+2))/s
    assert 0 < lo < hi < F(21, 100)
    h0, h1 = [1/u - (n-1)/t - u for u in (hi, lo)]
    assert h1 > h0 > 0
    r0, r1 = lo**3/(hi+h1), hi**3/(lo+h0)
    w0 = lo + h0*r0/(1+r0)
    R0 = lo*w0*w0/(hi+h1)
    def d(r):
        return (20*r+12*r*r)/(3+10*r+3*r*r)
    base = 1/lo + 5*lo - 6
    return base+h1*20*r1/(3+10*r1), base+h1*d(r1), 1/hi+5*hi-6+h0*d(R0)


if __name__ == '__main__':
    incidence()
    for n, t in [(5, '1.0428'), (6, '1.2526'), (10, '2.0912'), (20, '4.1836'), (100, '20.8685')]:
        sq, five, new = bounds(n, F(t))
        assert sq < five < 0 < new
        if n == 5:
            assert sq < -F(28, 10000) and five < -F(26, 10000) and new > F(3, 10000)
        scale = 10**8
        print(n, t, 'upper(sq-6), upper(five-6), lower(new-6) in 1e-8:',
              -((-sq*scale)//1), -((-five*scale)//1), (new*scale)//1)
