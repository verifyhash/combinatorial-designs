#!/usr/bin/env python3
"""Exact verification of a PTE_11 solution of degree 4 and size 55.

Checks, in exact integer / rational arithmetic:
  (1) A and B are multisets of 55 integer vectors in Z^11 lying on the binary
      sphere S_5^10 = {x in {0,1}^11 : sum x_i^2 = 5};
  (2) A and B are disjoint as multisets;
  (3) sum_{i=1..55} prod_{j=1..11} a_ij^{k_j} = sum_{i=1..55} prod_{j=1..11} b_ij^{k_j}
      for EVERY exponent vector (k_1,...,k_11) of nonnegative integers with
      1 <= k_1 + ... + k_11 <= 4   (i.e. [A] =^{55}_{4} [B]);
  (4) properness: rank_Q A = rank_Q B = 11;
  (5) tightness / minimality: rank_Q [N_A N_B] = 55 = dim_Q P_2(S_5^10) = C(11,2),
      where N_A, N_B have rows indexed by a basis of the degree-<=2 polynomials
      on S_5^10 (the C(11,2) products x_p x_q, p<q, which form a basis since
      2 <= 5 <= 11-2).  Hence n = rank[N_A N_B] = dim_Q P_2(Omega): the solution
      attains the combinatorial PTE lower bound n >= dim_Q P_2(Omega).

Prints [VERIFY PASS] and exits 0 only if every check holds.
Zero dependencies beyond the Python standard library.
"""
import sys, os, itertools
from fractions import Fraction

R = 11
DEG = 4
N = 55
K = 5

def load(path):
    A, B, cur = [], [], None
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            if line == 'A':
                cur = A; continue
            if line == 'B':
                cur = B; continue
            v = [int(t) for t in line.split()]
            if cur is None:
                raise ValueError('vector before A/B marker')
            cur.append(tuple(v))
    return A, B

def rank_q(rows, ncols):
    """Exact rank over Q of a list of rows (length ncols) of integers."""
    M = [[Fraction(x) for x in row] for row in rows]
    nr = len(M)
    rk = 0
    for c in range(ncols):
        piv = None
        for i in range(rk, nr):
            if M[i][c] != 0:
                piv = i; break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][c]
        M[rk] = [x / pv for x in M[rk]]
        for i in range(nr):
            if i != rk and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        rk += 1
        if rk == nr:
            break
    return rk

def exps(nvars, maxdeg):
    """All exponent vectors with 1 <= total degree <= maxdeg."""
    for d in range(1, maxdeg + 1):
        # compositions of d into nvars nonnegative parts
        for cut in itertools.combinations(range(d + nvars - 1), nvars - 1):
            prev = -1; e = []
            for c in cut:
                e.append(c - prev - 1); prev = c
            e.append(d + nvars - 2 - prev)
            yield tuple(e)

def check(A, B, verbose=True):
    msgs = []
    def fail(m):
        msgs.append(m); return False
    if len(A) != N or len(B) != N:
        return fail('size != %d' % N), msgs
    for name, X in (('A', A), ('B', B)):
        for v in X:
            if len(v) != R:
                return fail('%s: wrong dimension' % name), msgs
            if any(c not in (0, 1) for c in v):
                return fail('%s: not a 0/1 vector' % name), msgs
            if sum(c * c for c in v) != K:
                return fail('%s: not on binary sphere S_%d^%d' % (name, K, R - 1)), msgs
    # (2) disjoint as multisets
    from collections import Counter
    ca, cb = Counter(A), Counter(B)
    if set(ca) & set(cb):
        return fail('A and B are not disjoint'), msgs
    # (3) all mixed moments up to degree 4
    nm = 0
    for e in exps(R, DEG):
        sa = 0
        for v in A:
            p = 1
            for j in range(R):
                if e[j]:
                    p *= v[j] ** e[j]
            sa += p
        sb = 0
        for v in B:
            p = 1
            for j in range(R):
                if e[j]:
                    p *= v[j] ** e[j]
            sb += p
        if sa != sb:
            return fail('moment mismatch at exponent %s: %d != %d' % (e, sa, sb)), msgs
        nm += 1
    msgs.append('all %d mixed moments of degree 1..%d agree' % (nm, DEG))
    # (4) properness
    ra = rank_q([list(v) for v in A], R)
    rb = rank_q([list(v) for v in B], R)
    if ra != R or rb != R:
        return fail('not proper: rank A=%d rank B=%d (need %d)' % (ra, rb, R)), msgs
    msgs.append('proper: rank_Q A = rank_Q B = %d' % R)
    # (5) tightness
    pairs = [(p, q) for p in range(R) for q in range(p + 1, R)]
    dimP2 = len(pairs)
    rows = []
    for (p, q) in pairs:
        rows.append([v[p] * v[q] for v in A] + [v[p] * v[q] for v in B])
    rk = rank_q(rows, 2 * N)
    if dimP2 != N:
        return fail('dim P_2 = %d != n = %d' % (dimP2, N)), msgs
    if rk != dimP2:
        return fail('rank[N_A N_B] = %d != dim P_2 = %d' % (rk, dimP2)), msgs
    msgs.append('tight: n = rank[N_A N_B] = dim_Q P_2(S_%d^%d) = C(%d,2) = %d'
                % (K, R - 1, R, dimP2))
    return True, msgs

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, 'sequences', 'pte_11_degree4_size55.txt')
    A, B = load(path)
    ok, msgs = check(A, B)
    for m in msgs:
        print('  ' + m)
    if not ok:
        print('[VERIFY FAIL]')
        sys.exit(1)

    # ---- fail-closed mutation tests: each perturbation MUST be rejected ----
    mut = 0
    # M1: flip two coordinates of one vector of A (stays on the sphere)
    Am = list(A)
    v = list(Am[0]); i0 = v.index(1); i1 = v.index(0)
    v[i0], v[i1] = 0, 1
    Am[0] = tuple(v)
    o, _ = check(Am, B)
    if o:
        print('[VERIFY FAIL] mutation M1 accepted'); sys.exit(1)
    mut += 1
    # M2: swap one vector between A and B (breaks disjointness/moments)
    Am = list(A); Bm = list(B); Am[3] = Bm[3]
    o, _ = check(Am, Bm)
    if o:
        print('[VERIFY FAIL] mutation M2 accepted'); sys.exit(1)
    mut += 1
    # M3: duplicate a vector of A in place of another (breaks moments and rank)
    Am = list(A); Am[7] = Am[8]
    o, _ = check(Am, B)
    if o:
        print('[VERIFY FAIL] mutation M3 accepted'); sys.exit(1)
    mut += 1
    # M4: drop one vector from each side (breaks size 55)
    o, _ = check(list(A)[:-1], list(B)[:-1])
    if o:
        print('[VERIFY FAIL] mutation M4 accepted'); sys.exit(1)
    mut += 1
    print('  %d fail-closed mutation tests rejected as required' % mut)
    print('[VERIFY PASS]')
    sys.exit(0)

if __name__ == '__main__':
    main()
