#!/usr/bin/env python3
"""Exact verifier for A350547 lower-bound configurations.

A350547(n) = maximum number of points selectable from the hexagonal section of
side n of the triangular ("hexagonal") lattice such that no three selected
points are the vertices of an equilateral triangle (of ANY size or orientation).

Points are given in cube coordinates (a,b,c) with a+b+c=0 and max(|a|,|b|,|c|)<=n;
these are exactly the 3n^2+3n+1 points of the hexagon of side n.
Squared Euclidean distance between two such points equals (da^2+db^2+dc^2)/2,
so a triple is equilateral iff its three pairwise values of da^2+db^2+dc^2 agree.

Checks per file:
  1. every line is a valid cube coordinate inside the hexagon of side n,
  2. all points distinct,
  3. the number of points equals the claimed value,
  4. NO triple of selected points is equilateral (full O(k^3) scan).
Also runs fail-closed mutation tests.
"""
import os, sys, itertools

def load(path):
    n = None; claim = None; pts = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith('#'):
                for tok in line[1:].replace(',', ' ').split():
                    if tok.startswith('n='):
                        n = int(tok[2:])
                    if tok.startswith('size='):
                        claim = int(tok[5:])
                continue
            a, b, c = (int(x) for x in line.split())
            pts.append((a, b, c))
    return n, claim, pts

def check(n, claim, pts, quiet=False):
    """Return True iff pts is a valid equilateral-triangle-free set of size claim in H(n)."""
    if n is None or claim is None:
        return False
    if len(set(pts)) != len(pts):
        return False
    for (a, b, c) in pts:
        if a + b + c != 0:
            return False
        if max(abs(a), abs(b), abs(c)) > n:
            return False
    if len(pts) != claim:
        return False
    k = len(pts)
    d2 = [[0] * k for _ in range(k)]
    for i in range(k):
        ai, bi, ci = pts[i]
        for j in range(i + 1, k):
            aj, bj, cj = pts[j]
            v = (ai - aj) ** 2 + (bi - bj) ** 2 + (ci - cj) ** 2
            d2[i][j] = d2[j][i] = v
    for i in range(k):
        for j in range(i + 1, k):
            dij = d2[i][j]
            for m in range(j + 1, k):
                if d2[i][m] == dij and d2[j][m] == dij:
                    if not quiet:
                        print("  EQUILATERAL TRIPLE %s %s %s" % (pts[i], pts[j], pts[m]))
                    return False
    return True

def main():
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sets')
    files = sorted(f for f in os.listdir(base) if f.endswith('.txt'))
    if not files:
        print("[VERIFY FAIL] no set files"); return 1
    ok = True
    results = []
    for fn in files:
        n, claim, pts = load(os.path.join(base, fn))
        good = check(n, claim, pts)
        print("%-22s n=%s size=%s -> %s" % (fn, n, claim, "OK" if good else "FAIL"))
        ok &= good
        results.append((n, claim, pts))
    # ---- fail-closed mutation tests ----
    n, claim, pts = results[0]
    mut = []
    # (a) wrong claimed size must fail
    mut.append(check(n, claim + 1, pts, quiet=True))
    # (b) duplicated point must fail
    mut.append(check(n, claim, pts[:-1] + [pts[0]], quiet=True))
    # (c) point outside the hexagon must fail
    mut.append(check(n, claim + 1, pts + [(n + 1, -(n + 1), 0)], quiet=True))
    # (d) injecting a known equilateral triangle must fail
    tri = [(0, 0, 0), (1, -1, 0), (1, 0, -1)]
    aug = list(dict.fromkeys(list(pts) + tri))
    mut.append(check(n, len(aug), aug, quiet=True))
    if any(mut):
        print("[VERIFY FAIL] mutation test did not fail closed: %s" % (mut,)); return 1
    print("mutation tests: all 4 correctly rejected")
    if not ok:
        print("[VERIFY FAIL]"); return 1
    print("[VERIFY PASS]")
    return 0

if __name__ == '__main__':
    sys.exit(main())
