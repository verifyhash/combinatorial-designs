#!/usr/bin/env python3
"""Exact verification of a completely quasi-uniform nested Steiner quadruple system of order 22.

Point set V = Z_11 x {0,1}, encoded as integers 0..21 with p = i + 11*e.
The file designs/nsqs_22_base_nested_blocks.txt holds 35 base nested blocks
"a b c d" meaning the nested block {a,b | c,d}.  The full design is the union of
the 11 translates under sigma:(i,e) -> (i+1 mod 11, e).
"""
import sys, os
from itertools import combinations

V = 22
M = 11

def shift(p):
    return (p + 1) % M + M * (p // M)

def load(path):
    base = []
    with open(path) as f:
        for ln in f:
            ln = ln.split('#')[0].strip()
            if not ln:
                continue
            t = [int(x) for x in ln.split()]
            assert len(t) == 4, "each base nested block needs exactly 4 points"
            base.append(tuple(t))
    return base

def expand(base):
    blocks = []
    for b in base:
        cur = list(b)
        for _ in range(M):
            blocks.append(tuple(cur))
            cur = [shift(x) for x in cur]
    return blocks

def check(base, verbose=True):
    errs = []
    if len(base) != 35:
        errs.append("expected 35 base nested blocks, got %d" % len(base))
        return errs
    for b in base:
        if len(set(b)) != 4 or any(x < 0 or x >= V for x in b):
            errs.append("bad base block %s" % (b,))
    if errs:
        return errs
    blocks = expand(base)
    if len(blocks) != 385:
        errs.append("expected 385 blocks, got %d" % len(blocks))
    # distinct quadruples
    quads = set(frozenset(b) for b in blocks)
    if len(quads) != 385:
        errs.append("blocks are not distinct as 4-sets (%d distinct)" % len(quads))
    # SQS: every 3-subset in exactly one block
    cnt = {}
    for b in blocks:
        for t in combinations(sorted(b), 3):
            cnt[t] = cnt.get(t, 0) + 1
    allt = list(combinations(range(V), 3))
    if len(allt) != 1540:
        errs.append("triple count sanity failure")
    bad = [t for t in allt if cnt.get(t, 0) != 1]
    if bad:
        errs.append("%d triples not covered exactly once (e.g. %s cov=%d)"
                    % (len(bad), bad[0], cnt.get(bad[0], 0)))
    # nested pair multiplicities
    mult = {}
    for p in combinations(range(V), 2):
        mult[p] = 0
    for b in blocks:
        for pr in (tuple(sorted(b[0:2])), tuple(sorted(b[2:4]))):
            if pr not in mult:
                errs.append("nested pair %s invalid" % (pr,))
                return errs
            mult[pr] += 1
    tot = sum(mult.values())
    if tot != 770:
        errs.append("total nested-pair incidences %d != 770" % tot)
    vals = sorted(set(mult.values()))
    if not set(mult.values()) <= {3, 4}:
        errs.append("nested-pair multiplicities not all in {3,4}: %s" % vals)
    n4 = sum(1 for v in mult.values() if v == 4)
    n3 = sum(1 for v in mult.values() if v == 3)
    if n3 != 154 or n4 != 77:
        errs.append("multiplicity profile (3:%d, 4:%d) != (154, 77)" % (n3, n4))
    if min(mult.values()) < 1:
        errs.append("some pair never appears as a nested pair")
    if len(set(mult.values())) < 2:
        errs.append("system is uniform, not quasi-uniform")
    if verbose and not errs:
        print("  blocks            : %d (35 Z_11-orbits)" % len(blocks))
        print("  triples covered   : 1540 / 1540, each exactly once")
        print("  nested pairs      : 231 / 231 present; multiplicities in {3,4}")
        print("  profile           : 154 pairs x3 + 77 pairs x4 = 770")
    return errs

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "designs", "nsqs_22_base_nested_blocks.txt")
    base = load(path)
    print("Completely quasi-uniform nested SQS(22)")
    errs = check(base)
    if errs:
        for e in errs:
            print("  FAIL:", e)
        print("[VERIFY FAIL]")
        sys.exit(1)

    # ---- fail-closed mutation tests: each must be rejected ----
    muts = []
    m1 = [(b[2], b[3], b[0], b[1]) for b in base]          # swap the two halves -> must PASS
    muts.append(("global re-pairing (a,c|b,d)", [(b[0], b[2], b[1], b[3]) for b in base]))
    muts.append(("global re-pairing (a,d|b,c)", [(b[0], b[3], b[1], b[2]) for b in base]))
    m3 = list(base); m3[3] = (m3[3][0], m3[3][1], m3[3][2], (m3[3][3] + 1) % 22)
    muts.append(("perturbed point in block 3", m3))
    muts.append(("dropped a base block", list(base)[:-1]))
    muts.append(("duplicated a base block", list(base) + [base[0]]))
    for name, mb in muts:
        if not check(mb, verbose=False):
            print("  FAIL: mutation '%s' was accepted" % name)
            print("[VERIFY FAIL]")
            sys.exit(1)
    if check(m1, verbose=False):
        print("  FAIL: half-swap invariance wrongly rejected")
        print("[VERIFY FAIL]")
        sys.exit(1)
    print("  mutation tests    : 5/5 rejected, 1/1 invariance accepted")
    print("[VERIFY PASS]")
    sys.exit(0)

main()
