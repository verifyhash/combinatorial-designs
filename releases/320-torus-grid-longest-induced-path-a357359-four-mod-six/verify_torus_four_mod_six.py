#!/usr/bin/env python3
"""Checks a(n) >= 2n(n-1)/3 - 1 for n = 4 (mod 6), n >= 10: induced paths in the n X n torus grid.
usage: python3 -I verify_torus_four_mod_six.py
1. for every n = 4 (mod 6), 10 <= n <= NMAX, the closed-form cell set is built, every step of the
   proof in README.md is tested, and the path is checked cell by cell (adjacent iff consecutive);
2. every path in sets/ is read and checked the same way, and must equal the closed form;
3. damaged paths must be rejected."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); NMAX = 310

def fail(m): sys.exit("[VERIFY FAIL] " + m)
def value(n): return 2*n*(n-1)//3 - 1
def nbrs(n, p):
    r, c = p
    return (((r+1) % n, c), ((r-1) % n, c), (r, (c+1) % n), (r, (c-1) % n))

def check_path(n, k, P):
    if len(P) != k or len(set(P)) != k: return False
    if any(not (0 <= r < n and 0 <= c < n) for r, c in P): return False
    pos = {p: i for i, p in enumerate(P)}
    for i, p in enumerate(P):
        if {pos[q] for q in nbrs(n, p) if q in pos} != {j for j in (i-1, i+1) if 0 <= j < k}: return False
    return True

def two_cycles(n):
    """cells (r, c) with (c - 2r) mod n a filled position of the word X.X.(XX.)^a, n = 3a+4."""
    W = "X.X." + "XX."*((n-4)//3)
    return {(r, (x+2*r) % n) for r in range(n) for x, ch in enumerate(W) if ch == "X"}

def component(n, S, s):
    seen = {s}; todo = [s]
    while todo:
        for q in nbrs(n, todo.pop()):
            if q in S and q not in seen: seen.add(q); todo.append(q)
    return seen

def family(n):
    S = two_cycles(n)
    if len(S) != value(n)+1 or any(sum(q in S for q in nbrs(n, p)) != 2 for p in S): fail("degrees n=%d" % n)
    A, B = component(n, S, (0, 0)), component(n, S, (0, 2))
    if A & B or len(A) != len(B) or len(A)+len(B) != len(S): fail("two cycles n=%d" % n)
    if (1, 0) not in A or (1, 2) not in B or (0, 1) in S: fail("changed cells n=%d" % n)
    S -= {(1, 0), (1, 2)}; S.add((0, 1))
    P = [(1, n-1)]; seen = {P[0]}
    while True:
        x = [q for q in nbrs(n, P[-1]) if q in S and q not in seen]
        if not x: break
        if len(x) > 1: fail("branch n=%d" % n)
        P.append(x[0]); seen.add(x[0])
    if P[-1] != (2, 2): fail("last cell n=%d" % n)
    return P

def load(n):
    with open(os.path.join(HERE, "sets", "n%d.txt" % n)) as f:
        return [tuple(map(int, l.split())) for l in f if l.strip()]

def main():
    for n in range(10, NMAX+1, 6):
        if not check_path(n, value(n), family(n)): fail("family n=%d" % n)
    print("closed form: induced paths with 2n(n-1)/3 - 1 cells for all n = 4 mod 6, 10 <= n <= %d" % NMAX, flush=True)
    ns = sorted(int(f[1:-4]) for f in os.listdir(os.path.join(HERE, "sets")))
    if ns != [22, 28, 34, 40, 46, 52, 58, 64]: fail("sets")
    for n in ns:
        P = load(n); k = len(P)
        if k != value(n) or not check_path(n, k, P) or P != family(n): fail("path n=%d" % n)
        Q = list(P); Q[3], Q[k//2] = Q[k//2], Q[3]; S = set(P)
        chord = next(q for q in ((r, c) for r in range(n) for c in range(n)) if q not in S
                     and any(p in nbrs(n, q) and abs(p[0]-q[0])+abs(p[1]-q[1]) == n-1 for p in P[1:-1]))
        for m in (P[:-1]+[P[0]], Q, P[:-1]+[chord], P+[chord], P[:-1]+[(n, 0)], P[:-1], P[1:]):
            if check_path(n, k, m) or (len(m) == k+1 and check_path(n, k+1, m)): fail("mutation accepted")
        print("n=%d: %d cells (lower bound), 7 damaged copies rejected" % (n, k), flush=True)
    print("[VERIFY PASS]")
if __name__ == "__main__": main()
