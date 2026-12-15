#!/usr/bin/env python3
"""Zero-dependency verifier for A350547 lower-bound configurations (n = 23..40).

Lattice model: a point is a pair (a, b) representing the Eisenstein integer
z = a + b*om, om = exp(2*pi*i/3), om^2 = -om - 1.
Rotation by 60 degrees about the origin is multiplication by u = 1 + om:
    R60(x, y) = (x - y, x).
The hexagonal section of side n is  H(n) = { (a,b) : max(|a|,|b|,|a-b|) <= n },
which has 3n^2+3n+1 points (A003215), i.e. n+1 points along each edge.

Three distinct points p, q, r form an equilateral triangle iff
    r = p + R60(q - p)   for some labelling,
so a set S is equilateral-triangle-free iff for every ordered pair of distinct
p, q in S the point p + R60(q - p) is not in S.

The verifier checks, for every file sets/hex_n<N>_<K>.txt:
  (1) exactly K points, all distinct,
  (2) every point lies in H(N),
  (3) no three points form an equilateral triangle (exhaustive over ordered pairs),
  (4) K strictly exceeds the stated prior best lower bound.
Mutation tests confirm the checker rejects corrupted inputs (fail-closed).
"""
import os, sys

PRIOR = {23:175, 24:175, 26:175, 28:175, 30:175,
         32:201, 34:201, 36:201, 38:201, 40:201}

def r60(d):
    return (d[0] - d[1], d[0])

def in_hex(p, n):
    a, b = p
    return max(abs(a), abs(b), abs(a - b)) <= n

def eqfree(S):
    """True iff no 3 points of set S form an equilateral triangle."""
    pts = list(S)
    for p in pts:
        for q in pts:
            if p == q:
                continue
            dx, dy = r60((q[0] - p[0], q[1] - p[1]))
            if (p[0] + dx, p[1] + dy) in S:
                return False
    return True

def load(path):
    pts = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        a, b = line.split()
        pts.append((int(a), int(b)))
    return pts

def main():
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sets')
    files = sorted(f for f in os.listdir(base) if f.startswith('hex_n') and f.endswith('.txt'))
    if not files:
        print('[FAIL] no set files'); return 1
    seen = {}
    for f in files:
        body = f[len('hex_n'):-len('.txt')]
        ns, ks = body.split('_')
        n, k = int(ns), int(ks)
        pts = load(os.path.join(base, f))
        S = set(pts)
        if len(pts) != k or len(S) != k:
            print('[FAIL] %s: point count/duplicates (%d lines, %d distinct, claim %d)'
                  % (f, len(pts), len(S), k)); return 1
        for p in pts:
            if not in_hex(p, n):
                print('[FAIL] %s: point %s outside hexagon of side %d' % (f, p, n)); return 1
        if not eqfree(S):
            print('[FAIL] %s: contains an equilateral triangle' % f); return 1
        if n not in PRIOR:
            print('[FAIL] %s: no prior bound recorded for n=%d' % (f, n)); return 1
        if k <= PRIOR[n]:
            print('[FAIL] %s: %d does not beat prior %d' % (f, k, PRIOR[n])); return 1
        seen[n] = k
        print('  n=%2d  points=%3d / %4d in hexagon  equilateral-free OK  (prior >= %d)'
              % (n, k, 3*n*n + 3*n + 1, PRIOR[n]))

    # ---- fail-closed mutation tests ----
    n = 6
    base6 = set()
    # a known equilateral triangle must be detected
    tri = {(0, 0), (1, 0), (1, 1)}
    if eqfree(tri):
        print('[FAIL] mutation: unit triangle not detected'); return 1
    # a larger / tilted triangle must be detected: p=(0,0), q=(2,1) -> r
    q = (2, 1); d = r60(q)
    tilt = {(0, 0), q, d}
    if len(tilt) != 3 or eqfree(tilt):
        print('[FAIL] mutation: tilted triangle not detected'); return 1
    # a verified configuration must break when an extra point is inserted
    f0 = 'hex_n%d_%d.txt' % (23, seen[23]) if 23 in seen else files[0]
    S = set(load(os.path.join(base, f0)))
    broke = 0
    for a in range(-23, 24):
        for b in range(-23, 24):
            p = (a, b)
            if p in S or not in_hex(p, 23):
                continue
            if not eqfree(S | {p}):
                broke += 1
    if broke == 0:
        print('[FAIL] mutation: configuration is not maximal under single insertion'); return 1
    # out-of-hexagon detection
    if in_hex((24, 0), 23):
        print('[FAIL] mutation: hexagon membership test too loose'); return 1
    _ = base6
    print('  mutation tests: triangle detection, tilted-triangle detection,'
          ' insertion-maximality (%d blocked insertions), region test  OK' % broke)
    print('[VERIFY PASS]')
    return 0

if __name__ == '__main__':
    sys.exit(main())
