#!/usr/bin/env python3
"""Exact verification of matched integer pairs (Definition 3.1, arXiv:2512.08830v2).

A pair of integer sequences k_0,...,k_{n-1} and k'_1,...,k'_{n-1} (n odd) is a
MATCHED INTEGER PAIR of length n if:
 (I1) k_0..k_{n-1} are distinct mod n, and the cyclic sums k_i+k_{i+1} are distinct mod n;
 (I2) sum_i k_i = 0 (as integers);
 (I3) the unique term k_s divisible by n equals 0 exactly;
 (I4) k'_1..k'_{n-1} is an ordering of the terms k_r (r != s) with k'_1 = k_0, k'_{n-1} = k_{n-1};
 (I5) as multisets of integers, {{k_r+k_{r+1} : 0<=r<=n-1}} = {{0}} + {{k'_i+k'_{i+1} : 1<=i<=n-1}},
      where k_n = k_0 and k'_n = k'_1.
By Lemma 3.3 (cyclic lifting), existence for length n implies that every finite group G
with a normal subgroup H of odd order and G/H = Z_n is harmoniously matched (hence
R-harmonious whenever the Hall-Paige condition holds).
"""
import json, sys, os

def check_pair(n, k, kp, strict=True):
    errs = []
    if len(k) != n: errs.append("len k")
    if len(kp) != n-1: errs.append("len kp")
    if errs: return errs
    if len(set(x % n for x in k)) != n: errs.append("I1a: k not distinct mod n")
    cs = [(k[i] + k[(i+1) % n]) % n for i in range(n)]
    if len(set(cs)) != n: errs.append("I1b: cyclic sums not distinct mod n")
    if sum(k) != 0: errs.append("I2: sum != 0")
    idx = [i for i, x in enumerate(k) if x % n == 0]
    if len(idx) != 1: errs.append("I3: not a unique term divisible by n")
    elif k[idx[0]] != 0: errs.append("I3: that term is not 0")
    if len(idx) == 1:
        s = idx[0]
        if sorted(kp) != sorted(k[:s] + k[s+1:]): errs.append("I4a: kp not an ordering of k minus k_s")
    if kp[0] != k[0]: errs.append("I4b: kp_1 != k_0")
    if kp[-1] != k[n-1]: errs.append("I4b: kp_{n-1} != k_{n-1}")
    A = sorted(k[i] + k[(i+1) % n] for i in range(n))
    B = sorted([0] + [kp[i] + kp[(i+1) % (n-1)] for i in range(n-1)])
    if A != B: errs.append("I5: sum multisets differ")
    return errs

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "sequences", "matched_integer_pairs.json")
    data = json.load(open(path))
    ok = True
    for rec in data["pairs"]:
        n = rec["n"]; k = rec["k"]; kp = rec["k_prime"]
        e = check_pair(n, k, kp)
        print("n=%-5d %s" % (n, "verified" if not e else "FAIL " + "; ".join(e)))
        if e: ok = False

    # ---- fail-closed mutation tests (each must be rejected) ----
    base = data["pairs"][0]
    n0, k0, kp0 = base["n"], list(base["k"]), list(base["k_prime"])
    muts = []
    m1 = list(k0); m1[0] += n0; muts.append(("shift k_0 by n (breaks I2/I5)", n0, m1, kp0))
    m2 = list(k0); i = m2.index(0); m2[i] = n0; muts.append(("replace 0 by n (breaks I3)", n0, m2, kp0))
    m3 = list(kp0); m3[1], m3[2] = m3[2], m3[1]; muts.append(("swap two kp terms (breaks I5)", n0, k0, m3))
    m4 = list(kp0); m4 = m4[1:] + m4[:1]; muts.append(("rotate kp (breaks I4b)", n0, k0, m4))
    m5 = list(k0); m5[1], m5[2] = m5[2], m5[1]; muts.append(("swap two k terms (breaks I1b/I5)", n0, m5, kp0))
    for name, nn, a, b in muts:
        e = check_pair(nn, a, b)
        print("mutation [%s]: %s" % (name, "rejected" if e else "ACCEPTED (BAD)"))
        if not e: ok = False

    if ok:
        print("[VERIFY PASS]")
        return 0
    print("[VERIFY FAIL]")
    return 1

if __name__ == "__main__":
    sys.exit(main())
