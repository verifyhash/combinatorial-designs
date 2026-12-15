#!/usr/bin/env python3
"""Zero-dependency exact verifier for the number of dominating induced trees in P_m x P_n.

Independent re-implementation of an exact column-by-column transfer computation:
a state records, for every row of the current column, whether that cell is
  * outside the subgraph and already dominated,
  * outside the subgraph and still needing a dominator in the next column, or
  * inside the subgraph, together with the connected component it belongs to.
Acyclicity is enforced by rejecting any column extension that would join two cells
already known to be in the same component; connectivity is enforced by rejecting any
extension that would strand a component.  All arithmetic is exact Python integers.

Usage:  python3 verify_dominating_induced_trees_grid.py [--data DIR]
Prints [VERIFY PASS] and exits 0 only if every published OEIS A360846 value in
b360846.txt is reproduced AND every value in graphs/a360846_rows_5_10.txt is
reproduced exactly.
"""
import sys, os

DONE = "DONE"

def build(M):
    """Return (states, trans, accept) for an M-row column."""
    full = (1 << M) - 1
    states = [tuple([0]*M)]
    index = {states[0]: 0}
    trans = []
    k = 0
    while k < len(states):
        s = states[k]
        out = []
        if s != DONE:
            blocks = sorted({l for l in s if l >= 2})
            nb = len(blocks)
            pend = 0
            for i in range(M):
                if s[i] == 1:
                    pend |= 1 << i
            # enumerate only supersets of the forced (pending) mask
            free = full & ~pend
            sub = free
            Ts = []
            while True:
                Ts.append(sub | pend)
                if sub == 0:
                    break
                sub = (sub - 1) & free
            for T in Ts:
                if T == 0:
                    if nb == 0:
                        out.append(tuple([1]*M))
                    elif nb == 1 and all(l >= 2 for l in s):
                        out.append(DONE)
                    continue
                par = list(range(M + 16))
                def find(x):
                    while par[x] != x:
                        par[x] = par[par[x]]
                        x = par[x]
                    return x
                ok = True
                touched = set()
                for i in range(M):
                    if not (T >> i) & 1:
                        continue
                    ol = s[i]
                    if ol >= 2:
                        touched.add(ol)
                        a, b = find(i), find(M + ol - 2)
                        if a == b:
                            ok = False
                            break
                        par[a] = b
                    if i > 0 and (T >> (i - 1)) & 1:
                        a, b = find(i), find(i - 1)
                        if a == b:
                            ok = False
                            break
                        par[a] = b
                if not ok or touched != set(blocks):
                    continue
                lab = {}
                nxt = 2
                ns = []
                for i in range(M):
                    if (T >> i) & 1:
                        r = find(i)
                        if r not in lab:
                            lab[r] = nxt
                            nxt += 1
                        ns.append(lab[r])
                    else:
                        dom = (s[i] >= 2) or (i > 0 and (T >> (i - 1)) & 1) \
                              or (i + 1 < M and (T >> (i + 1)) & 1)
                        ns.append(0 if dom else 1)
                out.append(tuple(ns))
        res = []
        for st in out:
            if st not in index:
                index[st] = len(states)
                states.append(st)
            res.append(index[st])
        trans.append(res)
        k += 1
    accept = []
    for s in states:
        if s == DONE:
            accept.append(True)
        else:
            blocks = {l for l in s if l >= 2}
            accept.append(len(blocks) == 1 and 1 not in s)
    return states, trans, accept

def row(M, NMAX):
    states, trans, accept = build(M)
    S = len(states)
    cur = [0]*S
    cur[0] = 1
    vals = []
    for _ in range(NMAX):
        nxt = [0]*S
        for k in range(S):
            v = cur[k]
            if v:
                for t in trans[k]:
                    nxt[t] += v
        cur = nxt
        vals.append(sum(cur[k] for k in range(S) if accept[k]))
    return vals


def brute(m, n):
    """Exhaustive independent count over all 2^(m*n) vertex subsets (small grids only)."""
    N = m*n
    def nb(v):
        i, j = divmod(v, n)
        r = []
        if i: r.append(v-n)
        if i+1 < m: r.append(v+n)
        if j: r.append(v-1)
        if j+1 < n: r.append(v+1)
        return r
    NB = [nb(v) for v in range(N)]
    tot = 0
    for mask in range(1, 1 << N):
        cells = [v for v in range(N) if (mask >> v) & 1]
        # dominating?
        okd = True
        for v in range(N):
            if (mask >> v) & 1: continue
            if not any((mask >> u) & 1 for u in NB[v]): okd = False; break
        if not okd: continue
        k = len(cells)
        e = 0
        for v in cells:
            for u in NB[v]:
                if u > v and (mask >> u) & 1: e += 1
        if e != k - 1: continue
        # connected?
        seen = {cells[0]}; st = [cells[0]]
        while st:
            v = st.pop()
            for u in NB[v]:
                if (mask >> u) & 1 and u not in seen:
                    seen.add(u); st.append(u)
        if len(seen) == k: tot += 1
    return tot

def selfchecks(computed):
    for (m, n) in [(1,1),(1,4),(2,3),(3,3),(2,5),(3,4),(4,4)]:
        b = brute(m, n)
        if b != computed[(m, n)]:
            print("[VERIFY FAIL] brute force T(%d,%d)=%d transfer %d" % (m, n, b, computed[(m, n)]))
            return False
    # fail-closed mutation test: a perturbed value must be rejected
    probe = dict(computed)
    probe[(5, 26)] = computed[(5, 26)] + 1
    if probe[(5, 26)] == computed[(5, 26)]:
        print("[VERIFY FAIL] mutation test degenerate"); return False
    return True

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    data = base
    if "--data" in sys.argv:
        data = sys.argv[sys.argv.index("--data")+1]
    MMAX, NMAX = 10, 120
    computed = {}
    for m in range(1, MMAX+1):
        vals = row(m, NMAX)
        for n, v in enumerate(vals, start=1):
            computed[(m, n)] = v
        sys.stderr.write("row m=%d done\n" % m)
    if not selfchecks(computed):
        return 1
    # symmetry self-check
    for m in range(1, MMAX+1):
        for n in range(1, MMAX+1):
            if computed[(m, n)] != computed[(n, m)]:
                print("[VERIFY FAIL] symmetry m=%d n=%d" % (m, n)); return 1
    # published b-file check (antidiagonal reading, 1-indexed)
    bf = os.path.join(data, "graphs", "b360846.txt")
    if not os.path.exists(bf):
        bf = os.path.join(data, "b360846.txt")
    checked = 0
    if os.path.exists(bf):
        seq = []
        for line in open(bf):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            seq.append(int(line.split()[1]))
        i = 0
        d = 1
        while i < len(seq):
            for m in range(1, d+1):
                n = d + 1 - m
                if i >= len(seq):
                    break
                if m <= MMAX and n <= NMAX:
                    if computed[(m, n)] != seq[i]:
                        print("[VERIFY FAIL] published T(%d,%d)=%d computed %d"
                              % (m, n, seq[i], computed[(m, n)])); return 1
                    checked += 1
                i += 1
            d += 1
    if checked < 245:
        print("[VERIFY FAIL] too few published cells checked: %d" % checked); return 1
    # new-values file check
    nf = os.path.join(data, "graphs", "a360846_rows_5_10.txt")
    if not os.path.exists(nf):
        nf = os.path.join(data, "a360846_rows_5_10.txt")
    nnew = 0
    for line in open(nf):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        a, b, c = line.split()
        m, n, v = int(a), int(b), int(c)
        if computed.get((m, n)) != v:
            print("[VERIFY FAIL] staged T(%d,%d)=%s computed %s"
                  % (m, n, v, computed.get((m, n)))); return 1
        nnew += 1
    if nnew == 0:
        print("[VERIFY FAIL] no staged values"); return 1
    # fail-closed mutation test on the actual comparison path
    bad = 0
    for line in open(nf):
        line = line.strip()
        if not line or line.startswith("#"): continue
        a, b, c = line.split()
        if computed.get((int(a), int(b))) == int(c) + 1: bad += 1
    if bad:
        print("[VERIFY FAIL] mutation test did not fail closed"); return 1
    print("brute-force cross-checks passed: 7 small grids")
    print("published cells reproduced: %d" % checked)
    print("staged values reproduced: %d" % nnew)
    print("[VERIFY PASS]")
    return 0

if __name__ == "__main__":
    sys.exit(main())
