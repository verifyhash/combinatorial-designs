#!/usr/bin/env python3
"""Zero-dependency exact verifier for A350547 lower-bound configurations.

A350547(n) = maximum number of points in the hexagonal section of side n of the
triangular (hexagonal) lattice such that no three chosen points are the vertices
of an equilateral triangle (of ANY size and ANY orientation).

Cube coordinates (a,b,c) with a+b+c=0 and max(|a|,|b|,|c|) <= n describe exactly
the 3n^2+3n+1 points of the hexagonal section of side n.

Three points p,q,r form an equilateral triangle iff r is the image of q under a
rotation by +-60 degrees about p.  In cube coordinates the rotation by +60
degrees about the origin is (a,b,c) -> (-c,-a,-b); by -60 degrees it is
(a,b,c) -> (-b,-c,-a).  The verifier checks every ordered pair (p,q) of chosen
points against both rotations; this covers every equilateral triangle in the
lattice, including all tilted ones.
"""
import os, sys, re

ROT_P = lambda d: (-d[2], -d[0], -d[1])   # +60 degrees
ROT_M = lambda d: (-d[1], -d[2], -d[0])   # -60 degrees

def read_set(path):
    n = None; claimed = None; pts = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith('#'):
                m = re.search(r'n\s*=\s*(\d+)', line)
                if m: n = int(m.group(1))
                m = re.search(r'size\s*=\s*(\d+)', line)
                if m: claimed = int(m.group(1))
                continue
            a, b, c = (int(x) for x in line.split())
            pts.append((a, b, c))
    if n is None:
        m = re.search(r'sol_n(\d+)', os.path.basename(path))
        if m: n = int(m.group(1))
    return n, claimed, pts

def check(n, claimed, pts, verbose=True):
    msgs = []
    if n is None:
        return False, ["missing n"]
    S = set(pts)
    if len(S) != len(pts):
        return False, ["duplicate points"]
    for (a, b, c) in pts:
        if a + b + c != 0:
            return False, ["point off the a+b+c=0 plane: %s" % ((a,b,c),)]
        if max(abs(a), abs(b), abs(c)) > n:
            return False, ["point outside hexagon of side %d: %s" % (n, (a,b,c))]
    if claimed is not None and claimed != len(S):
        return False, ["claimed size %d != actual %d" % (claimed, len(S))]
    L = sorted(S)
    for p in L:
        for q in L:
            if p == q:
                continue
            d = (q[0]-p[0], q[1]-p[1], q[2]-p[2])
            for rot in (ROT_P, ROT_M):
                r0 = rot(d)
                r = (p[0]+r0[0], p[1]+r0[1], p[2]+r0[2])
                if r in S and r != p and r != q:
                    return False, ["equilateral triangle %s %s %s" % (p, q, r)]
    if verbose:
        msgs.append("n=%d |S|=%d inside hexagon (%d points), equilateral-triangle-free"
                    % (n, len(S), 3*n*n + 3*n + 1))
    return True, msgs

def brute_count_triangles(n, S):
    """Independent O(V^2) count of equilateral triangles fully inside S (for mutation tests)."""
    cnt = 0
    L = sorted(S)
    for p in L:
        for q in L:
            if p >= q:
                continue
            d = (q[0]-p[0], q[1]-p[1], q[2]-p[2])
            for rot in (ROT_P, ROT_M):
                r0 = rot(d)
                r = (p[0]+r0[0], p[1]+r0[1], p[2]+r0[2])
                if r in S and r > q:
                    cnt += 1
    return cnt

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    sets_dir = os.path.join(here, 'sets')
    files = sorted(f for f in os.listdir(sets_dir) if f.startswith('sol_n') and f.endswith('.txt'))
    if not files:
        print("[VERIFY FAIL] no set files"); sys.exit(1)
    ok_all = True
    results = {}
    for fn in files:
        n, claimed, pts = read_set(os.path.join(sets_dir, fn))
        ok, msgs = check(n, claimed, pts)
        for m in msgs:
            print(("  OK  " if ok else "  BAD ") + fn + ": " + m)
        if not ok:
            ok_all = False
        else:
            results[n] = (len(pts), set(pts))

    # ---- fail-closed mutation tests ----
    n0 = min(results)
    size0, S0 = results[n0]
    # (M1) adding any further point of the hexagon must create a triangle or the
    # configuration would not even be maximal; more importantly the checker must
    # actually detect a planted triangle.  Plant a smallest triangle at the origin.
    tri = [(0,0,0), (1,-1,0), (1,0,-1)]
    bad = set(S0) | set(tri)
    ok, _ = check(n0, None, sorted(bad), verbose=False)
    if ok:
        print("[VERIFY FAIL] mutation M1: planted equilateral triangle not detected"); sys.exit(1)
    print("  OK  mutation M1: planted triangle detected")
    # (M2) point outside the hexagon must be rejected
    ok, _ = check(n0, None, sorted(set(S0) | {(n0+1, -(n0+1), 0)}), verbose=False)
    if ok:
        print("[VERIFY FAIL] mutation M2: out-of-range point not detected"); sys.exit(1)
    print("  OK  mutation M2: out-of-range point detected")
    # (M3) wrong claimed size must be rejected
    ok, _ = check(n0, size0 + 1, sorted(S0), verbose=False)
    if ok:
        print("[VERIFY FAIL] mutation M3: inflated size not detected"); sys.exit(1)
    print("  OK  mutation M3: inflated size detected")
    # (M4) independent triangle counter agrees: zero inside each verified set,
    #      and nonzero for the mutated set.
    for n, (sz, S) in results.items():
        if brute_count_triangles(n, S) != 0:
            print("[VERIFY FAIL] mutation M4: independent counter found a triangle at n=%d" % n); sys.exit(1)
    if brute_count_triangles(n0, bad) == 0:
        print("[VERIFY FAIL] mutation M4: independent counter blind to planted triangle"); sys.exit(1)
    print("  OK  mutation M4: independent triangle counter agrees")

    if not ok_all:
        print("[VERIFY FAIL]"); sys.exit(1)
    print("[VERIFY PASS] " + ", ".join("a(%d) >= %d" % (n, results[n][0]) for n in sorted(results)))
    sys.exit(0)

if __name__ == '__main__':
    main()
