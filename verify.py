"""Verify the two three-dimensional covers. Run with Python 3, no dependencies.

V: x y z colors, numbered from zero.
F: nx ny nz fan_center cyclic_list_of_point_indices (-1 denotes no center).
"""
from itertools import combinations, product


def check(condition):
    if not condition:
        raise ValueError("certificate mismatch")


def sub(p, q):
    return tuple(a - b for a, b in zip(p, q))


def dot(p, q):
    return sum(a * b for a, b in zip(p, q))


def cross(p, q):
    a, b, c = p
    d, e, f = q
    return (b*f - c*e, c*d - a*f, a*e - b*d)


def verify(V, F, extra):
    # Half-spaces n.x <= bounds[n] at scale 10**6.
    check(2 * 707108**2 > 10**12 and (2 * 866026)**2 > 3 * 10**12)
    bounds = {n: 707108 for n in product((-1, 0, 1), repeat=3) if dot(n, n) == 2}
    bounds.update({(1, 0, 0): 500000, (0, 1, 0): 500000, (0, 0, 1): 500000})
    bounds.update({n: 866026 for n in extra})
    points, colors = [], []
    for row in V.strip().splitlines():
        x, y, z, c = row.split()
        p = (int(x), int(y), int(z))
        check(all(dot(n, p) <= b for n, b in bounds.items()))
        check(set(c) <= set("ABCD"))
        points.append(p)
        colors.append(set(c))
    check(len(set(points)) == len(points))
    check(points[-1] == (0, 0, 0) and colors[-1] == set("ABCD"))

    def triangle(i, j, k):
        return bool(colors[i] & colors[j] & colors[k])

    def triangulate(L):
        if len(L) == 2:
            return True
        return any(triangle(L[0], L[j], L[-1]) and triangulate(L[:j+1])
                   and triangulate(L[j:]) for j in range(1, len(L)-1))

    seen = set()
    for row in F.strip().splitlines():
        x, y, z, a, *L = map(int, row.split())
        n = (x, y, z)
        check(n in bounds and n not in seen)
        seen.add(n)
        check(len(L) >= 3 and len(set(L)) == len(L))
        check(all(0 <= i < len(points) and dot(n, points[i]) == bounds[n] for i in L))
        if a != -1:
            check(0 <= a < len(points) and dot(n, points[a]) == bounds[n])

        # Each directed segment lies on the boundary. Its orientation is
        # tested against the centroid of L, clearing the denominator.
        signs = set()
        for i, j in zip(L, L[1:] + L[:1]):
            p, q = points[i], points[j]
            check(any(m != n and dot(m, p) == b == dot(m, q)
                      for m, b in bounds.items()))
            s = sum(dot(n, cross(sub(q, p), sub(points[k], p))) for k in L)
            check(s != 0)
            signs.add(s > 0)
            if a != -1:
                check(triangle(i, j, a))
        check(len(signs) == 1)
        if a == -1:
            check(triangulate(L))
    check(seen == set(bounds))
    print("faces", len(seen))

    # Print color, number of points, maximum squared distance and witness.
    for c in "ABCD":
        indices = [i for i, C in enumerate(colors) if c in C]
        d, i, j = max((dot(e, e), i, j) for i, j in combinations(indices, 2)
                      for e in [sub(points[i], points[j])])
        check(d < 963750**2)
        print(c, len(indices), d, i, j)


V = """
-707108 0 0 B
-548190 158918 -158918 B
-353554 -353554 -353554 B
-353554 -353554 353554 B
-353554 353554 353554 D
-207108 -207108 500000 A
-207108 207108 500000 D
-207108 500000 -158918 D
-207108 500000 207108 D
-158918 158918 -548190 C
-158918 500000 -207108 D
0 -707108 0 A
0 0 -707108 C
207108 -207108 500000 A
207108 207108 500000 D
207108 500000 -207108 C
207108 500000 207108 D
353554 -353554 -353554 C
353554 -353554 353554 A
353554 353554 -353554 C
353554 353554 353554 D
500000 -207108 -207108 C
500000 -207108 207108 A
500000 207108 -207108 C
500000 207108 207108 D
-428718 278390 278390 BD
-319789 387319 -158918 BD
-310415 158918 -396693 BC
-174496 -532612 -174496 AB
-179863 -179863 -527245 BC
-281939 -281939 425169 AB
-211860 -495248 211860 AB
-207108 -80492 500000 AD
-158918 389545 -317563 CD
95317 500000 -207108 CD
258973 -448135 -258973 AC
207108 36399 500000 AD
207108 500000 -95348 CD
500000 -207108 -35967 AC
500000 38735 207108 AD
500000 207108 34891 CD
-364144 -56986 342964 ABD
-73981 -396039 -311069 ABC
500000 100166 95194 ACD
-263806 329082 -273138 BCD
0 0 0 ABCD
"""
F = """
-1 -1 0 -1 11 31 3 0 2 28
-1 0 -1 -1 2 0 1 27 9 12 29
-1 0 1 41 3 30 5 32 6 4 25 0
-1 1 0 -1 1 0 25 4 8 7 26
0 -1 -1 42 2 28 11 35 17 12 29
0 -1 1 -1 11 31 3 30 5 13 18
0 1 -1 -1 12 19 15 34 10 33 9
0 1 1 -1 16 20 14 6 4 8
1 -1 0 -1 11 18 22 38 21 17 35
1 0 -1 -1 17 21 23 19 12
1 0 1 -1 22 18 13 36 14 20 24 39
1 1 0 -1 23 40 24 20 16 37 15 19
1 0 0 43 21 38 22 39 24 40 23
0 1 0 -1 15 37 16 8 7 10 34
0 0 1 -1 13 5 32 6 14 36
-1 1 -1 44 9 27 1 26 7 10 33
"""
verify(V, F, [(-1, 1, -1)])

V = """
-707108 0 0 A
-548190 158918 158918 A
-353554 -353554 -353554 B
-353554 -353554 353554 A
-353554 353554 -353554 C
-207108 -207108 500000 A
-207108 158918 500000 A
-207108 500000 -207108 C
-207108 500000 158918 A
-158918 207108 500000 A
-158918 500000 207108 A
0 -707108 0 B
0 0 -707108 C
158918 -548190 158918 B
158918 -207108 500000 D
158918 158918 -548190 C
158918 500000 -207108 C
207108 -158918 500000 D
207108 207108 500000 D
207108 500000 -158918 C
207108 500000 207108 D
353554 -353554 -353554 B
353554 353554 353554 D
500000 -207108 -207108 B
500000 -207108 158918 D
500000 -158918 207108 D
500000 158918 -207108 D
500000 207108 -158918 D
500000 207108 207108 D
-452031 -255077 -255077 AB
-478911 228197 -228197 AC
-176777 -176777 -530331 BC
-271797 -435311 271797 AB
-21695 -207108 500000 AD
-207108 500000 48605 AC
-71174 207108 500000 AD
-71174 500000 207108 AD
163073 -163073 -544035 BC
158918 -377649 329459 BD
417315 -289793 158918 BD
451543 158918 -255565 CD
207108 500000 26978 CD
353554 353554 -158918 CD
500000 -207108 -113151 BD
500000 -113151 -207108 BD
-341248 -30056 -365860 ABC
-29494 -381233 325875 ABD
436339 -70656 -270769 BCD
-120822 500000 95140 ACD
0 0 0 ABCD
"""
F = """
-1 -1 0 -1 11 32 3 0 29 2
-1 0 -1 45 2 29 0 30 4 12 31
-1 0 1 -1 3 5 6 1 0
-1 1 0 -1 0 1 8 34 7 4 30
0 -1 -1 -1 2 11 21 37 12 31
0 -1 1 46 11 32 3 5 33 14 38 13
0 1 -1 -1 12 15 16 7 4
0 1 1 -1 22 18 35 9 10 36 20
1 -1 0 -1 11 13 39 24 43 23 21
1 0 -1 47 21 23 44 26 40 15 12 37
1 0 1 -1 25 17 18 22 28
1 1 0 -1 27 28 22 20 41 19 42
1 0 0 -1 23 43 24 25 28 27 26 44
0 1 0 48 16 19 41 20 36 10 8 34 7
0 0 1 -1 17 14 33 5 6 9 35 18
-1 1 1 -1 1 6 9 10 8
1 -1 1 -1 13 38 14 17 25 24 39
1 1 -1 -1 15 40 26 27 42 19 16
"""
verify(V, F, [(-1, 1, 1), (1, -1, 1), (1, 1, -1)])
