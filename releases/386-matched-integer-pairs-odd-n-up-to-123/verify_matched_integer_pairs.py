#!/usr/bin/env python3
"""Exact verification of matched integer pairs (Definition 3.1 of arXiv:2512.08830v2).

A pair of integer sequences k_0,...,k_{n-1} and k'_1,...,k'_{n-1} (n odd) is a
MATCHED INTEGER PAIR of length n if:
 (I1) k_0,...,k_{n-1} are distinct mod n, and the cyclic sums k_r + k_{r+1} are distinct mod n;
 (I2) k_0 + ... + k_{n-1} = 0  (over Z);
 (I3) the unique term k_s divisible by n equals 0;
 (I4) k'_1,...,k'_{n-1} is an ordering of the terms k_r (r != s) with k'_1 = k_0, k'_{n-1} = k_{n-1};
 (I5) as multisets of INTEGERS, {{k_r + k_{r+1} : 0<=r<=n-1}} = {{0}} u {{k'_i + k'_{i+1} : 1<=i<=n-1}},
      with k_n = k_0 and k'_n = k'_1.

Prints [VERIFY PASS] and exits 0 only if every stored pair satisfies (I1)-(I5) exactly.
Zero dependencies (standard library only); exact integer arithmetic, no floating point.
"""
import json, os, sys
from collections import Counter

def check(k, kp, n):
    if len(k) != n or len(kp) != n - 1:
        return "length mismatch"
    if n % 2 == 0 or n < 5:
        return "n must be odd and >= 5"
    # (I1)
    if len({x % n for x in k}) != n:
        return "I1: terms not distinct mod n"
    if len({(k[i] + k[(i + 1) % n]) % n for i in range(n)}) != n:
        return "I1: cyclic sums not distinct mod n"
    # (I2)
    if sum(k) != 0:
        return "I2: terms do not sum to 0"
    # (I3)
    zs = [i for i, x in enumerate(k) if x % n == 0]
    if len(zs) != 1:
        return "I3: not exactly one term divisible by n"
    s = zs[0]
    if k[s] != 0:
        return "I3: the term divisible by n is not 0"
    # (I4)
    if Counter(kp) != Counter(k[:s] + k[s + 1:]):
        return "I4: k' is not an ordering of the remaining terms"
    if kp[0] != k[0] or kp[-1] != k[n - 1]:
        return "I4: endpoint conditions fail"
    # (I5)
    A = Counter(k[i] + k[(i + 1) % n] for i in range(n))
    B = Counter(kp[i] + kp[(i + 1) % (n - 1)] for i in range(n - 1))
    B[0] += 1
    if A != B:
        return "I5: integer sum multisets differ"
    return None

def main():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sequences", "matched_integer_pairs.json")
    data = json.load(open(path))
    ns = sorted(int(x) for x in data)
    if not ns:
        print("[VERIFY FAIL] no data"); sys.exit(1)
    for n in ns:
        e = data[str(n)]
        err = check(e["k"], e["k_prime"], n)
        if err:
            print("[VERIFY FAIL] n=%d: %s" % (n, err)); sys.exit(1)
        print("n=%-5d matched integer pair OK" % n)

    # fail-closed mutation tests: each perturbation MUST be rejected
    n0 = ns[0]; k0 = list(data[str(n0)]["k"]); p0 = list(data[str(n0)]["k_prime"])
    muts = []
    m = list(k0); m[3] += n0; m[4] -= n0; muts.append(("shift two terms by n", m, list(p0)))
    m = list(k0); m[2], m[3] = m[3], m[2]; muts.append(("swap two terms", m, list(p0)))
    m = list(p0); m[2], m[3] = m[3], m[2]; muts.append(("swap in k'", list(k0), m))
    m = list(k0); m[5] += 1; muts.append(("break sum-zero", m, list(p0)))
    m = list(p0); m.reverse(); muts.append(("reverse k'", list(k0), m))
    for name, a, b in muts:
        if check(a, b, n0) is None:
            print("[VERIFY FAIL] mutation test '%s' was accepted" % name); sys.exit(1)
        print("mutation rejected: %s" % name)

    print("verified %d matched integer pairs, lengths n = %s" % (len(ns), ", ".join(map(str, ns))))
    print("[VERIFY PASS]")
    sys.exit(0)

if __name__ == "__main__":
    main()
