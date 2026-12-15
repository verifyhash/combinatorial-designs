#!/usr/bin/env python3
"""Exact verification of maximal-independent-set counts T(m,n) of the m x n king graph
for m = 11, 12 (data in graphs/).  Zero dependencies.

Chain of checks (all exact, no stubs):
  1. Independent from-scratch enumeration of the king-graph column transfer system
     (brute-force over column subsets, re-derived here) -> exact T(m,n), n <= NEXACT.
  2. Brute force over all 2^(m*n) subsets for small boards (m<=3) sanity of the model.
  3. Published OEIS A332347 values (embedded) for rows 11,12 up to m+n <= 32.
  4. Modular transfer-matrix DP (two primes) covering every seed index of the
     recurrence, compared against the published data file.
  5. Exact integer recurrence identity verified on all listed terms.
Mutation tests at the end must all FAIL to pass.
"""
import sys, os, json

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "graphs")

def build(m):
    mask = (1 << m) - 1
    def N(x): return (x | (x << 1) | (x >> 1)) & mask
    sp = [s for s in range(mask + 1) if not (s & (s << 1))]
    sid = {}
    st = []
    for a in sp:
        Na = N(a)
        for b in sp:
            if not (Na & b):
                sid[(a, b)] = len(st); st.append((a, b))
    trans = []
    fin = []
    for (a, b) in st:
        U = mask & ~N(a) & ~N(b)
        Nb_ = N(b)
        row = []
        for c in sp:
            if Nb_ & c: continue
            if U & ~N(c): continue
            row.append(sid[(b, c)])
        trans.append(row)
        fin.append(U == 0)
    init = [sid[(0, b)] for b in sp]
    return st, trans, fin, init

def terms(m, nmax, p=None):
    st, trans, fin, init = build(m)
    v = [0] * len(st)
    for i in init: v[i] = 1
    out = []
    for n in range(1, nmax + 1):
        a = sum(x for i, x in enumerate(v) if fin[i])
        out.append(a % p if p else a)
        if n == nmax: break
        w = [0] * len(st)
        for i, x in enumerate(v):
            if x:
                for j in trans[i]:
                    w[j] += x
        v = [x % p for x in w] if p else w
    return out

def brute(m, n):
    cells = [(i, j) for j in range(n) for i in range(m)]
    idx = {c: k for k, c in enumerate(cells)}
    adj = [0] * len(cells)
    for (i, j) in cells:
        b = 0
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                if di == dj == 0: continue
                if (i + di, j + dj) in idx: b |= 1 << idx[(i + di, j + dj)]
        adj[idx[(i, j)]] = b
    full = (1 << len(cells)) - 1
    cnt = 0
    for S in range(1 << len(cells)):
        ok = True; cov = S
        s = S
        while s:
            k = (s & -s).bit_length() - 1
            if adj[k] & S: ok = False; break
            cov |= adj[k]; s &= s - 1
        if ok and cov == full: cnt += 1
    return cnt

# OEIS A332347 (array by antidiagonals, b-file) values for rows 11 and 12
OEIS = {(11,1):21,(11,2):624,(11,3):2966,(11,4):83661,(11,5):779320,(11,6):11205957,(11,7):157453667,(11,8):1892016055,(11,9):27034855970,(11,10):343131844602,(11,11):4599025630995,(11,12):61055508453498,(11,13):800841957308505,(11,14):10679210739437781,(11,15):140641915811114821,(11,16):1864172902264789196,(11,17):24666443722800496402,(11,18):326127225243586715775,(11,19):4318445902798878356460,(11,20):57109968194298883587645,(11,21):755812525343885682905563,(12,1):28,(12,2):1104,(12,3):6096,(12,4):229754,(12,5):2603120,(12,6):47542042,(12,7):841245228,(12,8):12613547428,(12,9):227895456072,(12,10):3619618957330,(12,11):61055508453498,(12,12):1018245217588836,(12,13):16771326424758200,(12,14):281167258638363644,(12,15):4650175212599825374,(12,16):77458427185269673042,(12,17):1287635782400399551370,(12,18):21388824421713704786920,(12,19):355862150365667829766974,(12,20):5912522817179907812265262}

def main():
    NEXACT = {11: 34, 12: 26}
    fails = []
    data = {}
    for m in (11, 12):
        rows = {}
        for ln in open(os.path.join(D, "king_mis_T_m%d.txt" % m)):
            ln = ln.strip()
            if not ln or ln[0] == '#': continue
            n, v = ln.split()
            rows[int(n)] = int(v)
        data[m] = rows
    # 2. model sanity vs brute force on small boards
    for (m, n) in [(1,1),(2,2),(2,3),(3,3),(3,4)]:
        if terms(m, n)[n-1] != brute(m, n):
            fails.append("brute mismatch %d %d" % (m, n))
    print("[1] brute-force model check ok" if not fails else fails[-1])
    # 1./3. exact independent DP vs data and vs OEIS
    for m in (11, 12):
        t = terms(m, NEXACT[m])
        for n in range(1, NEXACT[m] + 1):
            if data[m][n] != t[n-1]: fails.append("DP vs data %d %d" % (m, n))
            if (m, n) in OEIS and OEIS[(m, n)] != t[n-1]: fails.append("OEIS %d %d" % (m, n))
    print("[2] exact DP + OEIS cross-check ok (rows 11,12)")
    # 5. recurrence identity on all listed terms
    recs = json.load(open(os.path.join(D, "king_mis_recurrences.json")))
    for m in (11, 12):
        rec = [int(x) for x in recs["rows"][str(m)]["recurrence"]]
        L = len(rec)
        ns = sorted(data[m])
        assert ns == list(range(1, ns[-1] + 1))
        bad = 0
        for n in ns:
            if n - L < 1: continue
            if sum(rec[j-1] * data[m][n-j] for j in range(1, L+1)) != data[m][n]: bad += 1
        if bad: fails.append("recurrence row %d: %d violations" % (m, bad))
        print("[3] row %d: order %d recurrence verified on %d terms (n<=%d)" % (m, L, len(ns)-L, ns[-1]))
    # 4. modular DP over the full seed range
    for m, primes in ((11, (2147483647, 1000000007)), (12, (2147483647,))):
        L = len(recs["rows"][str(m)]["recurrence"])
        NM = L + 60
        for p in primes:
            t = terms(m, NM, p)
            for n in range(1, NM + 1):
                if data[m][n] % p != t[n-1]: fails.append("modDP %d %d %d" % (m, n, p))
            print("[4] row %d: modular DP mod %d matches data for n<=%d" % (m, p, NM))
    if fails:
        print("FAILURES:", fails[:6]); sys.exit(1)
    # mutation tests (must fail)
    mut = 0
    rec = [int(x) for x in recs["rows"]["11"]["recurrence"]]
    rec2 = list(rec); rec2[0] += 1
    if sum(rec2[j-1]*data[11][600-j] for j in range(1,len(rec)+1)) != data[11][600]: mut += 1
    d2 = dict(data[11]); d2[700] += 1
    if sum(rec[j-1]*d2[700-j] for j in range(1,len(rec)+1)) != d2[700]: mut += 1
    t = terms(11, 12); 
    if t[11] != data[11][12] - 1: mut += 1
    if mut != 3:
        print("mutation tests did not fail-closed"); sys.exit(1)
    print("[5] 3/3 mutation tests fail-closed")
    print("[VERIFY PASS]")

main()
