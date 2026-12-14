#!/usr/bin/env python3
"""Exhaustive zero-dependency verifier for the convex 5-hole counts of the point sets in sets/.

A convex 5-hole of a planar point set P in general position is a 5-subset of P in convex
position whose convex hull contains no other point of P. Python integers only (exact).
For every data file: checks the number of points, that no three points are collinear,
enumerates all C(n,5) 5-subsets and counts the convex 5-holes, and compares with the claim.
Then runs fail-closed mutation tests: a dropped point, three collinear points and a point
moved into another cell of the line arrangement must each be rejected.
"""
import os, sys
from itertools import combinations

CLAIMS = [("five_holes_19_points_25.txt", 19, 25, 26),
          ("five_holes_20_points_32.txt", 20, 32, 33)]

def orient(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])

def count_five_holes(P):
    """Return the number of convex 5-holes; raise ValueError if three points are collinear."""
    n = len(P)
    pos = [[[False]*n for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j: continue
            for k in range(n):
                if k == i or k == j: continue
                d = orient(P[i], P[j], P[k])
                if d == 0:
                    raise ValueError("three collinear points: %d %d %d" % (i, j, k))
                pos[i][j][k] = d > 0
    def inside(p, a, b, c):
        s = pos[a][b][p]
        return pos[b][c][p] == s and pos[c][a][p] == s
    cnt = 0
    for S in combinations(range(n), 5):
        convex = True
        for p in S:
            T = [q for q in S if q != p]
            for tri in combinations(T, 3):
                if inside(p, *tri):
                    convex = False; break
            if not convex: break
        if not convex: continue
        tris = list(combinations(S, 3))
        empty = True
        for p in range(n):
            if p in S: continue
            for tri in tris:
                if inside(p, *tri):
                    empty = False; break
            if not empty: break
        if empty: cnt += 1
    return cnt

def check(P, n, claimed):
    """True iff P has exactly n distinct points in general position with exactly `claimed` 5-holes."""
    if len(P) != n or len(set(P)) != n: return False
    try:
        return count_five_holes(P) == claimed
    except ValueError:
        return False

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ok = True
    for fn, n, claimed, prior in CLAIMS:
        with open(os.path.join(here, "sets", fn)) as f:
            P = [tuple(int(t) for t in line.split()) for line in f if line.strip()]
        assert all(len(p) == 2 for p in P)
        good = check(P, n, claimed)
        print("%s: n=%d convex 5-holes=%s claimed=%d prior upper bound=%d -> %s" % (
            fn, len(P), count_five_holes(P) if good else "?", claimed, prior, "ok" if good else "FAIL"))
        ok &= good and claimed < prior
        # mutation 1: drop a point -> the n-check must fail
        m1 = not check(P[1:], n, claimed)
        # mutation 2: make three points collinear -> must be rejected
        Q = list(P); Q[2] = (2*P[1][0]-P[0][0], 2*P[1][1]-P[0][1])
        m2 = not check(Q, n, claimed)
        # mutation 3: move point 0 into another cell (next to the centroid of points 1,2,3) -> count must differ
        Q = list(P); Q[0] = ((P[1][0]+P[2][0]+P[3][0])//3 + 1, (P[1][1]+P[2][1]+P[3][1])//3 + 2)
        m3 = not check(Q, n, claimed)
        print("  mutation tests (drop point / collinear triple / moved point) rejected: %s %s %s" % (m1, m2, m3))
        ok &= m1 and m2 and m3
    if ok:
        print("[VERIFY PASS]")
    else:
        print("[VERIFY FAIL]"); sys.exit(1)

if __name__ == "__main__":
    main()
