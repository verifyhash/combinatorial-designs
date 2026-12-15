#!/usr/bin/env python3
"""Exact verification of maximal-independent-set counts T(m,n) of the m x n grid graph.

Independent recomputation uses the plain PAIR-STATE column transfer DP:
state = (previous column's chosen mask, current column's chosen mask), with
maximality (= domination of every unchosen vertex) enforced column by column.
No lumping, no zeta transform, no precomputed tables.  Pure Python integers.
"""
import sys, os, time

def mis_counts(m, nmax):
    """Exact T(m,n) for n=1..nmax via pair-state transfer DP."""
    full = (1 << m) - 1
    ind = [S for S in range(full + 1) if not (S & (S << 1))]
    # vertical closed neighbourhood inside one column
    def vclose(S): return (S | (S << 1) | (S >> 1)) & full
    # states: (Sprev, Scur) with Sprev,Scur independent and disjoint
    states = []
    sidx = {}
    for a in ind:
        for b in ind:
            if a & b: continue
            sidx[(a, b)] = len(states)
            states.append((a, b))
    # transitions
    trans = [[] for _ in states]
    for i, (a, b) in enumerate(states):
        # column of mask b: unchosen rows undominated so far given left col a
        for c in ind:
            if b & c: continue
            # every unchosen row of column b must now be dominated by a, b(vert) or c
            und = full & ~(a | vclose(b) | c)
            if und: continue
            trans[i].append(sidx[(b, c)])
    # n = 1
    out = {}
    cnt1 = sum(1 for S in ind if vclose(S) == full)
    out[1] = cnt1
    # vectors indexed by state; start = (Sprev=0 sentinel meaning "no column")
    # column 1 has no left neighbour -> use a = 0 and remember a==0 is literal empty
    vec = [0] * len(states)
    for S in ind:
        vec[sidx[(0, S)]] += 1
    # but (0,S) is ambiguous with a genuine empty first column; handled because the
    # first column's left neighbour simply contributes nothing, i.e. mask 0. Correct.
    for n in range(2, nmax + 1):
        nv = [0] * len(states)
        for i, v in enumerate(vec):
            if v:
                for j in trans[i]:
                    nv[j] += v
        vec = nv
        # terminate: last column's unchosen rows must be dominated with c = 0
        tot = 0
        for i, (a, b) in enumerate(states):
            if vec[i] and (full & ~(a | vclose(b))) == 0:
                tot += vec[i]
        out[n] = tot
    return out

def load(path):
    T = {}
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'): continue
        p = line.split()
        T[(int(p[0]), int(p[1]))] = int(p[2])
    return T

PUBLISHED = {  # OEIS A293177 triangle (rows 1..10), read T(m,n), n<=m
 1:[1],2:[2,2],3:[2,4,10],4:[3,6,18,42],5:[4,10,38,108,358],
 6:[5,16,78,274,1132,4468],7:[7,26,156,692,3580,17742,88056],
 8:[9,42,320,1754,11382,70616,439338,2745186],
 9:[12,68,654,4442,36270,281202,2192602,17155374,134355866],
 10:[16,110,1326,11248,114992,1117442,10912392,106972582,1049189170,10264692132]}

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    data = load(os.path.join(here, 'graphs', 'A293177_extended.txt'))
    new = load(os.path.join(here, 'graphs', 'new_cells.txt'))
    full_mode = '--full' in sys.argv
    fails = []

    # 1) every claimed new cell must be present in the main table with the same value
    for k, v in new.items():
        if data.get(k) != v:
            fails.append('new_cells disagrees with table at %s' % (k,))
    # 2) transpose symmetry T(m,n) = T(n,m) wherever both are present
    nsym = 0
    for (m, n), v in data.items():
        if (n, m) in data:
            nsym += 1
            if data[(n, m)] != v:
                fails.append('symmetry broken at (%d,%d)' % (m, n))
    # 3) agreement with the published OEIS A293177 triangle
    npub = 0
    for m, row in PUBLISHED.items():
        for i, v in enumerate(row):
            n = i + 1
            if (m, n) in data:
                npub += 1
                if data[(m, n)] != v:
                    fails.append('published mismatch at (%d,%d)' % (m, n))
            if (n, m) in data:
                npub += 1
                if data[(n, m)] != v:
                    fails.append('published mismatch at (%d,%d)' % (n, m))

    # 4) independent exact recomputation
    plan = [(m, 400 if full_mode else 64) for m in range(1, 13)]
    if full_mode:
        plan = [(m, mx) for m, mx in
                [(m, max(n for (mm, n) in data if mm == m)) for m in sorted(set(k[0] for k in data))]]
    nrec = 0
    nnew_rec = 0
    t0 = time.time()
    for m, mx in plan:
        avail = [n for (mm, n) in data if mm == m]
        if not avail: continue
        mx = min(mx, max(avail))
        got = mis_counts(m, mx)
        for n in range(1, mx + 1):
            if (m, n) in data:
                nrec += 1
                if data[(m, n)] != got[n]:
                    fails.append('recompute mismatch at (%d,%d)' % (m, n))
                elif (m, n) in new:
                    nnew_rec += 1
        print('  recomputed m=%d up to n=%d (%.1fs)' % (m, mx, time.time() - t0))

    print('new cells claimed      : %d' % len(new))
    print('symmetry pairs checked : %d' % nsym)
    print('published cells checked: %d' % npub)
    print('cells recomputed       : %d  (of which claimed-new: %d)' % (nrec, nnew_rec))
    if fails:
        for f in fails[:20]: print('FAIL:', f)
        print('[VERIFY FAIL]'); return 1
    if npub < 50 or nrec < 500 or nnew_rec < 100 or len(new) < 2000:
        print('FAIL: verification coverage too small'); print('[VERIFY FAIL]'); return 1
    print('[VERIFY PASS]')
    return 0

if __name__ == '__main__':
    sys.exit(main())
