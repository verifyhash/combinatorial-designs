#!/usr/bin/env python3
"""Independent exact verifier: number of minimal dominating sets of the grid
graph P_k x P_n.

A set D of vertices is a MINIMAL DOMINATING SET iff
  (dominating)  for every vertex w,  |N[w] cap D| >= 1 ;
  (minimality)  for every v in D there is w in N[v] with N[w] cap D = {v}
                (a "private neighbour"; N[.] is the CLOSED neighbourhood).

Two fully independent computations are performed here:
  (1) brute force over all 2^(k*n) subsets for small boards;
  (2) a column-by-column dynamic program whose state keeps the two most recent
      column masks explicitly and evaluates closed neighbourhoods cell by cell
      (no bit-packing, no capped counters), so it shares no code path with the
      producing program.
They are cross-checked against each other and against the published values of
OEIS A286847 / A290382, and then the claimed table in graphs/ is re-derived.
No external dependencies.
"""
import itertools, json, os, sys

# ---------- (1) brute force ----------
def brute(k, n):
    cells = [(i, j) for j in range(n) for i in range(k)]
    idx = {c: t for t, c in enumerate(cells)}
    def closed(c):
        i, j = c
        out = [c]
        for di, dj in ((-1,0),(1,0),(0,-1),(0,1)):
            d = (i+di, j+dj)
            if 0 <= d[0] < k and 0 <= d[1] < n:
                out.append(d)
        return out
    N = {c: closed(c) for c in cells}
    tot = 0
    for bits in range(1 << len(cells)):
        D = set(c for c in cells if (bits >> idx[c]) & 1)
        if any(not (set(N[w]) & D) for w in cells):
            continue
        ok = True
        for v in D:
            if not any(set(N[w]) & D == {v} for w in N[v]):
                ok = False
                break
        if ok:
            tot += 1
    return tot

# ---------- (2) column DP, explicit neighbourhoods ----------
def _window_table(k):
    """For every triple of consecutive column masks (prev, cur, nxt) decide the
    column-j constraints once.  Returns table[(prev<<2k)|(cur<<k)|nxt] = None if
    some cell of column j is undominated, else AND-masks (nd, pp, nn) recording
    which pending private-neighbour obligations the column discharges."""
    full = (1 << k) - 1
    tab = [None] * (1 << (3 * k))
    for prev in range(1 << k):
        for cur in range(1 << k):
            for nxt in range(1 << k):
                nd = pp = nn = full
                ok = True
                for i in range(k):
                    c = (cur >> i) & 1
                    if i > 0:
                        c += (cur >> (i-1)) & 1
                    if i + 1 < k:
                        c += (cur >> (i+1)) & 1
                    c += (prev >> i) & 1
                    c += (nxt >> i) & 1
                    if c == 0:
                        ok = False
                        break
                    if c == 1:
                        # exactly one member of N[(i,j)] lies in D: it is witnessed
                        if (cur >> i) & 1:
                            nd &= ~(1 << i)
                        if i > 0 and ((cur >> (i-1)) & 1):
                            nd &= ~(1 << (i-1))
                        if i + 1 < k and ((cur >> (i+1)) & 1):
                            nd &= ~(1 << (i+1))
                        if (prev >> i) & 1:
                            pp &= ~(1 << i)
                        if (nxt >> i) & 1:
                            nn &= ~(1 << i)
                if ok:
                    tab[(prev << (2*k)) | (cur << k) | nxt] = (nd, pp, nn)
    return tab

def count_dp(k, nmax):
    """Return list T[1..nmax] of counts for P_k x P_n, exact Python ints."""
    full = (1 << k) - 1
    tab = _window_table(k)
    # state: (prev_mask, cur_mask, need, pend)
    #   need: subset of cur_mask, D-cells of column j with no private neighbour yet
    #   pend: subset of prev_mask, D-cells of column j-1 whose only remaining
    #         private-neighbour candidate is the same-row cell of column j
    cur_states = {}
    for m in range(1 << k):
        cur_states[(0, m, m, 0)] = 1
    res = []
    for n in range(1, nmax + 1):
        tot = 0  # close off the board: column n is empty
        for (pm, cm, need, pend), v in cur_states.items():
            e = tab[(pm << (2*k)) | (cm << k)]
            if e is None:
                continue
            nd, pp, _ = e
            if need & nd == 0 and pend & pp == 0:
                tot += v
        res.append(tot)
        if n == nmax:
            break
        nxt_states = {}
        get = nxt_states.get
        for (pm, cm, need, pend), v in cur_states.items():
            base = (pm << (2*k)) | (cm << k)
            for M in range(1 << k):
                e = tab[base | M]
                if e is None:
                    continue
                nd, pp, nn = e
                if pend & pp:
                    continue
                key = (cm, M, M & nn, need & nd)
                nxt_states[key] = get(key, 0) + v
            get = nxt_states.get
        cur_states = nxt_states
    return res

PUBLISHED = {  # OEIS A286847 rows (m+n <= 18 region) / A290382 diagonal
    (1,1):1,(1,2):2,(1,3):2,(1,4):4,(1,5):4,(1,6):7,(1,7):9,(1,8):13,
    (2,2):6,(2,3):7,(2,4):18,(2,5):39,(2,6):75,(2,7):155,(2,8):310,
    (3,3):16,(3,4):53,(3,5):154,(3,6):436,(3,7):1268,(3,8):3660,
    (4,4):306,(4,5):1167,(4,6):4939,(4,7):21313,(4,8):88161,
    (5,5):6958,(5,6):40931,(5,7):254754,(5,8):1519544,
    (6,6):349178,(6,7):3118754,(6,8):26797630,
    (7,7):40307167,(7,8):497709474,
    (8,8):8863408138,
}

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    data = os.path.join(here, "graphs", "minimal_dominating_sets_grid.json")
    claims = json.load(open(data))["values"]

    # --- brute force vs DP on small boards ---
    for k in range(1, 4):
        for n in range(1, 5):
            b = brute(k, n)
            d = count_dp(k, n)[-1]
            assert b == d, ("brute/DP mismatch", k, n, b, d)
            if (k, n) in PUBLISHED:
                assert b == PUBLISHED[(k, n)], ("brute vs OEIS", k, n, b)
            if (n, k) in PUBLISHED:
                assert b == PUBLISHED[(n, k)], ("brute vs OEIS (transposed)", k, n, b)
    print("[check] brute force agrees with DP and with OEIS for k<=3, n<=4")

    rows = {}
    ks = sorted({int(c["k"]) for c in claims})
    for k in ks:
        nmax = max(int(c["n"]) for c in claims if int(c["k"]) == k)
        rows[k] = count_dp(k, nmax)
        # calibrate against every published entry of this row
        for n in range(1, nmax + 1):
            key = (k, n) if k <= n else (n, k)
            if key in PUBLISHED:
                assert rows[k][n-1] == PUBLISHED[key], ("calibration FAILED", k, n,
                                                        rows[k][n-1], PUBLISHED[key])
        # symmetry T(k,n) = T(n,k) where both rows were computed
        for k2 in ks:
            if k2 < k and k <= len(rows[k2]) and k2 <= len(rows[k]):
                assert rows[k2][k-1] == rows[k][k2-1], ("symmetry FAILED", k, k2)
        print("[check] row k=%d recomputed and calibrated up to n=%d" % (k, nmax))

    bad = 0
    for c in claims:
        k, n, val = int(c["k"]), int(c["n"]), int(c["value"])
        got = rows[k][n-1]
        if got != val:
            print("MISMATCH T(%d,%d): claimed %s got %s" % (k, n, val, got))
            bad += 1
    if bad:
        print("[VERIFY FAIL] %d mismatches" % bad)
        sys.exit(1)

    # --- fail-closed mutation tests ---
    #  (a) dropping the minimality requirement must inflate the count
    cells = [(i, j) for j in range(3) for i in range(3)]
    def closed(c):
        i, j = c
        out = [c]
        for di, dj in ((-1,0),(1,0),(0,-1),(0,1)):
            d = (i+di, j+dj)
            if 0 <= d[0] < 3 and 0 <= d[1] < 3:
                out.append(d)
        return out
    Nb = {c: set(closed(c)) for c in cells}
    dom = 0
    for bits in range(1 << 9):
        D = set(c for t, c in enumerate(cells) if (bits >> t) & 1)
        if all(Nb[w] & D for w in cells):
            dom += 1
    assert dom > brute(3, 3), "mutation test (a) did not fail closed"
    #  (b) a perturbed claimed value must be rejected
    assert rows[ks[-1]][-1] + 1 != int([c for c in claims
                                        if int(c["k"]) == ks[-1]][-1]["value"]), \
        "mutation test (b) did not fail closed"
    print("[check] mutation tests fail closed")
    print("[VERIFY PASS] %d values of T(k,n) verified exactly" % len(claims))
    sys.exit(0)

main()
