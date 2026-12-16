#!/usr/bin/env python3
"""Zero-dependency exact verifier for Integer Heffter Array Sets IHS(m,3;c).

Definition (Morini & Pellegrini, arXiv:2510.08302, Def. 1.4):
An IHS(m,n;c) is a collection of c arrays of size m x n such that
 (a) the entries are the elements of a subset Omega of Z with {Omega,-Omega}
     a partition of {+-1,...,+-mnc}  (i.e. |Omega|=mnc and the absolute values
     of the entries are exactly 1,2,...,mnc, each once);
 (b) every element of Omega occurs once, in a unique array;
 (c) in every array, each row sum and each column sum is 0.
"""
import json, os, sys

def check(m, c, arrays):
    n = 3
    N = m * n * c
    if len(arrays) != c:
        return False, "wrong number of arrays"
    seen = {}
    for j, A in enumerate(arrays):
        if len(A) != m:
            return False, "array %d has %d rows" % (j, len(A))
        for row in A:
            if len(row) != n:
                return False, "bad row length"
            for e in row:
                if not isinstance(e, int) or e == 0:
                    return False, "non-integer/zero entry"
                a = abs(e)
                if a > N:
                    return False, "entry out of range"
                if a in seen:
                    return False, "repeated absolute value %d" % a
                seen[a] = (j, e)
        for row in A:
            if sum(row) != 0:
                return False, "row sum nonzero in array %d" % j
        for t in range(n):
            if sum(A[i][t] for i in range(m)) != 0:
                return False, "column %d sum nonzero in array %d" % (t, j)
    if set(seen) != set(range(1, N + 1)):
        return False, "support is not {1,...,%d}" % N
    return True, "ok"

def main():
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "designs")
    files = sorted(f for f in os.listdir(d) if f.endswith(".json"))
    if not files:
        print("[VERIFY FAIL] no designs"); sys.exit(1)
    for f in files:
        with open(os.path.join(d, f)) as fh:
            obj = json.load(fh)
        m, c, arrays = obj["m"], obj["c"], obj["arrays"]
        if obj.get("n", 3) != 3:
            print("[VERIFY FAIL] %s: n != 3" % f); sys.exit(1)
        ok, msg = check(m, c, arrays)
        if not ok:
            print("[VERIFY FAIL] %s: %s" % (f, msg)); sys.exit(1)
        print("IHS(%d,3;%d) verified: %d arrays, support {1,...,%d}" % (m, c, c, m * 3 * c))
    # fail-closed mutation tests on the first design
    with open(os.path.join(d, files[0])) as fh:
        obj = json.load(fh)
    m, c = obj["m"], obj["c"]
    import copy
    muts = []
    A = copy.deepcopy(obj["arrays"]); A[0][0][0] += 1; muts.append(("row-sum break", A))
    A = copy.deepcopy(obj["arrays"]); A[0][0][0], A[0][1][0] = A[0][1][0], A[0][0][0]
    muts.append(("column swap", A))
    A = copy.deepcopy(obj["arrays"]); A[0][0][0] = -A[0][0][0]; muts.append(("sign flip", A))
    A = copy.deepcopy(obj["arrays"]); A[0][0][0] = A[0][1][1]; muts.append(("duplicate value", A))
    for name, A in muts:
        ok, _ = check(m, c, A)
        if ok:
            print("[VERIFY FAIL] mutation '%s' accepted" % name); sys.exit(1)
    # column swap between two rows of same array keeps row sums but breaks nothing?
    print("[VERIFY PASS]")
    sys.exit(0)

main()
