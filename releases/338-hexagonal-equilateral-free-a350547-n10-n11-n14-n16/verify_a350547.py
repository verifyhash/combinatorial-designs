#!/usr/bin/env python3
"""Exact verifier for OEIS A350547 lower-bound certificates.

For each file sets/hex_n<N>_<K>.txt:
  * every listed point (a,b,c) satisfies a+b+c=0 and max(|a|,|b|,|c|) <= N  (i.e. lies in H(N));
  * points are pairwise distinct and number exactly K;
  * NO three listed points form an equilateral triangle: checked exhaustively by the exact
    rotation test over ALL ordered pairs (p,q) -- p,q,r equilateral iff r = p + R(q-p) with
    R(a,b,c) = (-c,-a,-b) the 60-degree rotation of the Eisenstein lattice (both chiralities
    are covered since (p,q) and (q,p) are both enumerated);
  * independently cross-checked by brute force over all unordered triples for small sets
    and by equal-squared-distance test on every triple that the rotation test flags.
Prints [VERIFY PASS] and exits 0 only if all certificates are valid and strictly beat the
recorded prior bounds.
"""
import sys, os, json, itertools

PRIOR = {10:66, 11:74, 13:94, 14:98, 16:116}

def rot(v):
    a,b,c = v
    return (-c,-a,-b)

def sub(p,q): return (p[0]-q[0], p[1]-q[1], p[2]-q[2])
def add(p,v): return (p[0]+v[0], p[1]+v[1], p[2]+v[2])

def d2(p,q):
    # squared Euclidean distance on the triangular lattice in cube coords (up to global scale)
    a,b,c = sub(p,q)
    return a*a+b*b+c*c

def load(path):
    pts=[]; n=None; k=None
    for line in open(path):
        line=line.strip()
        if not line: continue
        if line.startswith('#'):
            for tok in line.replace('#','').split():
                if tok.startswith('n='): n=int(tok[2:])
                if tok.startswith('size='): k=int(tok[5:])
            continue
        a,b,c = map(int, line.split())
        pts.append((a,b,c))
    return n,k,pts

def check(path):
    n,k,pts = load(path)
    assert n is not None and k is not None, "missing header"
    S = set(pts)
    assert len(S)==len(pts), "duplicate points"
    assert len(S)==k, "declared size %d != %d listed points"%(k,len(S))
    for p in pts:
        assert sum(p)==0, "not a cube coordinate: %r"%(p,)
        assert max(abs(x) for x in p) <= n, "point outside H(%d): %r"%(n,p)
    # exhaustive equilateral test via the 60-degree rotation map
    bad = None
    for p in pts:
        for q in pts:
            if p==q: continue
            r = add(p, rot(sub(q,p)))
            if r in S and r!=p and r!=q:
                bad = (p,q,r); break
        if bad: break
    if bad is not None:
        p,q,r = bad
        assert d2(p,q)==d2(q,r)==d2(p,r), "internal: rotation flag not equilateral"
        return n,k,False,bad
    # independent cross-check: equal pairwise squared distances over all triples (small sets)
    if len(pts) <= 180:
        for p,q,r in itertools.combinations(pts,3):
            if d2(p,q)==d2(q,r)==d2(p,r):
                return n,k,False,(p,q,r)
    return n,k,True,None

def main():
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)),'sets')
    files = sorted(f for f in os.listdir(base) if f.endswith('.txt'))
    assert files, "no certificates found"
    results={}
    for f in files:
        n,k,ok,bad = check(os.path.join(base,f))
        if not ok:
            print("[VERIFY FAIL] equilateral triangle in %s: %r"%(f,bad)); sys.exit(1)
        results[n]=k
        print("  H(%d): %d points, equilateral-triangle-free  (prior best %s)"%(n,k,PRIOR.get(n,'?')))
    for n,k in results.items():
        if n in PRIOR and k <= PRIOR[n]:
            print("[VERIFY FAIL] a(%d) >= %d does not strictly beat prior %d"%(n,k,PRIOR[n])); sys.exit(1)
    # fail-closed mutation tests
    import copy
    # mutation 1: a known equilateral triple must be rejected
    tri = [(0,0,0),(1,-1,0),(1,0,-1)]
    assert d2(tri[0],tri[1])==d2(tri[1],tri[2])==d2(tri[0],tri[2]), "mutation setup broken"
    S=set(tri); found=False
    for p in tri:
        for q in tri:
            if p==q: continue
            r=add(p,rot(sub(q,p)))
            if r in S and r!=p and r!=q: found=True
    if not found:
        print("[VERIFY FAIL] mutation test: rotation detector missed a unit equilateral triangle"); sys.exit(1)
    # mutation 2: a tilted (non-axis-aligned) equilateral triangle must be rejected
    p=(0,0,0); v=(2,-1,-1); q=add(p,v); r=add(p,rot(v))
    assert d2(p,q)==d2(q,r)==d2(p,r)
    S={p,q,r}; found=False
    for x in S:
        for y in S:
            if x==y: continue
            z=add(x,rot(sub(y,x)))
            if z in S and z!=x and z!=y: found=True
    if not found:
        print("[VERIFY FAIL] mutation test: tilted equilateral triangle not detected"); sys.exit(1)
    print("[VERIFY PASS]")
    sys.exit(0)

main()
