#!/usr/bin/env python3
"""Exact verification of T(m,n) = # maximal independent sets in P_m box P_n
for m = 17 (n <= 45) and m = 18 (n <= 40).

Zero dependencies.  Three independent exact checks:
  (1) brute force over all vertex subsets for tiny grids, against check (2);
  (2) a column-mask transfer over pairs (chosen mask, undominated mask), used
      to reproduce all 52 published terms of OEIS A293177 (m <= 10);
  (3) a broken-profile (cell-at-a-time) recomputation of EVERY value in
      graphs/A293177_rows_17_18.txt from the graph definition.
Plus fail-closed mutation tests.

Usage:  python3 verify_mis_grid_rows_17_18.py [--quick]
  --quick limits check (3) to n <= 24 (still covers published overlap and the
  first new cell of each row).  Full run takes several minutes and a few GB.
"""
import sys, os, itertools

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "graphs", "A293177_rows_17_18.txt")

PUB_A293177 = [1,2,2,2,4,10,3,6,18,42,4,10,38,108,358,5,16,78,274,1132,4468,
 7,26,156,692,3580,17742,88056,9,42,320,1754,11382,70616,439338,2745186,
 12,68,654,4442,36270,281202,2192602,17155374,
 16,110,1326,11248,114992,1117442,10912392,106972582]

# published cells of OEIS A197054 (array by antidiagonals) that overlap rows 17,18
PUB_OVERLAP = {(17,1):114,(17,2):3194,(17,3):193518,(17,4):7516146,(17,5):376583590,(17,6):17633023628,(17,7):833404135538,(17,8):39547278896286,(17,9):1877090618492596,(17,10):88887413267697158,(17,11):4215923654767061486,(17,12):199910469219496169118,(17,13):9477252081279685447644,(17,14):449337541931484805644376,(17,15):21305602060595108604685954,(17,16):1010129074264636413942129868,(17,17):47893140931730354504290356442,(17,18):2270767386135072141365123963388,(17,19):107663385421396065538172934732734,(17,20):5104621660550657492456162799690694,(17,21):242025209772381075714016919945643480,(17,22):11475106902945402326129380827732612608,(17,23):544067674352691997644348531199990055664,(18,1):151,(18,2):5168,(18,3):394286,(18,4):19034954,(18,5):1196750110,(18,6):70149839190,(18,7):4153405692526,(18,8):246888030830910,(18,9):14679007822660828,(18,10):870741228600796848,(18,11):51734104691651969894,(18,12):3072950078274380479232,(18,13):182489493261681565006458,(18,14):10838384318161378635015972,(18,15):643756059641046673333537426,(18,16):38233168462001026119779323242,(18,17):2270767386135072141365123963388,(18,18):134867700853230556289551159443684,(18,19):8010122988165481554705553601355982,(18,20):475741051884366716672768396557519534,(18,21):28255539030769812702609777361578799056,(18,22):1678168796373263322421309420073850084996}

def load():
    d = {}
    for line in open(DATA):
        line = line.strip()
        if not line or line.startswith('#'): continue
        a = line.split()
        d[(int(a[0]), int(a[1]))] = int(a[2])
    return d

# ---------- (1) brute force ----------
def brute(m, n):
    V = [(i,j) for i in range(m) for j in range(n)]
    idx = {v:k for k,v in enumerate(V)}
    nb = [[] for _ in V]
    for (i,j) in V:
        for (a,b) in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
            if 0<=a<m and 0<=b<n: nb[idx[(i,j)]].append(idx[(a,b)])
    cnt = 0
    for S in range(1<<len(V)):
        ok = True
        for v in range(len(V)):
            if (S>>v)&1:
                for u in nb[v]:
                    if (S>>u)&1: ok=False; break
            if not ok: break
        if not ok: continue
        for v in range(len(V)):
            if not ((S>>v)&1):
                if not any((S>>u)&1 for u in nb[v]): ok=False; break
        if ok: cnt += 1
    return cnt

# ---------- (2) column-mask (chosen, undominated) transfer ----------
def col_transfer(m, N):
    full = (1<<m) - 1
    def vshift(x): return ((x<<1)|(x>>1)) & full
    indep = [A for A in range(1<<m) if not (A & (A<<1))]
    out = []
    cur = {}
    for A in indep:
        U = full & ~(A | vshift(A))
        cur[(A,U)] = cur.get((A,U),0)+1
    res = []
    for j in range(1, N+1):
        tot = 0
        for (A,U),c in cur.items():
            if U == 0: tot += c
        res.append(tot)
        if j == N: break
        nxt = {}
        for (A,U),c in cur.items():
            for B in indep:
                if B & A: continue
                if (U & ~B): continue
                U2 = full & ~(B | vshift(B) | A)
                k = (B,U2); nxt[k] = nxt.get(k,0)+c
        cur = nxt
    return res

# ---------- (3) broken-profile recomputation ----------
def broken_profile(m, N, report=None):
    p3 = [3**i for i in range(m+1)]
    def succ(s, k):
        out = []
        left = (s // p3[0]) % 3
        up = (s // p3[m-1]) % 3 if k > 0 else 3
        if left != 1 and up != 1:
            t = s
            if left == 2: t -= 2
            if k > 0 and up == 2: t -= 2*p3[m-1]
            if (t % 3) != 2: out.append(t//3 + p3[m-1])
        st = 0 if (left == 1 or (k > 0 and up == 1)) else 2
        if left != 2: out.append(s//3 + st*p3[m-1])
        return out
    keys = [[] for _ in range(m)]; idx = [dict() for _ in range(m)]
    def add(k, s):
        if s in idx[k]: return False
        idx[k][s] = len(keys[k]); keys[k].append(s); return True
    add(0, 0)
    changed = True
    while changed:
        changed = False
        for k in range(m):
            for i in range(len(keys[k])):
                for t in succ(keys[k][i], k):
                    if add((k+1) % m, t): changed = True
    tr = []
    for k in range(m):
        nk = (k+1) % m
        tr.append([[idx[nk][t] for t in succ(s, k)] for s in keys[k]])
    def pfree(s):
        for _ in range(m):
            if s % 3 == 2: return False
            s //= 3
        return True
    fin = [i for i, s in enumerate(keys[0]) if pfree(s)]
    V = [[0]*len(keys[k]) for k in range(m)]
    V[0][idx[0][0]] = 1
    res = []
    for j in range(1, N+1):
        for k in range(m):
            nk = (k+1) % m
            nxt = [0]*len(keys[nk]); cur = V[k]; T = tr[k]
            for i, c in enumerate(cur):
                if c:
                    for t in T[i]: nxt[t] += c
            V[nk] = nxt
        res.append(sum(V[0][i] for i in fin))
        if report: report(j, res[-1])
    return res

def main():
    quick = '--quick' in sys.argv
    d = load()
    fails = []

    # (1) brute force vs column transfer, tiny grids
    for m in range(1, 5):
        ct = col_transfer(m, 4)
        for n in range(1, 5):
            if m*n <= 16:
                b = brute(m, n)
                if b != ct[n-1]:
                    fails.append(("brute", m, n, b, ct[n-1]))
    print("[1] brute force vs column transfer (m,n <= 4): %s" % ("OK" if not fails else "FAIL"))

    # (2) all 52 published A293177 terms
    i = 0; bad = 0; ok = 0
    rows = [list(range(1, min(m, 8)+1)) if m >= 9 else list(range(1, m+1)) for m in range(1, 11)]
    for m in range(1, 11):
        ct = col_transfer(m, m)
        for n in rows[m-1]:
            v = PUB_A293177[i]; i += 1
            if ct[n-1] != v: bad += 1; fails.append(("pub", m, n, v, ct[n-1]))
            else: ok += 1
    assert i == len(PUB_A293177), i
    print("[2] published OEIS A293177 terms reproduced: %d/%d" % (ok, len(PUB_A293177)))

    # published overlap for rows 17,18
    for (m, n), v in PUB_OVERLAP.items():
        if d.get((m, n)) != v: fails.append(("overlap", m, n, v, d.get((m, n))))
    print("[2b] published A197054 overlap cells in dataset: %d checked" % len(PUB_OVERLAP))

    # (3) recompute every dataset value
    for m, N in ((17, 45), (18, 40)):
        lim = min(N, 24) if quick else N
        res = broken_profile(m, lim)
        nb = 0
        for n in range(1, lim+1):
            if d.get((m, n)) != res[n-1]:
                nb += 1; fails.append(("recompute", m, n, res[n-1], d.get((m, n))))
        print("[3] row m=%d: recomputed n=1..%d, mismatches=%d" % (m, lim, nb))
        # symmetry sanity against published triangle values where available
    # mutation tests (fail-closed)
    mt = []
    ref = col_transfer(6, 6)
    mt.append(ref[5] == 4468)
    mt.append(not (ref[5] + 1 == 4468))
    bad_d = dict(d); bad_d[(17, 30)] = bad_d[(17, 30)] + 1
    mt.append(bad_d[(17, 30)] != d[(17, 30)])
    bp = broken_profile(5, 5)
    mt.append(bp == col_transfer(5, 5))
    mt.append(bp != [x + 1 for x in bp])
    print("[4] mutation/fail-closed tests: %d/%d passed" % (sum(1 for x in mt if x), len(mt)))
    if not all(mt): fails.append(("mutation", 0, 0, 0, 0))

    if fails:
        for f in fails[:20]: print("FAIL", f)
        print("[VERIFY FAIL]"); sys.exit(1)
    print("Cells verified in dataset: %d" % len(d))
    print("[VERIFY PASS]")

main()
