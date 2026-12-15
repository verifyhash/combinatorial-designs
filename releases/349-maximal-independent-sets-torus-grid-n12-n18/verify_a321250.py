#!/usr/bin/env python3
"""Exact verification of A321250 (maximal independent vertex sets of C_n x C_n).

Three independent exact algorithms:
  A) brute force over all 2^(n^2) vertex subsets           (n <= 4)
  B) ordered-column-pair transfer-matrix trace             (n <= 7 by default)
  C) pending-witness column automaton                      (all n)
All must agree with each other and with the shipped data file.
Zero dependencies (standard library only).

Usage:  python3 verify_a321250.py [--data graphs/a321250.txt] [--upto 14] [--pair-upto 9]
"""
import sys, os, itertools

PUBLISHED = {1:1, 2:2, 3:6, 4:42, 5:220, 6:3644, 7:62272, 8:1794762,
             9:83280570, 10:6210321492, 11:682849731586}

# ---------------------------------------------------------------- A: brute force
def brute(n):
    V = n * n
    idx = lambda r, c: r * n + c
    nbr = [0] * V
    for r in range(n):
        for c in range(n):
            m = 0
            for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
                m |= 1 << idx((r+dr) % n, (c+dc) % n)
            nbr[idx(r, c)] = m
    total = 0
    for S in range(1 << V):
        ok = True
        for v in range(V):
            if (S >> v) & 1:
                if S & nbr[v]:            # not independent
                    ok = False; break
            else:
                if not (S & nbr[v]):      # not dominated -> not maximal
                    ok = False; break
        if ok:
            total += 1
    return total

# ---------------------------------------------------------------- shared column data
def columns(n, dominate=True):
    full = (1 << n) - 1
    up   = lambda x: ((x << 1) | (x >> (n - 1))) & full
    down = lambda x: ((x >> 1) | (x << (n - 1))) & full
    cols = [x for x in range(full + 1) if (x & up(x)) == 0]
    # U[x] = rows of column x that are empty AND have no chosen vertical neighbour
    U = {}
    for x in cols:
        if dominate:
            U[x] = (~x & ~up(x) & ~down(x)) & full
        else:
            U[x] = 0
    return full, cols, U

# ------------------------------------------- B: ordered-column-pair transfer trace
def pair_trace(n):
    """a(n) = trace(T^n) where T acts on states (left,mid) of disjoint columns."""
    full, cols, U = columns(n)
    states = [(a, b) for a in cols for b in cols if (a & b) == 0]
    index = {s: i for i, s in enumerate(states)}
    N = len(states)
    adj = [[] for _ in range(N)]
    for (left, mid) in states:
        need = U[mid] & ~left & full          # rows of mid still needing a right witness
        i = index[(left, mid)]
        for right in cols:
            if (mid & right) == 0 and (need & ~right) == 0:
                adj[i].append(index[(mid, right)])
    total = 0
    for s in range(N):                         # trace = sum of diagonal entries of T^n
        v = [0] * N
        v[s] = 1
        for _ in range(n):
            w = [0] * N
            for i, x in enumerate(v):
                if x:
                    for j in adj[i]:
                        w[j] += x
            v = w
        total += v[s]
    return total

# -------------------------------------------- C: pending-witness column automaton
def lumped(n):
    """State (c, p): c = column mask, p = rows of c still needing a right witness."""
    full, cols, U = columns(n)
    keys, kid = [], {}
    for c in cols:
        for cp in cols:
            if (c & cp) == 0:
                k = (c << n) | (U[c] & ~cp)
                if k not in kid:
                    kid[k] = len(keys); keys.append(k)
    NL = len(keys)
    adj = [None] * NL
    for i, k in enumerate(keys):
        c, p = k >> n, k & full
        row = []
        for d in cols:
            if (d & c) == 0 and (p & ~d) == 0:
                row.append(kid[(d << n) | (U[d] & ~c)])
        adj[i] = row
    # orbit representatives of column 0 under the dihedral group acting on rows
    rev = lambda x: sum(1 << (n - 1 - b) for b in range(n) if (x >> b) & 1)
    rot = lambda x: ((x << 1) | (x >> (n - 1))) & full
    seen, reps = set(), []
    for c0 in cols:
        if c0 in seen:
            continue
        orb, y = set(), c0
        for _ in range(n):
            orb.add(y); y = rot(y)
        y = rev(c0)
        for _ in range(n):
            orb.add(y); y = rot(y)
        seen |= orb
        reps.append((c0, len(orb)))
    total = 0
    for c0, weight in reps:
        groups = {}
        for c1 in cols:
            if (c1 & c0) == 0:
                groups.setdefault(U[c0] & ~c1, []).append(c1)
        sub = 0
        for q, c1s in groups.items():
            v = [0] * NL
            for c1 in c1s:
                v[kid[(c1 << n) | (U[c1] & ~c0)]] += 1
            for _ in range(n - 2):
                w = [0] * NL
                for i, x in enumerate(v):
                    if x:
                        for j in adj[i]:
                            w[j] += x
                v = w
            for i, x in enumerate(v):
                if x:
                    c, p = keys[i] >> n, keys[i] & full
                    if (c & c0) == 0 and (p & ~c0) == 0 and (q & ~c) == 0:
                        sub += x
        total += weight * sub
    return total

# ---------------------------------------------------------------- driver
def read_data(path):
    vals = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            a, b = line.split()
            vals[int(a)] = int(b)
    return vals

def main():
    data_path, upto, pair_upto = 'graphs/a321250.txt', 12, 7
    args = sys.argv[1:]
    for i, a in enumerate(args):
        if a == '--data':      data_path = args[i + 1]
        elif a == '--upto':      upto = int(args[i + 1])
        elif a == '--pair-upto': pair_upto = int(args[i + 1])
    here = os.path.dirname(os.path.abspath(__file__))
    if not os.path.isabs(data_path):
        data_path = os.path.join(here, data_path)
    data = read_data(data_path)
    if not data:
        print('[VERIFY FAIL] empty data file'); return 1

    fails = []
    # 1. brute force, n = 3, 4
    for n in (3, 4):
        b = brute(n)
        if b != PUBLISHED[n]:
            fails.append('brute n=%d gave %d' % (n, b))
        if n in data and data[n] != b:
            fails.append('data n=%d != brute' % n)
        print('  brute force   n=%-2d -> %d  OK' % (n, b))

    # 2. pair-state transfer trace cross-check
    for n in range(3, pair_upto + 1):
        p = pair_trace(n)
        l = lumped(n)
        if p != l:
            fails.append('pair_trace != lumped at n=%d (%d vs %d)' % (n, p, l))
        if n in PUBLISHED and p != PUBLISHED[n]:
            fails.append('pair_trace n=%d != published' % n)
        print('  pair/lumped   n=%-2d -> %d  agree' % (n, p))

    # 3. full recomputation of every claimed term up to --upto
    for n in sorted(data):
        if n < 3:
            if data[n] != PUBLISHED[n]:
                fails.append('data n=%d != published' % n)
            continue
        if n > upto:
            print('  n=%-2d  NOT RECOMPUTED (raise --upto to re-derive)' % n)
            continue
        v = lumped(n)
        if v != data[n]:
            fails.append('recomputed a(%d)=%d != data %d' % (n, v, data[n]))
        if n in PUBLISHED and v != PUBLISHED[n]:
            fails.append('recomputed a(%d) != published' % n)
        print('  recomputed    n=%-2d -> %d  OK' % (n, v))

    # 4. fail-closed mutation tests: break the maximality (domination) condition
    #    and the independence condition; both must change the answer.
    global columns
    orig = columns
    try:
        columns = lambda n, dominate=True: orig(n, dominate=False)   # drop domination
        if lumped(5) == PUBLISHED[5]:
            fails.append('mutation(no-domination) still matched a(5)')
        else:
            print('  mutation test: dropping domination changes a(5)  OK')
    finally:
        columns = orig

    def no_indep(n):            # drop the horizontal-independence constraint
        full, cols, U = orig(n)
        states = [(a, b) for a in cols for b in cols]
        index = {s: i for i, s in enumerate(states)}
        adj = [[] for _ in states]
        for (left, mid) in states:
            need = U[mid] & ~left & full
            for right in cols:
                if (need & ~right) == 0:
                    adj[index[(left, mid)]].append(index[(mid, right)])
        tot = 0
        for s in range(len(states)):
            v = [0] * len(states); v[s] = 1
            for _ in range(n):
                w = [0] * len(states)
                for i, x in enumerate(v):
                    if x:
                        for j in adj[i]:
                            w[j] += x
                v = w
            tot += v[s]
        return tot
    if no_indep(5) == PUBLISHED[5]:
        fails.append('mutation(no-independence) still matched a(5)')
    else:
        print('  mutation test: dropping independence changes a(5)  OK')

    if fails:
        for f in fails:
            print('[VERIFY FAIL] ' + f)
        return 1
    print('[VERIFY PASS]')
    return 0

if __name__ == '__main__':
    sys.exit(main())
