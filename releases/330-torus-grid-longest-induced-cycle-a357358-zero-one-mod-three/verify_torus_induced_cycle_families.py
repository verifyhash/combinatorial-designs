#!/usr/bin/env python3
"""Checks induced cycles in n X n torus grids for n = 0, 1 (mod 3) and that a(19) = 228.
usage: python3 -I verify_torus_induced_cycle_families.py     (a few minutes, two processes)
1. builds the three families for every size up to NMAX and checks them cell by cell:
   exactly two chosen torus neighbours, one connected component, stated size;
2. for n = 0 (mod 3) follows the walk written in the README and checks that it visits
   every chosen cell once; for n = 4 (mod 6) checks the steps of the splice;
3. checks every file in graphs/ in the same way, and that damaged inputs are rejected;
4. shows by an exhaustive row enumeration that n = 19 has no induced cycle with 229 or
   more cells. The enumeration is compared with a plain one for n = 4, 5, 6 and must
   find the optimum, and nothing larger, for further sizes up to 14.
Counting: for an induced cycle with L cells the number of adjacent empty-empty
pairs is S = 2n^2-3L. Let s_r count those inside row r and between rows r, r+1.
Some cyclic choice of the first row makes each prefix s_0+...+s_(j-1) at most
floor(j*S/n). All fillings within these caps are enumerated, first row up to
rotation and reflection. A target L covers every larger L, whose S is smaller."""
import multiprocessing, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); NMAX = 200; PARTS = 60
SMALL = {4: 8, 5: 15, 6: 20, 7: 28, 8: 40, 9: 48, 10: 58, 11: 77, 12: 88, 13: 104, 14: 126}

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

def size(n):
    return 2*n*(n-1)//3 - (4 if n % 6 == 4 else 0)

def lattice(n):
    """n = 3a+4: cell (r, c) is chosen iff position (c-2r) mod n of X.X.(XX.)^a is X."""
    w = "X.X." + "XX."*((n-4)//3)
    return {(r, c) for r in range(n) for c in range(n) if w[(c-2*r) % n] == "X"}

OUT = {(0, 10), (1, 9), (1, 10), (2, 11), (2, 12), (3, 11)}; IN = {(1, 11), (2, 10)}

def family(n):
    if n % 3 == 0:
        m = n//3
        T = [".XX"*(m-1) + "X..", "X.X"*(m-2) + "X...XX", "XX."*m]
        G = [T[r % 3] for r in range(n-4)] + ["XX."*(m-2) + "XXX.X.", ".XX"*(m-2) + "..X.XX", "X.X"*m, "XX."*(m-1) + "X.."]
        return sorted((r, c) for r in range(n) for c in range(n) if G[r][c] == "X")
    return sorted(lattice(n) if n % 6 == 1 else lattice(n) - OUT | IN)

def walk(n):
    m = n//3; k = n-4; A = "RURURR"; B = "LDLDLL"; h = (m-2)//2 if m % 2 == 0 else (m-3)//2
    s = "ULULULUURR" + "DR"*k
    if m % 2 == 0: s += (A + "DR"*k)*(h-1) + A + "DR"*(k-1) + "RDDRDDLL" + "UL"*k + (B + "UL"*k)*(h-1)
    else: s += (A + "DR"*k)*h + "RUULUULL" + "UL"*(k-1) + (B + "UL"*k)*h
    return s + B + "UL"*(k-2)

def check_walk(n, P, w):
    step = {"R": (0, 1), "L": (0, -1), "U": (-1, 0), "D": (1, 0)}; p = (0, 1); seen = []
    for x in w:
        seen.append(p); p = ((p[0]+step[x][0]) % n, (p[1]+step[x][1]) % n)
    return p == (0, 1) and len(seen) == len(P) and set(seen) == set(P)

def check_splice(n):
    """the lattice is two induced cycles, the removed triples lie in different ones."""
    S = lattice(n); comp = []; left = set(S)
    if any(len(nbrs(n, p) & S) != 2 for p in S): return False
    while left:
        todo = [next(iter(left))]; seen = set(todo)
        while todo:
            for q in nbrs(n, todo.pop()) & S:
                if q not in seen: seen.add(q); todo.append(q)
        comp.append(seen); left -= seen
    if len(comp) != 2 or len(comp[0]) != len(comp[1]) or not OUT <= S or IN & S: return False
    t1 = {(3, 11), (2, 11), (2, 12)}; t2 = {(1, 9), (1, 10), (0, 10)}
    if not any(t1 <= comp[i] and t2 <= comp[1-i] for i in (0, 1)): return False
    K = S - OUT
    return nbrs(n, (1, 11)) & K == {(1, 12), (0, 11)} and nbrs(n, (2, 10)) & K == {(2, 9), (3, 10)}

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

def longest_at_least(n, target, part=0, parts=1):
    """largest induced cycle length >= target (n >= 4), or None if there is none.
    A straight cycle of n cells filling one row is left out; every target used is > n.
    Only first rows number part, part+parts, ... are used, so all parts together are complete."""
    S = 2*n*n - 3*target
    if target <= n: fail("target too small")
    if S < 0: return None
    full = (1 << n) - 1; T = rows_by_mask(n); cap = [j*S//n for j in range(n+1)]
    best = None; memo = {}
    def options(M, D, a, b):
        """rows that fit below row M with open ends D: a, b = room left before and after the new row."""
        key = (M, D, a, b); opts = memo.get(key)
        if opts is None:
            opts = []; F = full & ~M; Z = F
            while True:
                z = Z.bit_count()
                if z <= a:
                    Q = D | (F & ~Z)
                    if Q != full:
                        h, runs, inner, single = T[Q]
                        if z + h <= b and not D & inner and not single & ~D: opts.append((Q, z+h, runs))
                if Z == 0: break
                Z = (Z-1) & F
            memo[key] = opts
        return opts
    for number, (M0, X) in enumerate(starts(n, T, cap[1])):
        if number % parts != part: continue
        if len(memo) > 400000: memo.clear()
        ends = tuple(i+1 if X >> i & 1 else 0 for i in range(n))
        a = advance(n, ends + ends, False, M0, T[M0][1])
        if a is None: continue
        cur = {(M0,) + a: T[M0][0]}
        for r in range(1, n):
            new = {}; c0, c1 = cap[r], cap[r+1]; c2 = cap[r+2] if r+2 <= n else None
            for (M, lab, done), s in cur.items():
                D = 0
                for i in range(n):
                    if lab[i]: D |= 1 << i
                for Q, d, runs in options(M, D, c0-s, c1-s):
                    a = advance(n, lab, done, Q, runs)
                    if a is None: continue
                    t = s+d
                    if c2 is not None:          # a state that no next row can follow is dropped at once
                        D2 = 0; lb = a[0]
                        for i in range(n):
                            if lb[i]: D2 |= 1 << i
                        if not options(Q, D2, c1-t, c2-t): continue
                    kk = (Q,) + a
                    if new.get(kk, 1 << 30) > t: new[kk] = t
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

def part19(p):
    return longest_at_least(19, 229, p, PARTS)

def main():
    t0 = time.time()
    for n in (4, 5, 6):
        if brute(n) != SMALL[n]: fail("plain enumeration n=%d" % n)
    for n, v in SMALL.items():
        if longest_at_least(n, v) != v or longest_at_least(n, v+1) is not None: fail("self-test n=%d" % n)
        if longest_at_least(n, v+1, 0, 2) is not None or v not in [longest_at_least(n, v, p, 3) for p in range(3)]: fail("parts n=%d" % n)
    print("self-tests n = 4..14 ok (%.0fs)" % (time.time()-t0), flush=True)
    for n in range(12, NMAX+1):
        if n % 3 == 2: continue
        P = family(n)
        if not check_cycle(n, size(n), P): fail("family n=%d" % n)
        if n % 3 == 0 and (not check_walk(n, P, walk(n)) or check_walk(n, P, walk(n)[:-2])): fail("walk n=%d" % n)
        if n % 6 == 4 and not check_splice(n): fail("splice n=%d" % n)
    print("families ok for all n = 0, 1 mod 3, 12 <= n <= %d (%.0fs)" % (NMAX, time.time()-t0), flush=True)
    ns = sorted(int(f[1:-4]) for f in os.listdir(os.path.join(HERE, "graphs")))
    if 19 not in ns: fail("missing file")
    for n in ns:
        P = load(n); L = len(P)
        if n % 3 == 2 or L != size(n) or not check_cycle(n, L, P): fail("cycle n=%d" % n)
        S = set(P); off = next((r, c) for r in range(n) for c in range(n) if (r, c) not in S)
        ring = [(r, c) for r in (0, 3) for c in range(n)]
        for m in (P[1:], P[:-1] + [P[0]], P[1:] + [off], P + [off], P[1:] + [(n, 0)], ring):
            if check_cycle(n, len(m), m) or check_cycle(n, L, m): fail("mutation accepted")
        if check_cycle(n, L+1, P): fail("wrong length accepted")
        if n % 6 == 4 and check_cycle(n, len(lattice(n)), sorted(lattice(n))): fail("two cycles accepted")
        print("n=%d: induced cycle with %d cells" % (n, L), flush=True)
    with multiprocessing.Pool(2) as pool:
        for i, r in enumerate(pool.imap(part19, range(PARTS))):
            if r is not None: fail("longer cycle exists for n=19")
            if i % 10 == 9: print("n=19: %d of %d parts done (%.0fs)" % (i+1, PARTS, time.time()-t0), flush=True)
    print("n=19: no induced cycle with 229 or more cells, so a(19) = 228")
    print("[VERIFY PASS]")
if __name__ == "__main__": main()
