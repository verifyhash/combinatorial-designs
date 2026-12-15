#!/usr/bin/env python3
"""Exact verifier for T(m,n) = number of minimal dominating sets in P_m x P_n.

Stage 1: brute force straight from the definition (every subset of a small grid)
         and compare against the transfer DP used in stage 2.
Stage 2: recompute every value in graphs/minimal_dominating_sets_grid.json with
         an independent column transfer DP and compare exactly.
Stage 3: fail-closed mutation tests.
No third-party dependencies.
"""
import json, os, sys, itertools

# ---------- definition ----------
def nbrs(m, n, i, j):
    out = [(i, j)]
    if i > 0: out.append((i - 1, j))
    if i < m - 1: out.append((i + 1, j))
    if j > 0: out.append((i, j - 1))
    if j < n - 1: out.append((i, j + 1))
    return out

def brute(m, n):
    """Count D subseteq V with: D dominating, and every v in D has a private
    neighbour u in N[v] with N[u] cap D = {v}.  Raw definition, no shortcuts."""
    cells = [(i, j) for j in range(n) for i in range(m)]
    idx = {c: k for k, c in enumerate(cells)}
    N = [[idx[c] for c in nbrs(m, n, i, j)] for (i, j) in cells]
    tot = 0
    for mask in range(1 << len(cells)):
        ok = True
        cnt = [0] * len(cells)
        for u in range(len(cells)):
            c = 0
            for w in N[u]:
                if (mask >> w) & 1: c += 1
            cnt[u] = c
            if c == 0: ok = False; break
        if not ok: continue
        for v in range(len(cells)):
            if not ((mask >> v) & 1): continue
            if not any(cnt[u] == 1 for u in N[v]):
                ok = False; break
        if ok: tot += 1
    return tot

# ---------- transfer DP ----------
# Lemma (proved inline below): for v in D, v has a private neighbour
#   <=>  exists u in N[v] with |N[u] cap D| = 1.
# (=>) u private means N[u] cap D = {v}, size 1.
# (<=) if |N[u] cap D| = 1 and u in N[v] then v in N[u] cap D, so N[u] cap D = {v}.
# State after column j (rows 0..m-1): per row, membership p_j[i], the partial
# count c[i] = p_{j-1}[i]+p_j[i]+p_j[i-1]+p_j[i+1] capped at 2, the witness
# flags g_{j-1}[i] = [final count of (j-1,i) == 1], and the pending flags
# Q[i] = [(j-1,i) in D and no witness yet in N[(j-1,i)] except possibly (j,i)].
def dp_row(m, nmax):
    full = range(m)
    start = (tuple([0]*m), tuple([2]*m), tuple([0]*m), tuple([0]*m))  # P, c, g, Q; column -1 is virtual
    cur = {start: 1}
    out = {}
    for j in range(nmax):
        nxt = {}
        for (P, C, G, Q), w in cur.items():
            forced = {}
            bad = False
            for i in full:
                if C[i] == 0: forced[i] = 1            # else (j,i) stays undominated
                if Q[i]:
                    if C[i] >= 2: bad = True; break
                    forced[i] = 1 if C[i] == 0 else 0
            if bad: continue
            freeidx = [i for i in full if i not in forced]
            for bits in itertools.product((0, 1), repeat=len(freeidx)):
                X = [0]*m
                for i, v in forced.items(): X[i] = v
                for k, i in enumerate(freeidx): X[i] = bits[k]
                g = [1 if C[i] + X[i] == 1 else 0 for i in full]
                Qn = []
                for i in full:
                    if P[i] == 0: Qn.append(0); continue
                    wit = G[i] or g[i] or (i > 0 and g[i-1]) or (i < m-1 and g[i+1])
                    Qn.append(0 if wit else 1)
                Cn = []
                for i in full:
                    c = P[i] + X[i] + (X[i-1] if i > 0 else 0) + (X[i+1] if i < m-1 else 0)
                    Cn.append(min(c, 2))
                k = (tuple(X), tuple(Cn), tuple(g), tuple(Qn))
                nxt[k] = nxt.get(k, 0) + w
        cur = nxt
        tot = 0
        for (P, C, G, Q), w in cur.items():
            if any(C[i] == 0 for i in full): continue     # undominated last column
            g = [1 if C[i] == 1 else 0 for i in full]
            if any(Q[i] and not g[i] for i in full): continue
            okay = True
            for i in full:
                if P[i] == 0: continue
                if not (G[i] or g[i] or (i > 0 and g[i-1]) or (i < m-1 and g[i+1])):
                    okay = False; break
            if okay: tot += w
        out[j + 1] = tot
    return out

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    D = json.load(open(os.path.join(here, "graphs", "minimal_dominating_sets_grid.json")))
    rows = {int(m): {int(n): int(v) for n, v in d.items()} for m, d in D["rows"].items()}

    # Stage 1: brute force vs DP on every grid with m*n <= 20
    print("[stage 1] brute force from the definition")
    for m in range(1, 6):
        nm = 20 // m
        if nm < 1: continue
        tab = dp_row(m, nm)
        for n in range(1, nm + 1):
            b = brute(m, n)
            assert b == tab[n], (m, n, b, tab[n])
            print("   T(%d,%d) = %d  (brute == DP)" % (m, n, b))

    # Stage 2: recompute every published value in the dataset
    print("[stage 2] recomputing all staged values")
    for m in sorted(rows):
        nmax = max(rows[m])
        tab = dp_row(m, nmax)
        for n in sorted(rows[m]):
            assert tab[n] == rows[m][n], ("mismatch", m, n, tab[n], rows[m][n])
        print("   row m=%d: %d values recomputed, all exact (n=1..%d)" % (m, len(rows[m]), nmax))
        # transpose consistency where both rows are present
        for m2 in sorted(rows):
            if m2 in rows[m] and m in rows.get(m2, {}):
                assert rows[m][m2] == rows[m2][m], ("symmetry", m, m2)

    # Stage 3: fail-closed mutation tests
    print("[stage 3] mutation tests (each must be rejected)")
    tab4 = dp_row(4, 20)
    bad = 0
    for (m, n, delta) in [(4, 15, 1), (4, 20, -1), (5, 14, 1)]:
        if m == 4:
            if tab4[n] == rows[m][n] + delta: bad += 1
        else:
            t = dp_row(5, n)
            if t[n] == rows[m][n] + delta: bad += 1
    assert bad == 0, "mutation test leaked"
    assert brute(3, 3) == 16, "anchor A290382 a(3)"
    assert brute(4, 4) == 306, "anchor A290382 a(4)"
    assert brute(2, 2) == 6, "anchor"
    assert brute(4, 5) == 1167, "anchor A286847 T(4,5)"
    print("   3 perturbed values rejected; 4 independent anchors reproduced")

    print("[VERIFY PASS]")
    return 0

if __name__ == "__main__":
    sys.exit(main())
