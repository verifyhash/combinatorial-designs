#!/usr/bin/env python3
"""Checks a(n) = (2n-3)(n+1)/3 for n = 2 (mod 3), n X n torus induced paths.
usage: python3 -I verify_torus_path_family.py
1. every path in sets/ and every path of the explicit family for 5 <= n <= NMAX
   is checked cell by cell (all pairs: adjacent iff consecutive);
2. every finite ingredient of the upper bound proof in README.md is tested
   exhaustively for small sizes (row lemma, row identity, integer inequality);
3. the resulting values are compared with a plain enumeration (n = 5) and an
   independent exhaustive row enumeration (n = 5, 8, 11, 14);
4. damaged paths must be rejected."""
import itertools, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); NMAX = 302

def fail(m): sys.exit("[VERIFY FAIL] " + m)
def value(n): return (2*n-3)*(n+1)//3
def nbrs(n, p):
    r, c = p
    return (((r+1) % n, c), ((r-1) % n, c), (r, (c+1) % n), (r, (c-1) % n))

def check_path(n, k, P):
    if len(P) != k or len(set(P)) != k: return False
    if any(not (0 <= r < n and 0 <= c < n) for r, c in P): return False
    pos = {p: i for i, p in enumerate(P)}
    for i, p in enumerate(P):
        if {pos[q] for q in nbrs(n, p) if q in pos} != {j for j in (i-1, i+1) if 0 <= j < k}: return False
    return True

def word(a, b): return ".." + "XX."*a + "XXX" + ".XX"*b

def cells(n):
    """the family: row r is a fixed word shifted by floor(r/2), one cell deleted."""
    if n % 6 == 5:
        q = (n-5)//6; W = V = word(q, q); t = (n+1)//2; gap = (0, 2)
    else:
        q = (n-8)//6; W, V = word(q, q+1), word(q+1, q); t = (n-2)//2; gap = (0, n//2)
    S = {(r, (x + r//2 + (t if r % 2 else 0)) % n) for r in range(n)
         for x, ch in enumerate(V if r % 2 else W) if ch == "X"}
    if gap not in S: fail("gap n=%d" % n)
    return S - {gap}

def order(n, S):
    ends = sorted(p for p in S if sum(q in S for q in nbrs(n, p)) == 1)
    if len(ends) != 2: fail("ends n=%d" % n)
    P = [ends[0]]; seen = {ends[0]}
    while True:
        x = [q for q in nbrs(n, P[-1]) if q in S and q not in seen]
        if not x: return P
        P.append(x[0]); seen.add(x[0])

def load(n):
    with open(os.path.join(HERE, "sets", "n%d.txt" % n)) as f:
        return [tuple(map(int, l.split())) for l in f if l.strip()]

def row_identity(n, P):
    """4d_r + d_(r-1) + d_(r+1) = 3(2h_r + v_(r-1) + v_r + t_r) on rows, and sum(d) = S+1."""
    S = set(P); R = range(n)
    d = [3*sum((r, c) not in S for c in R) - n for r in R]
    h = [sum((r, c) not in S and (r, (c+1) % n) not in S for c in R) for r in R]
    v = [sum((r, c) not in S and ((r+1) % n, c) not in S for c in R) for r in R]
    t = [sum(p[0] == r for p in (P[0], P[-1])) for r in R]
    return sum(d) == sum(h)+sum(v)+1 == 2*n*n-3*len(P) and all(
        4*d[r]+d[r-1]+d[(r+1) % n] == 3*(2*h[r]+v[r-1]+v[r]+t[r]) for r in R)

def row_lemma(n):
    """two rows A over B, no adjacent empties in A nor between A and B, no cell with 3 or more
    neighbours inside the two rows, no 2x2 block, A not full: empties(B) = empties(A) + pairs(B)."""
    full = (1 << n)-1; rot = lambda x: (x << 1 | x >> (n-1)) & full
    cnt = 0
    for A in range(1, full):
        E = full ^ A
        if E & rot(E): continue
        L, Rr = rot(A), (A >> 1 | A << (n-1)) & full
        for B in range(full+1):
            F = full ^ B
            if E & F: continue
            if A & L & Rr & B or A & B & L & rot(B): continue
            if B & rot(B) & ((B >> 1 | B << (n-1)) & full) & A: continue
            cnt += 1
            if bin(F).count("1") != bin(E).count("1") + bin(F & rot(F)).count("1"): return 0
    return cnt

def integer_step(n, lim):
    """cyclic g with 4g_r+g_(r-1)+g_(r+1) >= -2: sum >= 0; if sum = 0 and g != 0 then every
    negative is -1 with neighbour sum 2 and both neighbours of every positive are -1."""
    cnt = 0
    for g in itertools.product(range(-lim, 2*lim+1), repeat=n):
        if sum(g) > 0 or any(4*g[i]+g[i-1]+g[(i+1) % n] < -2 for i in range(n)): continue
        if sum(g) < 0: return 0
        cnt += 1
        for i in range(n):
            a, b = g[i-1], g[(i+1) % n]
            if g[i] < 0 and (g[i] != -1 or min(a, b) < 0 or a+b != 2): return 0
            if g[i] > 0 and (a, b) != (-1, -1): return 0
    return cnt

def brute(n):
    N = [[r2*n+c2 for r2, c2 in nbrs(n, (r, c))] for r in range(n) for c in range(n)]
    hit = [0]*(n*n); used = [False]*(n*n); best = 0
    def go(v, d):
        nonlocal best
        best = max(best, d); used[v] = True
        for w in N[v]: hit[w] += 1
        for w in N[v]:
            if hit[w] == 1 and not used[w]: go(w, d+1)
        for w in N[v]: hit[w] -= 1
        used[v] = False
    go(0, 1); return best

def rows_by_mask(n):
    """mask -> (empty pairs in the row, runs) with runs as (first, last, inner mask)."""
    full = (1 << n) - 1; T = []
    for M in range(full):
        E = full & ~M
        h = bin(E & ((E << 1 | E >> (n-1)) & full)).count("1")
        runs = []
        for i in range(n):
            if M >> i & 1 and not M >> (i-1) % n & 1:
                j = i; inner = 0
                while M >> (j+1) % n & 1:
                    j = (j+1) % n; inner |= 1 << j
                if j != i: inner &= ~(1 << j)
                runs.append((i, j, inner))
        T.append((h, runs))
    return T

def canon(bot, top):
    """label 0: closed, 1: piece that contains a path end, >=2: piece with two open ends."""
    m = {0: 0, 1: 1}; out = []
    for x in bot + top:
        if x not in m: m[x] = len(m)
        out.append(m[x])
    n = len(bot)
    return tuple(out[:n]), tuple(out[n:])

def glue(lab, x, y):
    """join open ends with labels x, y; lab = list of all labels. False if a cycle closes."""
    if x == y and x >= 2: return False
    lo, hi = min(x, y), max(x, y)
    if hi >= 2:
        for i, v in enumerate(lab):
            if v == hi: lab[i] = lo
    return True

def advance(n, bot, top, ep, runs):
    """all ways to put a row with these runs under the open ends in bot."""
    acc = [(list(bot) + list(top), [0]*n, ep)]
    fresh = 100
    for a, b, inner in runs:
        nxt = []
        # each option: (columns left open below, number of path ends used)
        if a == b:
            opts = [((a,), 0), ((), 1)] if bot[a] else [((a,), 1)]
        else:
            free = [c for c in (a, b) if not bot[c]]
            opts = [(tuple(c for i, c in enumerate(free) if not m >> i & 1), bin(m).count("1"))
                    for m in range(1 << len(free))]
        ups = [c for c in ((a,) if a == b else (a, b)) if bot[c]]
        for lab, new, e in acc:
            for down, used in opts:
                if e + used > 2: continue
                L = lab + new; ok = True
                here = [L[c] for c in ups]
                if used: lbl = 1
                elif not ups: lbl = fresh
                else: lbl = here[0]
                if len(ups) == 2: ok = glue(L, here[0], here[1])
                elif len(ups) == 1 and used:
                    ok = glue(L, here[0], 1)
                    lbl = 1
                if not ok: continue
                N = L[2*n:]
                for c in down: N[c] = lbl
                nxt.append((L[:2*n], N, e + used))
        fresh += 1
        acc = nxt
    return [(N, L[n:], e) for L, N, e in acc]

def starts(n, T, cap):
    full = (1 << n) - 1
    def images(x):
        y = sum(1 << (n-1-i) for i in range(n) if x >> i & 1)
        return [((z << r) | (z >> (n-r))) & full for z in (x, y) for r in range(n)]
    for M in range(full):
        if T[M][0] > cap: continue
        I = images(M)
        if min(I) < M: continue
        stab = [i for i, z in enumerate(I) if z == M]
        X = M
        while True:
            J = images(X)
            if all(J[i] >= X for i in stab): yield M, X
            if X == 0: break
            X = (X-1) & M

def maximum_at_least(n, k, part=0, parts=1):
    """best size >= k over all induced paths, or None if there is none."""
    S = 2*n*n - 3*k - 1
    if S < 0: return None
    full = (1 << n) - 1; T = rows_by_mask(n); cap = [j*S//n for j in range(n+1)]
    pc = [bin(x).count("1") for x in range(full+1)]
    best = None; memo = {}
    for num, (M0, X) in enumerate(starts(n, T, cap[1])):
        if num % parts != part: continue
        ends = tuple(i+2 if X >> i & 1 else 0 for i in range(n))
        cur = {}
        if any(X & r[2] for r in T[M0][1]): continue
        for b, t, e in advance(n, ends, ends, 0, T[M0][1]):
            b, t = canon(b, t); cur[(M0, b, t, e)] = T[M0][0]
        for r in range(1, n):
            new = {}; c0, c1 = cap[r], cap[r+1]
            for (M, bot, top, ep), s in cur.items():
                D = sum(1 << i for i in range(n) if bot[i])
                key = (M, D, c0-s, c1-s)
                opts = memo.get(key)
                if opts is None:
                    opts = []; F = full & ~M; Z = F
                    while True:
                        if pc[Z] <= c0-s:
                            Q = D | (F & ~Z)
                            if Q != full and pc[Z] + T[Q][0] <= c1-s and not any(D & x[2] for x in T[Q][1]):
                                opts.append((Q, pc[Z] + T[Q][0]))
                        if Z == 0: break
                        Z = (Z-1) & F
                    memo[key] = opts
                for Q, d in opts:
                    for b, t, e in advance(n, bot, top, ep, T[Q][1]):
                        b, t = canon(b, t); kk = (Q, b, t, e)
                        if new.get(kk, 1 << 30) > s+d: new[kk] = s+d
            cur = new
            if not cur: break
        for (M, bot, top, ep), s in cur.items():
            D = sum(1 << i for i in range(n) if bot[i])
            if D != X or M & ~D & M0 or ep != 2: continue
            s += pc[full & ~M & ~M0]
            if s > S: continue
            L = list(bot + top)
            if all(glue(L, L[i], L[n+i]) for i in range(n) if D >> i & 1):
                size, rem = divmod(2*n*n - 1 - s, 3)
                if rem: raise SystemExit("[VERIFY FAIL] edge count identity")
                if best is None or size > best: best = size
    return best

def main():
    for n in range(5, NMAX+1, 3):
        P = order(n, cells(n)); k = value(n)
        if not check_path(n, k, P): fail("family n=%d" % n)
        if n <= 62 and not (row_identity(n, P) and row_identity(n, [(c, r) for r, c in P])): fail("identity n=%d" % n)
    print("family: induced paths with (2n-3)(n+1)/3 cells for all n = 2 mod 3, 5 <= n <= %d" % NMAX, flush=True)
    for n in (5, 6, 7, 8, 9, 10):
        if not row_lemma(n): fail("row lemma n=%d" % n)
    for n, lim in ((5, 3), (6, 2), (7, 2)):
        if not integer_step(n, lim): fail("integer step n=%d" % n)
    print("upper bound ingredients ok", flush=True)
    if brute(5) != value(5): fail("enumeration n=5")
    for n in (5, 8, 11, 14):
        if maximum_at_least(n, value(n)+1) is not None: fail("larger path n=%d" % n)
    for n in (5, 8):
        if maximum_at_least(n, value(n)) != value(n): fail("enumeration n=%d" % n)
    print("exhaustive enumeration agrees for n = 5, 8, 11, 14", flush=True)
    ns = sorted(int(f[1:-4]) for f in os.listdir(os.path.join(HERE, "sets")))
    if not ns: fail("no sets")
    for n in ns:
        P = load(n); k = len(P)
        if n % 3 != 2 or k != value(n) or not check_path(n, k, P): fail("path n=%d" % n)
        Q = list(P); Q[3], Q[k//2] = Q[k//2], Q[3]; S = set(P)
        chord = next(q for q in ((r, c) for r in range(n) for c in range(n)) if q not in S
                     and any(p in nbrs(n, q) and abs(p[0]-q[0])+abs(p[1]-q[1]) == n-1 for p in P[1:-1]))
        for m in (P[:-1]+[P[0]], Q, P[:-1]+[chord], P+[chord], P[:-1]+[(n, 0)], P[:-1], P[1:]):
            if check_path(n, k, m) or (len(m) == k+1 and check_path(n, k+1, m)): fail("mutation accepted")
        print("n=%d: %d cells, optimal" % (n, k), flush=True)
    print("[VERIFY PASS]")
if __name__ == "__main__": main()
