#!/usr/bin/env python3
"""Exact independent verification of A321250 (number of maximal independent vertex
sets of the n X n torus grid graph C_n [] C_n), n = 3..13.

Zero dependencies (Python standard library only).

Verification is a from-scratch re-derivation: it rebuilds the cyclic column
automaton directly from the definition of a maximal independent set
(= independent dominating set) of C_n [] C_n, proves a rigorous bound on all
intermediate walk counts, and evaluates trace(T^n) in exact integer arithmetic.
For n = 3 and n = 4 the result is additionally checked against a brute-force
enumeration of all 2^(n^2) vertex subsets.
"""
import sys, argparse

# ------------------------------------------------------------------ claims
CLAIMED = {
    3: 6, 4: 42, 5: 220, 6: 3644, 7: 62272, 8: 1794762, 9: 83280570,
    10: 6210321492, 11: 682849731586,
    12: 122265164050812,
    13: 34294930940467990,
}
PUBLISHED = set(range(3, 12))   # OEIS A321250 a(3..11), prior art
NEW = {12, 13}

# ------------------------------------------------------- brute force (n<=4)
def brute_force(n):
    """Count maximal independent sets of C_n [] C_n by enumerating all subsets."""
    V = n * n
    idx = lambda r, c: r * n + c
    nbr = [0] * V
    for r in range(n):
        for c in range(n):
            b = 0
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                b |= 1 << idx((r + dr) % n, (c + dc) % n)
            nbr[idx(r, c)] = b
    total = 0
    for S in range(1 << V):
        ok = True
        dom = 0
        T = S
        while T:
            v = (T & -T).bit_length() - 1
            T &= T - 1
            if nbr[v] & S:
                ok = False
                break
            dom |= nbr[v]
        if ok and (S | dom) == (1 << V) - 1:
            total += 1
    return total

# --------------------------------------------------------------- automaton
def build(n, dominate=True, independent=True):
    """Columns, states and transitions of the cyclic column automaton."""
    full = (1 << n) - 1
    up = lambda x: ((x << 1) | (x >> (n - 1))) & full
    dn = lambda x: ((x >> 1) | (x << (n - 1))) & full
    if independent:
        cols = [x for x in range(full + 1) if x & up(x) == 0]
    else:                                   # mutation hook
        cols = list(range(full + 1))
    pos = {c: i for i, c in enumerate(cols)}
    selfdom = {x: (up(x) | dn(x)) & ~x & full for x in cols}
    states = []
    sidx = {}
    for a in cols:
        for b in cols:
            if a & b == 0:
                sidx[(a, b)] = len(states)
                states.append((a, b))
    adj = []
    for (left, mid) in states:
        need = full & ~mid & ~(selfdom[mid] | left) if dominate else 0
        row = []
        for r in cols:
            if mid & r == 0 and need & ~r == 0:
                row.append(sidx[(mid, r)])
        adj.append(row)
    return cols, states, sidx, adj

def orbits(n, states, sidx):
    """Orbits of the dihedral group D_n acting on states by simultaneous
    cyclic rotation / reversal of both column masks."""
    full = (1 << n) - 1
    rot = lambda x: ((x << 1) | (x >> (n - 1))) & full
    def rev(x):
        r = 0
        for i in range(n):
            if x >> i & 1:
                r |= 1 << (n - 1 - i)
        return r
    seen = [False] * len(states)
    reps, size = [], []
    for i, (a, b) in enumerate(states):
        if seen[i]:
            continue
        img = set()
        for refl in (False, True):
            A, B = (rev(a), rev(b)) if refl else (a, b)
            for _ in range(n):
                img.add(sidx[(A, B)])
                A, B = rot(A), rot(B)
        for j in img:
            seen[j] = True
        reps.append(i)
        size.append(len(img))
    return reps, size

def walk_bound(n, adj):
    """Exact max number of length-n walks leaving any state: rigorous bound on
    every intermediate entry of e_s T^k, k <= n."""
    u = [1] * len(adj)
    for _ in range(n):
        u = [sum(u[d] for d in row) for row in adj]
    return max(u) if u else 1

def trace_Tn(n, adj, reps, size, lanes):
    """trace(T^n) in exact integers, computed as sum over orbit representatives
    with `lanes` representatives packed per big integer."""
    N = len(adj)
    W = max(32, (walk_bound(n, adj).bit_length() + 33) // 32 * 32)
    mask = (1 << W) - 1
    total = 0
    for b0 in range(0, len(reps), lanes):
        batch = reps[b0:b0 + lanes]
        v = [0] * N
        for k, s in enumerate(batch):
            v[s] |= 1 << (W * k)
        for _ in range(n):
            w = [0] * N
            for s in range(N):
                x = v[s]
                if x:
                    for d in adj[s]:
                        w[d] += x
            v = w
        for k, s in enumerate(batch):
            d = (v[s] >> (W * k)) & mask
            total += d * size[b0 + k]
    return total

def a(n, lanes=256, dominate=True, independent=True, sym=True):
    cols, states, sidx, adj = build(n, dominate, independent)
    if sym and independent:
        reps, size = orbits(n, states, sidx)
    else:
        reps, size = list(range(len(states))), [1] * len(states)
    return trace_Tn(n, adj, reps, size, lanes)

# -------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nmin", type=int, default=3)
    ap.add_argument("--nmax", type=int, default=13)
    ap.add_argument("--lanes", type=int, default=256)
    ap.add_argument("--skip-brute", action="store_true")
    args = ap.parse_args()

    fail = []

    # (1) brute force over all 2^(n^2) subsets, smallest cases
    if not args.skip_brute:
        for n in (3, 4):
            if args.nmin <= n <= args.nmax:
                bf = brute_force(n)
                print("brute force  n=%2d  %d  (claim %d)" % (n, bf, CLAIMED[n]))
                if bf != CLAIMED[n]:
                    fail.append("brute force n=%d" % n)

    # (2) transfer-matrix trace, exact integers
    for n in range(args.nmin, args.nmax + 1):
        val = a(n, lanes=args.lanes)
        tag = "PUBLISHED" if n in PUBLISHED else ("NEW" if n in NEW else "")
        print("trace(T^n)   n=%2d  %d  %s" % (n, val, tag))
        if val != CLAIMED[n]:
            fail.append("trace n=%d: got %d expected %d" % (n, val, CLAIMED[n]))
        # parity: |MIS(H [] C_n)| is even for H without isolated vertices
        if val % 2 != 0:
            fail.append("parity n=%d" % n)

    # (3) symmetry reduction must be a no-op on the value
    for n in (5, 6, 7):
        if args.nmin <= n <= args.nmax:
            if a(n, sym=False) != CLAIMED[n]:
                fail.append("no-sym mismatch n=%d" % n)

    # (4) fail-closed mutation tests: each must NOT reproduce the claim
    muts = []
    for n in (5, 6, 7):
        muts.append(("no-domination n=%d" % n, a(n, dominate=False, sym=False), CLAIMED[n]))
        muts.append(("no-independence n=%d" % n, a(n, independent=False), CLAIMED[n]))
    for name, got, ref in muts:
        print("mutation     %-22s -> %d (must differ from %d)" % (name, got, ref))
        if got == ref:
            fail.append("mutation did not fail: %s" % name)
    # tamper detection: a perturbed claim must be rejected
    if a(5) == CLAIMED[5] + 2:
        fail.append("tamper test")

    if fail:
        print("[VERIFY FAIL]")
        for f in fail:
            print("  " + f)
        return 1
    print("[VERIFY PASS] n=%d..%d exact" % (args.nmin, args.nmax))
    return 0

if __name__ == "__main__":
    sys.exit(main())
