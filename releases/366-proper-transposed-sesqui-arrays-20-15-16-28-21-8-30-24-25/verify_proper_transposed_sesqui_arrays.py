#!/usr/bin/env python3
"""Exact verification of proper transposed sesqui arrays.

A (v,e,-,lcc,lrc : r x c) transposed sesqui array is an r x c array on v symbols
such that:
  (binary)        no symbol occurs twice in any row or any column;
  (equireplicate) every symbol occurs exactly e times;
  (CC)  any two distinct columns share exactly lcc symbols;
  (RC)  any row and any column share exactly lrc symbols.
It is PROPER if property (RR) fails, i.e. the number of symbols shared by two
distinct rows is not the same for all row pairs.
"""
import os, sys, itertools

CASES = [
    ("designs/array_20_15_16.txt", 20, 15, 16, 12, 11, 12),
    ("designs/array_28_21_8.txt",  28, 21,  8,  6, 15,  6),
    ("designs/array_30_24_25.txt", 30, 24, 25, 20, 19, 20),
]

def read(path):
    with open(path) as f:
        rows = [[int(x) for x in ln.split()] for ln in f if ln.strip()]
    return rows

def check(A, v, r, c, e, lcc, lrc, quiet=False):
    """Return None if A is a proper transposed sesqui array, else a reason string."""
    if len(A) != r:
        return "row count %d != %d" % (len(A), r)
    for i, row in enumerate(A):
        if len(row) != c:
            return "row %d length %d != %d" % (i, len(row), c)
    flat = [x for row in A for x in row]
    if min(flat) < 0 or max(flat) >= v:
        return "symbol out of range 0..%d" % (v - 1)
    # binary: rows
    for i, row in enumerate(A):
        if len(set(row)) != c:
            return "row %d repeats a symbol" % i
    # binary: columns
    cols = [[A[i][j] for i in range(r)] for j in range(c)]
    for j, col in enumerate(cols):
        if len(set(col)) != r:
            return "column %d repeats a symbol" % j
    # equireplicate
    for s in range(v):
        n = flat.count(s)
        if n != e:
            return "symbol %d occurs %d times, expected e=%d" % (s, n, e)
    rowsets = [set(row) for row in A]
    colsets = [set(col) for col in cols]
    # (CC)
    for j1, j2 in itertools.combinations(range(c), 2):
        m = len(colsets[j1] & colsets[j2])
        if m != lcc:
            return "columns %d,%d share %d symbols, expected lcc=%d" % (j1, j2, m, lcc)
    # (RC)
    for i in range(r):
        for j in range(c):
            m = len(rowsets[i] & colsets[j])
            if m != lrc:
                return "row %d / column %d share %d symbols, expected lrc=%d" % (i, j, m, lrc)
    # proper: (RR) must FAIL
    rr = set()
    for i1, i2 in itertools.combinations(range(r), 2):
        rr.add(len(rowsets[i1] & rowsets[i2]))
    if len(rr) < 2:
        return "property (RR) holds (lrr=%s): array is not proper" % sorted(rr)
    if not quiet:
        print("    (RR) fails: row-pair intersection sizes = %s  -> PROPER" % sorted(rr))
    return None

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    ok = True
    arrays = []
    for path, v, r, c, e, lcc, lrc in CASES:
        full = os.path.join(base, path)
        A = read(full)
        print("  (v,r,c)=(%d,%d,%d)  e=%d  lcc=%d  lrc=%d" % (v, r, c, e, lcc, lrc))
        res = check(A, v, r, c, e, lcc, lrc)
        if res is not None:
            print("    FAIL: %s" % res); ok = False
        else:
            print("    OK: proper transposed sesqui array verified")
        arrays.append((A, v, r, c, e, lcc, lrc))

    # fail-closed mutation tests: every perturbation must be rejected
    print("  mutation tests (all must be REJECTED):")
    nmut = 0
    for (A, v, r, c, e, lcc, lrc) in arrays:
        # 1. swap two entries within a column (breaks RC and/or row binarity)
        B = [row[:] for row in A]
        B[0][0], B[1][0] = B[1][0], B[0][0]
        muts = [("swap two cells in column 0", B)]
        # 2. relabel one cell to another symbol
        B2 = [row[:] for row in A]
        B2[0][0] = (B2[0][0] + 1) % v
        muts.append(("retag one cell", B2))
        # 3. delete a row
        muts.append(("drop last row", [row[:] for row in A[:-1]]))
        # 4. transpose-like scramble: reverse one row
        B4 = [row[:] for row in A]
        B4[0] = B4[0][::-1]
        muts.append(("reverse row 0", B4))
        for name, M in muts:
            res = check(M, v, r, c, e, lcc, lrc, quiet=True)
            nmut += 1
            if res is None:
                print("    FAIL: mutation '%s' on (%d,%d,%d) was ACCEPTED" % (name, v, r, c))
                ok = False
    if ok:
        print("    all %d mutations rejected" % nmut)
    # positive control: the checker must accept a genuine non-proper design
    # (a 4x4 Latin square is a transposed sesqui array with RR holding -> rejected as non-proper)
    L = [[(i + j) % 4 for j in range(4)] for i in range(4)]
    res = check(L, 4, 4, 4, 4, 4, 4, quiet=True)
    if res is None or "not proper" not in res:
        print("    FAIL: properness control gave %r" % res); ok = False
    else:
        print("    properness control OK (4x4 Latin square rejected as non-proper)")

    if ok:
        print("[VERIFY PASS]")
        return 0
    print("[VERIFY FAIL]")
    return 1

if __name__ == "__main__":
    sys.exit(main())
