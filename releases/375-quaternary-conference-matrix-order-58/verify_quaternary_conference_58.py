#!/usr/bin/env python3
"""Exact verification: quaternary conference matrix of order 58.

C is 58x58 with entries in {0, 1, -1, i, -i}, zero diagonal, all off-diagonal
entries of modulus 1, and C C^* = 57 * I_58.

All arithmetic is exact over the Gaussian integers Z[i] (pairs of Python ints).
No third-party dependencies. Prints [VERIFY PASS] and exits 0 only on success.
"""
import sys, os

N = 58
TOK = {"0": (0, 0), "1": (1, 0), "-1": (-1, 0), "i": (0, 1), "-i": (0, -1)}

def load(path):
    with open(path) as f:
        rows = [ln.split() for ln in f if ln.strip()]
    if len(rows) != N:
        raise ValueError("expected %d rows, got %d" % (N, len(rows)))
    M = []
    for r in rows:
        if len(r) != N:
            raise ValueError("expected %d entries per row" % N)
        M.append([TOK[t] for t in r])
    return M

def check(M):
    """Return (ok, reason). Exact Gaussian-integer checks."""
    # entry alphabet / zero diagonal / unimodular off-diagonal
    for r in range(N):
        for c in range(N):
            a, b = M[r][c]
            n = a * a + b * b
            if r == c:
                if n != 0:
                    return False, "diagonal entry (%d,%d) is nonzero" % (r, c)
            else:
                if n != 1:
                    return False, "off-diagonal entry (%d,%d) not of modulus 1" % (r, c)
    # C C^* = 57 I  (exact)
    for r in range(N):
        for c in range(N):
            sr = 0
            si = 0
            Mr = M[r]
            Mc = M[c]
            for k in range(N):
                a, b = Mr[k]
                x, y = Mc[k]          # conjugate of M[c][k] is (x, -y)
                sr += a * x + b * y
                si += b * x - a * y
            tgt = 57 if r == c else 0
            if sr != tgt or si != 0:
                return False, "Gram entry (%d,%d) = %d%+di, expected %d" % (r, c, sr, si, tgt)
    return True, "ok"

def main():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "matrices", "C58.txt")
    M = load(path)
    ok, why = check(M)
    if not ok:
        print("[VERIFY FAIL] " + why)
        return 1

    # ---- fail-closed mutation tests: the checker must REJECT corrupted input ----
    import copy
    muts = []
    # 1. flip sign of one off-diagonal entry
    m1 = copy.deepcopy(M); a, b = m1[0][1]; m1[0][1] = (-a, -b); muts.append(("sign flip", m1))
    # 2. rotate one entry by i
    m2 = copy.deepcopy(M); a, b = m2[3][7]; m2[3][7] = (-b, a); muts.append(("multiply by i", m2))
    # 3. zero out an off-diagonal entry
    m3 = copy.deepcopy(M); m3[20][41] = (0, 0); muts.append(("zeroed entry", m3))
    # 4. put a 1 on the diagonal
    m4 = copy.deepcopy(M); m4[5][5] = (1, 0); muts.append(("nonzero diagonal", m4))
    # 5. swap two rows (breaks the Gram identity)
    m5 = copy.deepcopy(M); m5[0], m5[1] = m5[1], m5[0]; muts.append(("row swap", m5))
    # 6. conjugate a single entry
    m6 = copy.deepcopy(M); a, b = m6[11][30]; m6[11][30] = (a, -b)
    if (a, -b) != (a, b):
        muts.append(("entry conjugated", m6))
    for name, mm in muts:
        mok, _ = check(mm)
        if mok:
            print("[VERIFY FAIL] mutation test did not fail closed: %s" % name)
            return 1

    print("order = 58, entries in {0, 1, -1, i, -i}, zero diagonal")
    print("C C^* = 57 * I_58 verified exactly over Z[i]")
    print("mutation tests rejected: %d/%d" % (len(muts), len(muts)))
    print("[VERIFY PASS]")
    return 0

if __name__ == "__main__":
    sys.exit(main())
