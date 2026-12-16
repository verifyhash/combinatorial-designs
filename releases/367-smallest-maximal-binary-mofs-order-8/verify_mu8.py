#!/usr/bin/env python3
"""Exact verification: the 15 squares in matrices/maxmofs8_k15.txt form a
type-maximal set of binary MOFS of type (8;4,4), hence mu(8) <= 15.

Checks (all exhaustive and complete):
 (1) each matrix is 8x8 (0,1) with every row sum and column sum equal to 4;
 (2) every pair F,G satisfies |{cells with 1 in both}| = lambda_1^2 = 16;
 (3) NO 8x8 (0,1) matrix with all row/column sums 4 is orthogonal to all 15,
     by exhaustive meet-in-the-middle over all 70^4 x 70^4 row-splittings
     (= every one of the 116963796250 such matrices).
"""
import sys, os, itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

def load(path):
    sq, cur = [], []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            if cur: sq.append(cur); cur = []
            continue
        cur.append([int(c) for c in line])
    if cur: sq.append(cur)
    return [np.array(s, dtype=np.int8) for s in sq]

def check(squares, verbose=True):
    k = len(squares)
    for F in squares:
        if F.shape != (8, 8): return "shape"
        if set(np.unique(F).tolist()) - {0, 1}: return "entries"
        if not (F.sum(1) == 4).all() or not (F.sum(0) == 4).all(): return "freq-square"
    for i in range(k):
        for j in range(i+1, k):
            if int((squares[i] & squares[j]).sum()) != 16: return f"orth({i},{j})"
            if np.array_equal(squares[i], squares[j]): return f"dup({i},{j})"
    # ---- exhaustive non-extendability ----
    rows = [m for m in range(256) if bin(m).count('1') == 4]
    assert len(rows) == 70
    R = np.array(rows, dtype=np.int32)
    bits = ((R[:, None] >> np.arange(8)[None, :]) & 1).astype(np.int16)  # (70,8)
    # per-position overlap of a row mask with row p of square j
    def ov(p):                       # (70,k)
        sr = np.array([[int(squares[j][p, c]) for c in range(8)] for j in range(k)], dtype=np.int16)
        return bits @ sr.T
    OV = [ov(p) for p in range(8)]

    def pair(p):                     # all (row_p,row_{p+1}) combos -> colsum,(k) overlaps
        cs = (bits[:, None, :] + bits[None, :, :]).reshape(4900, 8)
        o = (OV[p][:, None, :] + OV[p+1][None, :, :]).reshape(4900, k)
        return cs.astype(np.int16), o.astype(np.int16)

    C1, M1 = np.uint64(0x9E3779B97F4A7C15), np.uint64(0xC2B2AE3D27D4EB4F)
    def packkey(cs, o):
        a = np.zeros(cs.shape[0], dtype=np.uint64)
        for c in range(8):
            a |= cs[:, c].astype(np.uint64) << np.uint64(4*c)
        for j in range(min(k, 6)):
            a |= o[:, j].astype(np.uint64) << np.uint64(32 + 5*j)
        b = np.zeros(cs.shape[0], dtype=np.uint64)
        for j in range(6, k):
            b |= o[:, j].astype(np.uint64) << np.uint64(5*(j-6))
        return (a * C1) ^ (b * M1)

    def halves(p0, want_top):
        """yield (keys, idx) over all 70^4 four-row halves at positions p0..p0+3"""
        csA, ovA = pair(p0); csB, ovB = pair(p0+2)
        keys = np.empty(4900*4900, dtype=np.uint64)
        idx = np.empty(4900*4900, dtype=np.uint32)
        n = 0
        for i in range(4900):
            cs = csA[i][None, :] + csB
            o = ovA[i][None, :] + ovB
            if want_top:
                good = (cs <= 4).all(1)
            else:
                good = (cs <= 4).all(1)
                cs = 4 - cs; o = 16 - o
            if not good.any(): continue
            cs2 = cs[good]; o2 = o[good]
            kk = packkey(cs2, o2)
            m = kk.shape[0]
            keys[n:n+m] = kk
            idx[n:n+m] = (np.uint32(i) << np.uint32(13)) | np.nonzero(good)[0].astype(np.uint32)
            n += m
        return keys[:n], idx[:n]

    if verbose: print("  enumerating top halves ...", flush=True)
    kt, it_ = halves(0, True)
    order = np.argsort(kt, kind='stable'); kt = kt[order]; it_ = it_[order]
    if verbose: print(f"  {kt.size} top halves; enumerating bottom halves ...", flush=True)
    kb, ib = halves(4, False)
    lo = np.searchsorted(kt, kb, 'left'); hi = np.searchsorted(kt, kb, 'right')
    hits = np.nonzero(hi > lo)[0]
    if verbose: print(f"  {hits.size} hash candidates to check exactly", flush=True)
    Sm = [int(sum(int(squares[j][r][c]) << (8*r+c) for r in range(8) for c in range(8))) for j in range(k)]
    def rebuild(ix, base):
        i, g = ix >> 13, ix & 8191
        a, b = divmod(i, 70); c, d = divmod(g, 70)
        v = 0
        for t, rr in enumerate([rows[a], rows[b], rows[c], rows[d]]):
            v |= rr << (8*(base+t))
        return v
    for h in hits:
        M = rebuild(int(ib[h]), 4)
        for t in range(int(lo[h]), int(hi[h])):
            cand = M | rebuild(int(it_[t]), 0)
            if any(bin((cand >> (8*r)) & 0xFF).count('1') != 4 for r in range(8)): continue
            if any(sum((cand >> (8*r+c)) & 1 for r in range(8)) != 4 for c in range(8)): continue
            if all(bin(cand & Sm[j]).count('1') == 16 for j in range(k)):
                return f"EXTENDABLE by {cand:016x}"
    return None

def main():
    squares = load(os.path.join(HERE, 'matrices', 'maxmofs8_k15.txt'))
    print(f"loaded {len(squares)} squares of order 8")
    if len(squares) != 15:
        print("[VERIFY FAIL] expected 15 squares"); sys.exit(1)
    err = check(squares)
    if err:
        print(f"[VERIFY FAIL] {err}"); sys.exit(1)
    print("mu(8) <= 15 : 15-maxMOFS(8;4,4) confirmed, non-extendable over all 116963796250 candidates")

    # ---- fail-closed mutation tests ----
    print("mutation tests ...")
    m1 = [s.copy() for s in squares]; m1[0][0,0] ^= 1; m1[0][0,1] ^= 1
    if check(m1, False) is None: print("[VERIFY FAIL] mutation 1 accepted"); sys.exit(1)
    m2 = [s.copy() for s in squares[:14]]
    e = check(m2, False)
    if e is None: print("[VERIFY FAIL] mutation 2 (14 squares) accepted"); sys.exit(1)
    print(f"   mutation 2 rejected: {e}")
    print("[VERIFY PASS]")
    sys.exit(0)

main()
