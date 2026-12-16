"""Exact finite check for the three-side concurrency claim (OEIS A399145).

Relies on Poonen–Rubinstein, The Number of Intersection Points Made by the
Diagonals of a Regular Polygon, Theorem 4 and Tables 3–4.
URL: https://math.mit.edu/~poonen/papers/ngon.pdf
No floating point calculations. A proof transferring that theorem from
rational chords to sides of the aligned polygons is in README.md.
"""
from fractions import Fraction as F
from itertools import permutations

# Integers in each row encode six rational arc fractions, U,V,W,X,Y,Z,
# with the common denominator given first.
SPORADIC = """
30 3 4 9 4 5 5
30 2 2 14 2 3 7
30 1 7 8 2 3 9
30 1 3 14 2 2 8
30 1 2 19 2 3 3
30 2 5 8 3 3 9
30 2 4 11 3 5 5
30 1 5 13 3 4 4
30 1 1 21 1 2 4
30 1 7 9 2 4 7
30 1 5 11 2 3 8
30 1 3 13 1 4 8
30 1 2 16 1 3 7
42 3 5 15 4 5 10
42 2 8 13 3 7 9
42 1 9 15 2 7 8
42 1 7 19 3 4 8
42 1 7 13 2 3 16
42 1 2 26 1 3 9
60 3 5 29 4 6 13
60 3 5 27 4 5 16
60 3 5 25 3 6 18
60 1 16 18 3 5 17
60 1 13 27 5 6 8
60 1 13 25 3 8 10
60 5 10 17 8 9 11
60 5 8 19 6 9 13
60 4 11 13 5 6 21
60 3 11 18 5 7 16
60 3 6 23 4 5 19
60 2 7 19 3 4 25
60 2 5 35 4 6 8
60 2 3 33 2 4 16
60 1 18 21 5 7 8
60 1 16 23 5 6 9
60 1 14 25 4 7 9
60 1 13 22 3 5 16
60 1 10 31 4 6 8
60 1 10 25 3 4 17
60 1 8 27 2 5 17
60 1 6 31 2 4 16
84 7 18 19 11 13 16
84 6 11 23 7 8 29
84 4 13 23 6 7 31
84 2 7 49 4 6 16
84 1 25 30 5 7 16
84 1 20 35 5 6 17
84 1 18 37 4 7 17
84 1 14 43 4 6 16
90 5 13 35 11 12 14
90 2 19 32 5 9 23
90 1 23 31 4 6 25
90 1 17 47 5 8 12
120 13 18 31 16 19 23
120 10 19 29 12 13 37
120 6 23 29 8 13 41
120 2 13 73 6 10 16
120 1 42 43 7 11 16
120 1 36 49 7 10 17
120 1 32 53 6 11 17
120 1 26 61 6 10 16
210 14 41 48 15 31 61
210 13 21 83 15 24 54
210 6 28 97 15 17 47
210 1 45 121 11 14 18
"""

# Each rational pair (a,b) represents the affine arc a + b*t.
FAMILIES = (
    ("1/6 0   0 1    1/3 -2   1/3 1    0 1    1/6 -1", F(1,6)),
    ("1/6 0   1/2 -3 0 1      1/6 -1   0 2    1/6 1", F(1,6)),
    ("1/6 0   1/6 -2 0 2      1/6 -2   0 1    1/2 1", F(1,12)),
    ("1/3 -4  0 1    1/3 1    1/6 -2   0 3    1/6 1", F(1,12)),
)


def interleave(first, second):
    for left, right in ((first, second), (second, first)):
        for a in set(permutations(left)):
            for b in set(permutations(right)):
                yield tuple(y for pair in zip(a,b) for y in pair)


def widths(g):
    return tuple(sum(g[j:j+3]) for j in range(3))


def permissible(q):
    return q.numerator == 1 and q.denominator >= 3


def feasible(qs):
    return len(set(qs)) == 3 and all(map(permissible, qs))


def check_parameter_families():
    hits = set()
    for row, end in FAMILIES:
        seq = list(map(F, row.split()))
        aff = tuple(zip(seq[::2], seq[1::2]))
        for gaps in interleave(aff[:3], aff[3:]):
            V = tuple((sum(x for x,y in gaps[j:j+3]),
                       sum(y for x,y in gaps[j:j+3])) for j in range(3))
            if any(not y and not permissible(x) for x,y in V):
                continue
            variable = [(x,y) for x,y in V if y]
            assert variable
            knots = {F(0),end}
            for x,y in variable:
                for z,w in variable:
                    if y != w and 0 < (z-x)/(y-w) < end:
                        knots.add((z-x)/(y-w))
            # Piecewise-affine max is affine between knots, so its min is here.
            low = min(max(x+y*t for x,y in variable) for t in knots)
            assert low >= F(1,6)
            for x,y in variable:
                for n in range(3, int(1/low)+1):
                    t = (F(1,n)-x)/y
                    if 0 < t < end:
                        g = tuple(a+b*t for a,b in gaps)
                        assert all(z>0 for z in g) and sum(g)==1
                        if feasible(widths(g)):
                            hits.add(g)
    assert not hits, hits


def check_sporadic():
    hits = set()
    rows = SPORADIC.strip().splitlines()
    assert len(rows) == 65
    for row in rows:
        D, *rest = map(int, row.split())
        q = tuple(F(v,D) for v in rest)
        assert len(q) == 6 and all(x>0 for x in q) and sum(q)==1
        for g in interleave(q[:3], q[3:]):
            if feasible(widths(g)):
                reflected = tuple(reversed(g[:5])) + g[5:]
                hits.add(min(g, reflected))
    assert hits == {tuple(map(F, "1/10 1/12 1/15 1/20 13/60 29/60".split()))}, hits
    return next(iter(hits))


if __name__ == "__main__":
    check_parameter_families()
    g = check_sporadic()
    print("Parameter families: no candidate.")
    print("One sporadic candidate up to reflection; short arc widths:", widths(g))
    print("g =", g)
    # The first and third short arc widths are 1/4 and 1/3.
    # They have a common-vertex grid or common-midpoint grid only if
    # the difference of starts or midpoints respectively is in (1/12)Z.
    starts = g[0]+g[1]
    assert (12*starts).denominator > 1
    print("Incompatible with vertex alignment: start separation", starts)
