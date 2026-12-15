#!/usr/bin/env python3
"""Exact verifier for equilateral-triangle-free point sets in a hexagonal
section of the triangular (hexagonal) lattice -- OEIS A350547.

Points are given in cube coordinates (x,y,z) with x+y+z=0.  The hexagonal
section of side n is {(x,y,z): x+y+z=0, max(|x|,|y|,|z|) <= n}, which has
3n^2+3n+1 points.  Three distinct points are the vertices of an equilateral
triangle iff one is obtained from another by a +-60 degree rotation about the
third; in cube coordinates a +60 degree rotation of a vector v is
(-v_z,-v_x,-v_y) and -60 degrees is (-v_y,-v_z,-v_x).
No external dependencies.
"""
import sys, os, glob

def rot_p60(v): return (-v[2], -v[0], -v[1])
def rot_m60(v): return (-v[1], -v[2], -v[0])

def load(path):
    pts = []
    hdr = {}
    for line in open(path):
        s = line.strip()
        if not s:
            continue
        if s.startswith('#'):
            for tok in s[1:].split():
                if '=' in tok:
                    k, v = tok.split('=', 1)
                    hdr[k] = v
            continue
        a = s.split()
        if len(a) != 3:
            raise ValueError("bad line in %s: %r" % (path, s))
        x, y, z = (int(t) for t in a)
        if x + y + z != 0:
            raise ValueError("cube coords must sum to 0: %r" % (s,))
        pts.append((x, y, z))
    return pts, hdr

def check(pts, n):
    """Return None if pts is a valid equilateral-triangle-free subset of the
    side-n hexagon, else an error string."""
    if len(set(pts)) != len(pts):
        return "duplicate points"
    for p in pts:
        if max(abs(p[0]), abs(p[1]), abs(p[2])) > n:
            return "point %s outside hexagon of side %d" % (str(p), n)
    S = set(pts)
    for p in pts:
        for q in pts:
            if q == p:
                continue
            v = (q[0]-p[0], q[1]-p[1], q[2]-p[2])
            for r in (( p[0]+rot_p60(v)[0], p[1]+rot_p60(v)[1], p[2]+rot_p60(v)[2] ),
                      ( p[0]+rot_m60(v)[0], p[1]+rot_m60(v)[1], p[2]+rot_m60(v)[2] )):
                if r in S and r != p and r != q:
                    return "equilateral triangle %s %s %s" % (str(p), str(q), str(r))
    return None

def hexsize(n): return 3*n*n + 3*n + 1

def main():
    root = os.path.dirname(os.path.abspath(__file__))
    files = sorted(glob.glob(os.path.join(root, 'sets', '*.txt')))
    if not files:
        print("[VERIFY FAIL] no set files found"); return 1
    ok = True
    for f in files:
        pts, hdr = load(f)
        n = int(hdr['n']); claimed = int(hdr['size'])
        if claimed != len(pts):
            print("[VERIFY FAIL] %s: header size %d != %d points" % (os.path.basename(f), claimed, len(pts)))
            ok = False; continue
        if len(pts) > hexsize(n):
            print("[VERIFY FAIL] %s: more points than the hexagon has" % os.path.basename(f))
            ok = False; continue
        err = check(pts, n)
        if err:
            print("[VERIFY FAIL] %s: %s" % (os.path.basename(f), err)); ok = False; continue
        print("  n=%d: %d points, inside hexagon (%d cells), no equilateral triangle -> a(%d) >= %d"
              % (n, len(pts), hexsize(n), n, len(pts)))
        # fail-closed mutation tests, per file
        S = set(pts)
        # (1) planting a genuine equilateral triangle must be detected
        p = pts[0]
        planted = None
        for q in pts:
            if q == p: continue
            v = (q[0]-p[0], q[1]-p[1], q[2]-p[2])
            r = (p[0]+rot_p60(v)[0], p[1]+rot_p60(v)[1], p[2]+rot_p60(v)[2])
            if r not in S and max(abs(r[0]), abs(r[1]), abs(r[2])) <= n:
                planted = r; break
        if planted is None:
            print("[VERIFY FAIL] %s: could not build mutation test" % os.path.basename(f)); return 1
        if check(pts + [planted], n) is None:
            print("[VERIFY FAIL] mutation test 1 did not trip (planted triangle undetected)"); return 1
        # (2) a point pushed outside the hexagon must be detected
        out = (n+1, -(n+1), 0)
        if check(pts + [out], n) is None:
            print("[VERIFY FAIL] mutation test 2 did not trip (out-of-hexagon undetected)"); return 1
        # (3) duplicate must be detected
        if check(pts + [pts[0]], n) is None:
            print("[VERIFY FAIL] mutation test 3 did not trip (duplicate undetected)"); return 1
    if not ok:
        return 1
    print("[VERIFY PASS]")
    return 0

if __name__ == '__main__':
    sys.exit(main())
