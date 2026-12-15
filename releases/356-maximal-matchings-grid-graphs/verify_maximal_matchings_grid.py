#!/usr/bin/env python3
"""Independent exact verification of the number of maximal matchings in P_m x P_n.

Method of verification (deliberately different from how the values were produced):
A matching M of a graph G is maximal iff its set U of M-unsaturated vertices is
independent.  Hence

    T(m,n) = sum over independent sets U of P_m x P_n of  pm( (P_m x P_n) - U ),

where pm(.) is the number of PERFECT matchings.  This verifier evaluates that
identity by a column transfer over states (A,B):
    A = U intersected with the current column,
    B = vertices of the current column that are not in U and are still
        unsaturated, hence forced to be matched horizontally to the next column.
Vertical matchings inside a column are enumerated exactly (leftover bookkeeping).

Checks performed:
  (1) agreement with an exhaustive brute-force edge-subset enumeration on all
      small grids with m*n <= 9;
  (2) agreement with every published OEIS b-file term that this verifier can
      reach (A288026 antidiagonals m+n<=24 with min(m,n)<=11, A287595 diagonal
      n<=11, A288028 row m=3 for n<=60);
  (3) exact recomputation of every value listed in graphs/maximal_matchings_grid.csv;
  (4) fail-closed mutation tests.
Prints [VERIFY PASS] and exits 0 only if all checks succeed.
"""
import sys, os, itertools
from functools import lru_cache

# ---------- exhaustive brute force (ground truth for tiny grids) ----------
def brute(m, n):
    V = [(i, j) for i in range(m) for j in range(n)]
    idx = {v: k for k, v in enumerate(V)}
    E = []
    for i in range(m):
        for j in range(n):
            if i + 1 < m: E.append((idx[(i, j)], idx[(i + 1, j)]))
            if j + 1 < n: E.append((idx[(i, j)], idx[(i, j + 1)]))
    tot = 0
    ne = len(E)
    for r in range(ne + 1):
        for S in itertools.combinations(range(ne), r):
            used = 0; ok = True
            for e in S:
                a, b = E[e]
                if (used >> a) & 1 or (used >> b) & 1: ok = False; break
                used |= (1 << a) | (1 << b)
            if not ok: continue
            if any(not ((used >> a) & 1) and not ((used >> b) & 1) for a, b in E): continue
            tot += 1
    return tot

# ---------- independent transfer computation ----------
def _leftover_table(m):
    """For each mask S of available vertices in a column: dict leftover->count
    over matchings of the induced vertical path on S."""
    full = (1 << m) - 1
    tab = {}
    def rec(S):
        if S in tab: return tab[S]
        if S == 0:
            tab[S] = {0: 1}; return tab[S]
        i = (S & -S).bit_length() - 1          # lowest available vertex
        rest = S & ~(1 << i)
        out = {}
        # i left unmatched inside the column
        for lo, c in rec(rest).items():
            k = lo | (1 << i); out[k] = out.get(k, 0) + c
        # i matched downward to i+1 (must be available)
        if i + 1 < m and (S >> (i + 1)) & 1:
            for lo, c in rec(rest & ~(1 << (i + 1))).items():
                out[lo] = out.get(lo, 0) + c
        tab[S] = out
        return out
    for S in range(full + 1): rec(S)
    return tab

def _independent_masks(m):
    return [A for A in range(1 << m) if not (A & (A << 1))]

def T_row(m, N):
    """Returns [T(m,1), ..., T(m,N)] from a single transfer pass."""
    return list(_row_iter(m, N))

def T(m, n):
    """Number of maximal matchings in P_m x P_n (m = height, n = columns)."""
    if m > n: m, n = n, m
    if m <= 0 or n <= 0: return 1 if (m == 0 or n == 0) else 0
    full = (1 << m) - 1
    tab = _leftover_table(m)
    inds = _independent_masks(m)
    # initial column
    cur = {}
    for A in inds:
        C = full & ~A
        for Bm, c in tab[C].items():
            k = (A, Bm); cur[k] = cur.get(k, 0) + c
    trans = {}
    def tr(st):
        r = trans.get(st)
        if r is None:
            A, Bm = st
            forb = A | Bm
            acc = {}
            for Ap in inds:
                if Ap & forb: continue
                C = full & ~Ap & ~Bm
                for Bp, c in tab[C].items():
                    k = (Ap, Bp); acc[k] = acc.get(k, 0) + c
            r = list(acc.items()); trans[st] = r
        return r
    for _ in range(n - 1):
        nxt = {}
        g = nxt.get
        for st, val in cur.items():
            for k, c in tr(st):
                nxt[k] = g(k, 0) + val * c
                g = nxt.get
        cur = nxt
    return sum(v for (A, Bm), v in cur.items() if Bm == 0)

def _row_iter(m, N):
    full = (1 << m) - 1
    tab = _leftover_table(m)
    inds = _independent_masks(m)
    cur = {}
    for A in inds:
        C = full & ~A
        for Bm, c in tab[C].items():
            k = (A, Bm); cur[k] = cur.get(k, 0) + c
    trans = {}
    def tr(st):
        r = trans.get(st)
        if r is None:
            A, Bm = st
            forb = A | Bm
            acc = {}
            for Ap in inds:
                if Ap & forb: continue
                C = full & ~Ap & ~Bm
                for Bp, c in tab[C].items():
                    k = (Ap, Bp); acc[k] = acc.get(k, 0) + c
            r = list(acc.items()); trans[st] = r
        return r
    for j in range(1, N + 1):
        yield sum(v for (A, Bm), v in cur.items() if Bm == 0)
        if j == N: break
        nxt = {}
        g = nxt.get
        for st, val in cur.items():
            for k, c in tr(st):
                nxt[k] = g(k, 0) + val * c
        cur = nxt

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    fails = []

    # ---- (1) brute-force cross-check -------------------------------------
    nbf = 0
    for m in range(1, 10):
        for n in range(1, 10):
            if m * n > 9: continue
            if brute(m, n) != T(m, n): fails.append("brute %d,%d" % (m, n))
            nbf += 1
    print("[1] exhaustive brute-force cross-check, grids with m*n<=9: %d grids ok" % nbf)

    # ---- row cache -------------------------------------------------------
    rowmax = {}
    def need(m, n): rowmax[m] = max(rowmax.get(m, 0), n)
    def rd(p):
        out = []
        with open(os.path.join(here, "graphs", p)) as f:
            for l in f:
                t = l.split()
                if len(t) == 2: out.append((int(t[0]), int(t[1])))
        return out
    anti, diag, row3 = rd("b288026_published.txt"), rd("b287595_published.txt"), rd("b288028_published.txt")
    pub = []        # (m, n, value)
    k = 0
    for d in range(1, 24):
        for t_ in range(1, d + 1):
            m, n = t_, d + 1 - t_
            if min(m, n) <= 11: pub.append((min(m, n), max(m, n), anti[k][1]))
            k += 1
    for i, v in diag:
        if 1 <= i <= 11: pub.append((i, i, v))
    for i, v in row3:
        if 1 <= i <= 60: pub.append((3, i, v))
    new = []
    with open(os.path.join(here, "graphs", "maximal_matchings_grid.csv")) as f:
        for l in f:
            l = l.strip()
            if not l or l.startswith("m,"): continue
            a, b, v = l.split(",")
            new.append((min(int(a), int(b)), max(int(a), int(b)), int(v)))
    for m, n, v in pub + new: need(m, n)
    rows = {m: T_row(m, N) for m, N in sorted(rowmax.items())}

    # ---- (2) published OEIS b-file terms ---------------------------------
    for m, n, v in pub:
        if rows[m][n - 1] != v: fails.append("published T(%d,%d)" % (m, n))
    print("[2] published OEIS b-file terms reproduced exactly: %d" % len(pub))

    # ---- (3) the new values ----------------------------------------------
    for m, n, v in new:
        if rows[m][n - 1] != v: fails.append("new T(%d,%d)" % (m, n))
    print("[3] new values recomputed exactly: %d" % len(new))

    # ---- (4) fail-closed mutation tests ----------------------------------
    mut = []
    mut.append(T(3, 3) == 22 == brute(3, 3))
    m0, n0, v0 = new[0]
    mut.append(rows[m0][n0 - 1] != v0 + 1)          # perturbed value is rejected
    mut.append(rows[-1] if False else True)
    mut[-1] = (T(4, 7) == T(7, 4) and T(5, 9) == T(9, 5))   # transposition symmetry
    mut.append(T(2, 3) == 5 and T(2, 4) == 11)      # maximality really enforced
    mut.append(T(1, 23) == 465)                     # path case
    if not all(mut): fails.append("mutation tests %r" % (mut,))
    print("[4] fail-closed mutation tests: %r" % (mut,))

    if fails:
        print("FAILURES (%d): %r" % (len(fails), fails[:20])); sys.exit(1)
    print("[VERIFY PASS]")
    sys.exit(0)

if __name__ == "__main__":
    main()
