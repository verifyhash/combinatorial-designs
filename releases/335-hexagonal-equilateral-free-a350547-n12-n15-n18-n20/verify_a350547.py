#!/usr/bin/env python3
"""Exact verifier for equilateral-triangle-free point sets in hexagonal sections
of the triangular (hexagonal) lattice.  OEIS A350547.

Model: cube coordinates (a,b,c) with a+b+c=0; the hexagonal section of side n is
{(a,b,c) : a+b+c=0, max(|a|,|b|,|c|) <= n}, which has 3n^2+3n+1 points (A003215).
Three distinct points p,q,r form an equilateral triangle iff the three squared
pairwise distances are equal; in cube coordinates with the standard triangular
metric this is d2(p,q)=d2(q,r)=d2(r,p) where
d2(u,v) = ((ua-va)^2+(ub-vb)^2+(uc-vc)^2)/2.
Equivalently r = p + R(q-p) where R is rotation by 60 degrees, R(a,b,c)=(-c,-a,-b).
Both characterisations are checked independently below and must agree.

Checks per claimed set: membership in the hexagon, distinctness, claimed size,
and brute-force over ALL triples that no three points are equilateral.
Exits 0 printing [VERIFY PASS] only if every claim holds.
"""
import os, sys, itertools

CLAIMS = {12: 85, 15: 112, 18: 140, 20: 158}

def d2(u, v):
    s = sum((x - y) ** 2 for x, y in zip(u, v))
    assert s % 2 == 0
    return s // 2

def rot60(v):
    a, b, c = v
    return (-c, -a, -b)

def is_equilateral_metric(p, q, r):
    return d2(p, q) == d2(q, r) == d2(r, p)

def is_equilateral_rot(p, q, r):
    """True iff {p,q,r} is an equilateral triangle via the rotation criterion."""
    for (x, y, z) in itertools.permutations((p, q, r)):
        d = tuple(b - a for a, b in zip(x, y))
        rd = rot60(d)
        if tuple(a + b for a, b in zip(x, rd)) == z:
            return True
    return False

def load(path):
    pts = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            a, b, c = (int(t) for t in line.split())
            pts.append((a, b, c))
    return pts

def check(n, size, pts, quiet=False):
    if len(pts) != size:
        return False, "size mismatch: file has %d points, claim %d" % (len(pts), size)
    if len(set(pts)) != len(pts):
        return False, "duplicate points"
    for (a, b, c) in pts:
        if a + b + c != 0:
            return False, "point not on the a+b+c=0 plane: %r" % ((a, b, c),)
        if max(abs(a), abs(b), abs(c)) > n:
            return False, "point outside hexagon of side %d: %r" % (n, (a, b, c))
    for p, q, r in itertools.combinations(pts, 3):
        m = is_equilateral_metric(p, q, r)
        t = is_equilateral_rot(p, q, r)
        if m != t:
            return False, "internal criterion disagreement on %r %r %r" % (p, q, r)
        if m:
            return False, "equilateral triangle found: %r %r %r" % (p, q, r)
    return True, "ok (%d points, all %d triples checked)" % (
        len(pts), len(pts) * (len(pts) - 1) * (len(pts) - 2) // 6)

def self_test():
    # The rotation/metric criteria must FIRE on genuine equilateral triangles.
    base = [((0,0,0),(1,-1,0),(1,0,-1)),            # unit triangle
            ((0,0,0),(2,-2,0),(2,0,-2)),            # side 2
            ((0,0,0),(2,-1,-1),(1,1,-2))]           # tilted (side^2 = 3)
    for tri in base:
        if not is_equilateral_metric(*tri) or not is_equilateral_rot(*tri):
            print("[VERIFY FAIL] self-test: criterion missed %r" % (tri,)); return False
    # ... and must NOT fire on non-equilateral triples.
    bad = [((0,0,0),(1,-1,0),(2,-2,0)), ((0,0,0),(1,-1,0),(0,1,-1))]
    for tri in bad:
        if is_equilateral_metric(*tri) or is_equilateral_rot(*tri):
            print("[VERIFY FAIL] self-test: criterion false-positive %r" % (tri,)); return False
    return True

def mutation_tests(sets):
    """Fail-closed: perturbing a verified set must be rejected."""
    for n, pts in sets.items():
        # (a) adding any further hexagon point must create a triangle (maximality
        #     of the configuration is NOT claimed, so only test that the checker
        #     rejects a set containing a planted equilateral triangle).
        planted = list(pts)
        for t in [(0,0,0),(1,-1,0),(1,0,-1)]:
            if t not in planted:
                planted.append(t)
        ok, _ = check(n, len(planted), planted)
        if ok:
            print("[VERIFY FAIL] mutation: planted unit triangle not detected (n=%d)" % n)
            return False
        # (b) a point pushed outside the hexagon must be rejected
        out = list(pts); out[0] = (n + 1, -(n + 1), 0)
        ok, _ = check(n, len(out), out)
        if ok:
            print("[VERIFY FAIL] mutation: out-of-hexagon point accepted (n=%d)" % n)
            return False
        # (c) a wrong size claim must be rejected
        ok, _ = check(n, len(pts) + 1, list(pts))
        if ok:
            print("[VERIFY FAIL] mutation: wrong size accepted (n=%d)" % n)
            return False
    return True

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    if not self_test():
        return 1
    sets = {}
    for n, size in sorted(CLAIMS.items()):
        path = os.path.join(here, "sets", "hex_n%d_%d.txt" % (n, size))
        if not os.path.exists(path):
            print("[VERIFY FAIL] missing %s" % path); return 1
        pts = load(path)
        ok, msg = check(n, size, pts)
        print("n=%2d claimed a(n) >= %3d : %s" % (n, size, msg))
        if not ok:
            print("[VERIFY FAIL] n=%d: %s" % (n, msg)); return 1
        sets[n] = pts
    if not mutation_tests(sets):
        return 1
    print("[VERIFY PASS]")
    return 0

if __name__ == "__main__":
    sys.exit(main())
