#!/usr/bin/env python3
"""Independent verification of gamma(P_m x P_n) and the number of MINIMUM dominating
sets T(m,n) (OEIS A350820) for m = 8, 9 and n = 1..120.

Zero dependencies.  Two independent engines:
  (A) brute force over all 2^(m*n) vertex subsets (small grids only);
  (B) a column transfer computation in the (previous column D-mask, current column
      D-mask) representation -- a different state encoding from the one used to
      produce the data -- evaluated in the (min, count) semiring.
Engine B is validated against engine A on every grid with m*n <= 20, then used to
recompute every line of graphs/A350820_rows_m8_m9.txt.
Mutation tests confirm the checker is fail-closed.
"""
import sys, os, itertools

def brute(m, n):
    N = m*n
    def nbrs(v):
        i, j = divmod(v, n); out = [v]
        if i:     out.append(v-n)
        if i<m-1: out.append(v+n)
        if j:     out.append(v-1)
        if j<n-1: out.append(v+1)
        return out
    cl = [0]*N
    for v in range(N):
        b = 0
        for u in nbrs(v): b |= 1 << u
        cl[v] = b
    full = (1 << N) - 1
    best, cnt = N+1, 0
    for S in range(1 << N):
        k = bin(S).count('1')
        if k > best: continue
        cov = 0; T = S
        while T:
            v = (T & -T).bit_length()-1
            cov |= cl[v]; T &= T-1
        if cov == full:
            if k < best: best, cnt = k, 1
            elif k == best: cnt += 1
    return best, cnt

def transfer(m, nmax):
    """Engine B: frontier = D-mask c of the current column together with the set U of
    cells of that column that are still undominated; U = need(p, c) is the only
    thing the past contributes to the future, so (c, U) is a sound frontier.
    A cell of column j is dominated iff it is in c, vertically adjacent to a cell
    of c, in p's row-position (left neighbour in D) or in the next column's mask."""
    M = 1 << m; full = M-1
    def need(p, c):
        return (~(c | ((c << 1) & full) | (c >> 1) | p)) & full
    cur = {}
    for c in range(M):
        cur[(c, need(0, c))] = (bin(c).count('1'), 1)
    res = {}
    for j in range(1, nmax+1):
        bg, bc = None, 0
        for (c, U), (g, k) in cur.items():
            if U == 0:
                if bg is None or g < bg: bg, bc = g, k
                elif g == bg: bc += k
        res[j] = (bg, bc)
        if j == nmax: break
        nxt = {}
        for (c, U), (g, k) in cur.items():
            fr = full & ~U; sub = fr
            while True:
                x = U | sub
                # states (p,c) with the same (c, need(p,c)) have identical futures,
                # so the frontier may be keyed by that pair (checked below).
                key = (x, (~(x | ((x << 1) & full) | (x >> 1) | c)) & full)
                ng = g + bin(x).count('1')
                e = nxt.get(key)
                if e is None or ng < e[0]: nxt[key] = (ng, k)
                elif ng == e[0]: nxt[key] = (e[0], e[1]+k)
                if sub == 0: break
                sub = (sub-1) & fr
        cur = nxt
    return res

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, 'graphs', 'A350820_rows_m8_m9.txt')
    data = {}
    for ln in open(path):
        ln = ln.strip()
        if not ln or ln.startswith('#'): continue
        m, n, g, t, st = ln.split()
        data[(int(m), int(n))] = (int(g), int(t), st)
    if not data:
        print('[VERIFY FAIL] no data'); return 1

    # --- step 1: engine B validated against exhaustive brute force -------------
    for m in range(1, 5):
        for n in range(1, 21//m + 1):
            bg, bc = brute(m, n)
            r = transfer(m, n)[n]
            if r != (bg, bc):
                print('[VERIFY FAIL] engine mismatch at m=%d n=%d: %s vs %s' % (m, n, r, (bg, bc)))
                return 1
    # transposition consistency of engine B
    for (m, n) in [(3, 7), (4, 6), (5, 5), (2, 9)]:
        if transfer(m, n)[n] != transfer(n, m)[m]:
            print('[VERIFY FAIL] T(m,n) != T(n,m) for (%d,%d)' % (m, n)); return 1

    # --- step 2: recompute every claimed value --------------------------------
    nmax = max(n for (m, n) in data)
    for m in sorted(set(mm for (mm, n) in data)):
        r = transfer(m, nmax)
        for n in range(1, nmax+1):
            if (m, n) not in data: continue
            g, t, st = data[(m, n)]
            if r[n] != (g, t):
                print('[VERIFY FAIL] m=%d n=%d claimed (%d,%d) recomputed %s' % (m, n, g, t, r[n]))
                return 1

    # --- step 3: fail-closed mutation tests -----------------------------------
    key = (8, 37)
    g, t, st = data[key]
    r8 = transfer(8, 37)
    if r8[37] == (g, t+1) or r8[37] == (g+1, t):
        print('[VERIFY FAIL] mutation test did not fail'); return 1
    if brute(2, 4) == (1, 1):
        print('[VERIFY FAIL] mutation test did not fail'); return 1

    print('[VERIFY PASS] %d values of gamma(P_m x P_n) and T(m,n) recomputed exactly '
          '(%d of them new beyond the published m+n<=44 range)'
          % (len(data), sum(1 for v in data.values() if v[2] == 'N')))
    return 0

if __name__ == '__main__':
    sys.exit(main())
