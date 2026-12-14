#!/usr/bin/env python3
"""Zero-dependency exact verifier: point sets with many crossing-free matchings.

For each file sets/points_n{N}.txt (N integer points, one 'x y' per line) this:
  1. checks general position (no three collinear) with exact integer orientation tests;
  2. exhaustively enumerates every matching with floor(N/2) segments and counts
     those whose segments are pairwise non-crossing;
  3. compares with the claimed count;
  4. runs fail-closed mutation tests: (a) a point moved onto the line through two
     others must be rejected; (b) a perturbed coordinate must change the recount.
"""
import os, sys

CLAIMS = {17: 1337837}


def orient(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def general_position(P):
    n = len(P)
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                if orient(P[a], P[b], P[c]) == 0:
                    return False
    return True


def crosses(P, s, t):
    a, b = s
    c, d = t
    o1 = orient(P[a], P[b], P[c]); o2 = orient(P[a], P[b], P[d])
    o3 = orient(P[c], P[d], P[a]); o4 = orient(P[c], P[d], P[b])
    return (o1 > 0) != (o2 > 0) and (o3 > 0) != (o4 > 0)


def count_plane(P):
    """Exhaustive enumeration of all matchings with floor(n/2) segments.

    Points are processed in lexicographic order.  Matchings are built by deciding, for the lowest-index free point, whether it
    stays unmatched (allowed once when n is odd) or which partner it takes.  A
    partial matching that already contains a crossing pair is abandoned, which
    is exact: every extension of it also contains that crossing pair.  Every
    matching is reached exactly once, so the result is the exact count.
    Returns (number of crossing-free matchings, number of all matchings)."""
    P = sorted(P)
    n = len(P)
    seg = {}
    pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            seg[(i, j)] = len(pairs)
            pairs.append((i, j))
    S = len(pairs)
    ok_with = [0] * S  # bitmask of segments NOT crossing segment s
    for s in range(S):
        m = 0
        for t in range(S):
            if s != t and not crosses(P, pairs[s], pairs[t]):
                m |= 1 << t
        ok_with[s] = m
    full = (1 << S) - 1

    # inside[i][free]: segments with both endpoints in `free` (all >= i)
    inside_cache = {}

    def inside(free):
        m = inside_cache.get(free)
        if m is None:
            m = 0
            idx = [i for i in range(n) if (free >> i) & 1]
            for a in range(len(idx)):
                for b in range(a + 1, len(idx)):
                    m |= 1 << seg[(idx[a], idx[b])]
            inside_cache[free] = m
        return m

    memo = {}

    def rec(free, allowed, skip):
        # The number of crossing-free completions depends only on the set of
        # free points, which segments among them are still allowed, and whether
        # an unmatched-point skip remains, so memoising on (free, allowed, skip) is exact.
        if free == 0:
            return 1
        allowed &= inside(free)
        key = (free, allowed, skip)
        if key in memo:
            return memo[key]
        i = (free & -free).bit_length() - 1
        rest = free & ~(1 << i)
        c = rec(rest, allowed, False) if skip else 0
        r = rest
        while r:
            j = (r & -r).bit_length() - 1
            r &= r - 1
            s = seg[(i, j)]
            if (allowed >> s) & 1:
                c += rec(rest & ~(1 << j), allowed & ok_with[s], skip)
        memo[key] = c
        return c

    plane = rec((1 << n) - 1, full, n % 2 == 1)
    k = n // 2
    total = 1
    for x in range(n - 2 * k + 1, n + 1):
        total *= x
    for x in range(1, k + 1):
        total //= 2 * x
    return plane, total


def check(P, claim):
    if not general_position(P):
        return False, "not in general position"
    c, _ = count_plane(P)
    return c == claim, c


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    allok = True
    for n, claim in sorted(CLAIMS.items()):
        path = os.path.join(here, "sets", "points_n%d.txt" % n)
        P = [tuple(int(v) for v in line.split()) for line in open(path) if line.strip()]
        assert len(P) == n and len(set(P)) == n, "wrong point count / duplicates"
        assert general_position(P), "n=%d: not in general position" % n
        c, total = count_plane(P)
        print("n=%d: %d matchings with %d segments in total, %d crossing-free (claimed %d)"
              % (n, total, n // 2, c, claim))
        if c != claim:
            allok = False
            continue
        # mutation (a): put point 0 on the line through points 1 and 2
        Q = list(P)
        Q[0] = (2 * P[2][0] - P[1][0], 2 * P[2][1] - P[1][1])
        ok, why = check(Q, claim)
        if ok:
            print("MUTATION (a) NOT REJECTED"); allok = False
        else:
            print("  mutation (a) collinear point rejected: %s" % why)
        # mutation (b): perturb one coordinate; recount must differ
        changed = False
        for i in range(n):
            for delta in (10 ** 9, -10 ** 9, 10 ** 8, -10 ** 8):
                Q = list(P)
                Q[i] = (P[i][0] + delta, P[i][1])
                if not general_position(Q):
                    continue
                c2, _ = count_plane(Q)
                if c2 != claim:
                    print("  mutation (b) x[%d]+=%d: recount %d != %d (rejected)" % (i, delta, c2, claim))
                    changed = True
                    break
            if changed:
                break
        if not changed:
            print("MUTATION (b) NEVER CHANGED THE COUNT"); allok = False
    print("[VERIFY PASS]" if allok else "[VERIFY FAIL]")
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
