#!/usr/bin/env python3
"""Checks exact values a(n) of the longest induced cycle in the n X n torus grid.
usage: python3 -I verify_torus_induced_cycle.py
1. every file in graphs/ is checked as a vertex set: each cell has exactly two
   chosen torus neighbours, one connected component, stated number of cells;
2. the explicit family with n(2n-1)/3 cells is built and checked for every
   n = 2 (mod 3), 5 <= n <= 302;
3. for the sizes listed in EXACT an exhaustive row enumeration shows that no
   longer induced cycle exists (for all n = 2 mod 3 the README has a proof);
4. the enumeration is compared with a plain enumeration of all induced cycles
   for n = 4, 5, 6 and must find the known optimum for further small sizes;
5. damaged inputs must be rejected.
Counting: for an induced cycle with L cells the number of adjacent empty-empty
pairs is S = 2n^2-3L. Let s_r count those inside row r and between rows r, r+1.
Some cyclic choice of the first row makes each prefix s_0+...+s_(j-1) at most
floor(j*S/n). All fillings within these caps are enumerated, first row up to
rotation and reflection. A target L covers every larger L, whose S is smaller."""
import itertools, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); NMAX = 302
EXACT = (10, 11, 12, 13, 14, 15, 17)
SMALL = {4: 8, 5: 15, 6: 20, 7: 28, 8: 40, 9: 48}

def fail(m): sys.exit("[VERIFY FAIL] " + m)

def nbrs(n, p):
    r, c = p
    return {((r+1) % n, c), ((r-1) % n, c), (r, (c+1) % n), (r, (c-1) % n)}

def check_cycle(n, L, P):
    S = set(P)
    if n < 4 or len(P) != L or len(S) != L or L < 4: return False
    if any(not (0 <= r < n and 0 <= c < n) for r, c in S): return False
    if any(len(nbrs(n, p) & S) != 2 for p in S): return False
    seen = {P[0]}; todo = [P[0]]
    while todo:
        for q in nbrs(n, todo.pop()) & S:
            if q not in seen: seen.add(q); todo.append(q)
    return len(seen) == L

def family(n):
    """cell (r, c) is empty iff (c - 2r) mod n is 1 mod 3 (n = 2 mod 3)."""
    return [(r, c) for r in range(n) for c in range(n) if (c - 2*r) % n % 3 != 1]

def row_identity(n, P):
    """4d_r + d_(r-1) + d_(r+1) = 3(2h_r + v_(r-1) + v_r), sum(d) = S = 2n^2-3L."""
    S = set(P); R = range(n)
    d = [3*sum((r, c) not in S for c in R) - n for r in R]
    h = [sum((r, c) not in S and (r, (c+1) % n) not in S for c in R) for r in R]
    v = [sum((r, c) not in S and ((r+1) % n, c) not in S for c in R) for r in R]
    return sum(d) == sum(h)+sum(v) == 2*n*n-3*len(P) and all(
        4*d[r]+d[r-1]+d[(r+1) % n] == 3*(2*h[r]+v[r-1]+v[r]) for r in R)

def integer_step(n, lim):
    """no cyclic integer g in the box with 4g_r+g_(r-1)+g_(r+1) >= -2 has a negative sum."""
    return all(sum(g) >= 0 or any(4*g[i]+g[i-1]+g[(i+1) % n] < -2 for i in range(n))
               for g in itertools.product(range(-lim, 2*lim+1), repeat=n))

def rows_by_mask(n):
    """mask -> (empty pairs in the row, runs (first, last), inner cells, single cells)."""
    full = (1 << n) - 1; T = []
    for M in range(full):
        E = full & ~M; runs = []; inner = single = 0
        for i in range(n):
            if M >> i & 1 and not M >> (i-1) % n & 1:
                j = i
                while M >> (j+1) % n & 1:
                    j = (j+1) % n
                    if M >> (j+1) % n & 1: inner |= 1 << j
                if i == j: single |= 1 << i
                runs.append((i, j))
        T.append((bin(E & ((E << 1 | E >> (n-1)) & full)).count("1"), runs, inner, single))
    return T

def canon(lab):
    m = {0: 0}; out = []
    for x in lab: out.append(m.setdefault(x, len(m)))
    return tuple(out)

def advance(n, lab, done, M, runs):
    """put a row under the open ends lab[:n]; lab[n:] are the ends above the first row.
    Labels name path pieces, 0 = no open end. Returns (labels, done) or None."""
    if done: return (lab, True) if not M else None
    L = list(lab); new = [0]*n; fresh = 1000; closed = 0
    for a, b in runs:
        ups = [L[c] for c in ({a, b}) if L[c]]
        if a == b: down = [a]
        else: down = [c for c in (a, b) if not L[c]]
        if len(ups) == 2:
            x, y = ups
            if x == y: closed += 1
            else:
                L = [x if v == y else v for v in L]; new = [x if v == y else v for v in new]
        elif ups: new[down[0]] = ups[0]
        else:
            fresh += 1
            for c in down: new[c] = fresh
    out = new + L[n:]
    if closed and (closed > 1 or any(out)): return None
    return canon(out), bool(closed)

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
        F = M & ~T[M][2] & ~T[M][3]; Y = F
        while True:
            X = Y | T[M][3]; J = images(X)
            if all(J[i] >= X for i in stab): yield M, X
            if Y == 0: break
            Y = (Y-1) & F

def longest_at_least(n, target):
    """largest induced cycle length >= target (n >= 4), or None if there is none.
    A straight cycle of n cells filling one row is left out; every target used is > n."""
    S = 2*n*n - 3*target
    if target <= n: fail("target too small")
    if S < 0: return None
    full = (1 << n) - 1; T = rows_by_mask(n); cap = [j*S//n for j in range(n+1)]
    best = None; memo = {}
    for M0, X in starts(n, T, cap[1]):
        ends = tuple(i+1 if X >> i & 1 else 0 for i in range(n))
        a = advance(n, ends + ends, False, M0, T[M0][1])
        if a is None: continue
        cur = {(M0,) + a: T[M0][0]}
        for r in range(1, n):
            new = {}
            for (M, lab, done), s in cur.items():
                D = sum(1 << i for i in range(n) if lab[i])
                key = (M, D, cap[r]-s, cap[r+1]-s); opts = memo.get(key)
                if opts is None:
                    opts = []; F = full & ~M; Z = F
                    while True:
                        z = bin(Z).count("1")
                        if z <= key[2]:
                            Q = D | (F & ~Z)
                            if Q != full:
                                h, runs, inner, single = T[Q]
                                if z + h <= key[3] and not D & inner and not single & ~D: opts.append((Q, z+h))
                        if Z == 0: break
                        Z = (Z-1) & F
                    memo[key] = opts
                for Q, d in opts:
                    a = advance(n, lab, done, Q, T[Q][1])
                    if a is not None:
                        kk = (Q,) + a
                        if new.get(kk, 1 << 30) > s+d: new[kk] = s+d
            cur = new
            if not cur: break
        for (M, lab, done), s in cur.items():
            D = sum(1 << i for i in range(n) if lab[i])
            if D != X or M & ~D & M0: continue
            s += bin(full & ~M & ~M0).count("1")
            if s > S: continue
            if not done:
                # pieces are edges of a graph on the seam columns; one cycle iff connected
                lab = list(lab); pieces = set(lab) - {0}
                if not pieces: continue
                for i in range(n):
                    if D >> i & 1 and lab[i] != lab[n+i]:
                        x, y = lab[i], lab[n+i]; lab = [x if v == y else v for v in lab]
                if len(set(lab) - {0}) != 1: continue
            size, rem = divmod(2*n*n - s, 3)
            if rem: fail("edge count identity")
            if best is None or size > best: best = size
    return best

def brute(n):
    """longest induced cycle through the origin by extending all induced paths."""
    N = [sorted(r*n+c for r, c in nbrs(n, (i//n, i % n))) for i in range(n*n)]
    hit = [0]*(n*n); used = [False]*(n*n); best = 0
    # the first step may be fixed by symmetry; hit of the origin's other neighbours is 1 already
    used[0] = True
    for w in N[0]: hit[w] += 1
    def go(v, d):
        nonlocal best
        used[v] = True
        for w in N[v]: hit[w] += 1
        for w in N[v]:
            if used[w]: continue
            if w in N[0]:
                if hit[w] == 2 and d >= 3: best = max(best, d+1)
            elif hit[w] == 1: go(w, d+1)
        for w in N[v]: hit[w] -= 1
        used[v] = False
    go(N[0][0], 2)
    return best

def load(n):
    with open(os.path.join(HERE, "graphs", "n%d.txt" % n)) as f:
        return [tuple(map(int, l.split())) for l in f if l.strip()]

def main():
    t0 = time.time()
    for n in (4, 5, 6):
        if brute(n) != SMALL[n]: fail("plain enumeration n=%d" % n)
    for n, v in SMALL.items():
        if longest_at_least(n, v-2) != v or longest_at_least(n, v+1) is not None: fail("self-test n=%d" % n)
    print("self-tests n = 4..9 ok", flush=True)
    for n in range(5, NMAX+1, 3):
        if not check_cycle(n, n*(2*n-1)//3, family(n)): fail("family n=%d" % n)
        if n <= 62 and not row_identity(n, family(n)): fail("row identity n=%d" % n)
    for n, lim in ((5, 3), (6, 2), (7, 2)):
        if not integer_step(n, lim): fail("integer step n=%d" % n)
    print("family: induced cycles with n(2n-1)/3 cells for all n = 2 mod 3, 5 <= n <= %d" % NMAX, flush=True)
    ns = sorted(int(f[1:-4]) for f in os.listdir(os.path.join(HERE, "graphs")))
    if not set(EXACT) <= set(ns): fail("missing sets")
    for n in ns:
        P = load(n); L = len(P)
        if n not in EXACT and (n % 3 != 2 or L != n*(2*n-1)//3): fail("value n=%d" % n)
        if not check_cycle(n, L, P) or not row_identity(n, P): fail("cycle n=%d" % n)
        S = set(P); off = next((r, c) for r in range(n) for c in range(n) if (r, c) not in S)
        ring = [(r, c) for r in (0, 3) for c in range(n)]
        for m in (P[1:], P[:-1] + [P[0]], P[1:] + [off], P + [off], P[1:] + [(n, 0)], ring):
            if check_cycle(n, len(m), m) or check_cycle(n, L, m): fail("mutation accepted")
        if check_cycle(n, L+1, P): fail("wrong length accepted")
        if n in EXACT:
            if longest_at_least(n, L+1) is not None: fail("longer cycle exists n=%d" % n)
            if n % 3 == 2 and longest_at_least(n, L) != L: fail("enumeration misses n=%d" % n)
        print("n=%d: %d cells, %s (%.0fs)" % (n, L, "no longer one by enumeration" if n in EXACT
              else "optimal by the README proof", time.time()-t0), flush=True)
    print("[VERIFY PASS]")
if __name__ == "__main__": main()
