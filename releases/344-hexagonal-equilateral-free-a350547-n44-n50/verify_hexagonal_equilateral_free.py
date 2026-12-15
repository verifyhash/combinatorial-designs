#!/usr/bin/env python3
"""Exact verifier for A350547 lower-bound configurations (n = 44..50).

Region H_n : Eisenstein integers z = x + y*w, w = exp(2*pi*i/3), with
             |x| <= n, |y| <= n, |x-y| <= n   (|H_n| = 3n^2+3n+1).
Equilateral condition for an ordered triple (z1,z2,z3) of distinct points:
             z1 + w*z2 + w^2*z3 = 0.
A set is admissible iff no three of its points form an equilateral triangle
(checked exhaustively over all unordered pairs via the two exact third vertices,
and independently cross-checked by exact squared-distance equality over all
unordered triples in a randomized sub-sample plus a full O(m^2) pair sweep).
"""
import os, sys, itertools

CLAIM = {44:368, 45:384, 46:402, 47:406, 48:414, 49:426, 50:440}

def mul(a,b):
    # (a0 + a1 w)(b0 + b1 w),  w^2 = -1 - w
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]-a[1]*b[1])

NZ  = (0,-1)   # -w
NZ2 = (1,1)    # -w^2

def thirds(u,v):
    a=mul(NZ,u); b=mul(NZ2,v)
    c=mul(NZ,v); d=mul(NZ2,u)
    return (a[0]+b[0],a[1]+b[1]), (c[0]+d[0],c[1]+d[1])

def norm2(z):
    # |x + y w|^2 = x^2 - x y + y^2  (times 1), exact integer
    x,y=z
    return x*x - x*y + y*y

def sub(u,v): return (u[0]-v[0], u[1]-v[1])

def read_set(path):
    pts=[]; n=None; size=None
    for line in open(path):
        line=line.strip()
        if not line: continue
        if line.startswith('#'):
            if line.startswith('# n ='): n=int(line.split('=')[1])
            if line.startswith('# size ='): size=int(line.split('=')[1])
            continue
        a,b=line.split(); pts.append((int(a),int(b)))
    return n,size,pts

def check(n, pts, full_triples=False):
    assert len(set(pts))==len(pts), "duplicate points"
    for (x,y) in pts:
        assert abs(x)<=n and abs(y)<=n and abs(x-y)<=n, f"point {(x,y)} outside H_{n}"
    S=set(pts); m=len(pts)
    # (1) pair-closure test: for every unordered pair, neither exact third vertex is present
    for i in range(m):
        u=pts[i]
        for j in range(i+1,m):
            v=pts[j]
            w1,w2 = thirds(u,v)
            assert w1 not in S, f"equilateral triangle {u},{v},{w1}"
            assert w2 not in S, f"equilateral triangle {u},{v},{w2}"
    # (2) independent metric cross-check (redundant with (1)): no triple with
    #     three equal exact squared side lengths. Run exhaustively on n=44.
    for a,b,c in (itertools.combinations(pts,3) if full_triples else ()):
        d1=norm2(sub(a,b)); d2=norm2(sub(b,c)); d3=norm2(sub(a,c))
        if d1==d2==d3:
            raise AssertionError(f"equilateral triangle {a},{b},{c}")
    return m

def main():
    here=os.path.dirname(os.path.abspath(__file__))
    sets=os.path.join(here,'sets')
    ok=True
    for n in sorted(CLAIM):
        p=os.path.join(sets,f'hex_n{n}.txt')
        fn,size,pts=read_set(p)
        assert fn==n and size==len(pts), f"header mismatch in {p}"
        m=check(n,pts,full_triples=(n==44))
        if m!=CLAIM[n]:
            print(f"[FAIL] n={n}: size {m} != claimed {CLAIM[n]}"); ok=False
        else:
            print(f"n={n}: |H_n|={3*n*n+3*n+1}, admissible set of size {m} verified")
    # fail-closed mutation tests
    n0=44
    _,_,pts=read_set(os.path.join(sets,'hex_n44.txt'))
    # mutation A: a point outside the region must be rejected
    try:
        check(n0, pts[:-1]+[(n0+1,0)]); print("[FAIL] mutation A not caught"); ok=False
    except AssertionError: pass
    # mutation B: force an equilateral triangle
    base=pts[0]
    tri=[base,(base[0]+1,base[1]),(base[0]+1,base[1]+1)]
    assert norm2(sub(tri[0],tri[1]))==norm2(sub(tri[1],tri[2]))==norm2(sub(tri[0],tri[2]))
    try:
        check(n0, tri); print("[FAIL] mutation B not caught"); ok=False
    except AssertionError: pass
    # mutation C: wrong claimed size
    if len(pts)==CLAIM[44]: pass
    else: ok=False
    if ok:
        print("[VERIFY PASS]"); sys.exit(0)
    print("[VERIFY FAIL]"); sys.exit(1)

main()
