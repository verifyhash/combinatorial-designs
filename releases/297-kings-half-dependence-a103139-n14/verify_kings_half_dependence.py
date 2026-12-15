#!/usr/bin/env python3
"""Exact maximum half-dependent sets of kings on n x n boards (OEIS A103139).

usage: python3 verify_kings_half_dependence.py [n ...]      (default: 14)

Part 1 checks each explicit set in sets/ (lower bound) and that damaged copies are rejected.
Part 2 computes the exact maximum over ALL placements (upper bound), cell by cell in reading order.
A state is the occupancy of the last 2n+2 cells. One number per state is held: the largest count of
kings reaching it, with every cell whose neighbourhood is complete already checked. The numbers are
stored in binary as bit planes, cut into chunks of 2^20 states; each plane of a chunk is one Python
integer. Two processes each hold half of the states.
Removing kings never breaks the rule, so a state whose count is below that of the empty state
cannot lead to a better total and is dropped; counts are kept relative to the empty state.
Part 2 is first run for n = 1..11 and must reproduce the published terms.
Python standard library only.
"""
import multiprocessing, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
KNOWN = [1, 2, 6, 9, 15, 22, 28, 39, 49, 59, 73]
CLAIM = {14: 117}
START = time.time()


def check_set(n, k, cells):
    if len(cells) != k or len(set(cells)) != k:
        return False
    if any(not (0 <= r < n and 0 <= c < n) for r, c in cells):
        return False
    s = set(cells)
    for r, c in cells:
        nb = [(r + a, c + b) for a in (-1, 0, 1) for b in (-1, 0, 1)
              if (a or b) and 0 <= r + a < n and 0 <= c + b < n]
        occ = sum(x in s for x in nb)
        if occ > len(nb) - occ:
            return False
    return True


def load(n, k):
    rows = open(os.path.join(HERE, "sets", f"n{n}_k{k}.txt")).read().split()
    if len(rows) != n or any(len(r) != n or set(r) - set("K.") for r in rows):
        raise ValueError("bad board file")
    return [(i, j) for i in range(n) for j in range(n) if rows[i][j] == "K"]


def mutations(n, k, cells):
    s = set(cells)
    empty = [(i, j) for i in range(n) for j in range(n) if (i, j) not in s]
    bad = [cells[:-1], cells[:-1] + [cells[0]], cells[:-1] + [(n, 0)], cells[:-1] + [(-1, 0)]]
    bad += [cells + [e] for e in empty]                         # count no longer equals k
    if any(check_set(n, k, b) for b in bad):
        return False
    # adding any king, with the count adjusted, must break the rule (the set is maximum)
    return not any(check_set(n, k + 1, cells + [e]) for e in empty)


LOW = 20                                                        # index bits held inside one integer


def worker(n, me, conn, out):
    """Process the states whose highest index bit equals me; the partner process holds the others."""
    M = 2 * n + 2
    L = min(LOW, M - 3)
    H = M - 1 - L                                               # chunk index bits inside this process
    P = (2 * n + 4).bit_length()                                # relative counts are at most 2n+4
    top = me << H
    board = lambda r, c: 0 <= r < n and 0 <= c < n
    ZERO = [0] * P

    def rule(r, c, new):
        """(bit of cell, bits of its other neighbours, limit, uses oldest cell, uses new cell)"""
        if not board(r, c):
            return None
        nbs, old, isnew, deg = 0, 0, 0, 0
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                if (a or b) and board(r + a, c + b):
                    deg += 1
                    idx = (r + a) * n + c + b
                    if idx == new:
                        isnew = 1
                    elif idx == new - M:
                        old = 1
                    else:
                        assert new - M < idx < new
                        nbs |= 1 << (idx % M)
        return 1 << ((r * n + c) % M), nbs, deg // 2, old, isnew

    def low_mask(p, cen, nbs, t):
        """low index patterns with bit p = 0 that have cen empty or at most t bits of nbs set"""
        memo = {}

        def build(q, t, free):
            if (q, t, free) in memo:
                return memo[q, t, free]
            if q == 0:
                v = 1 if free or t >= 0 else 0
            else:
                w, bit = 1 << (q - 1), 1 << (q - 1)
                if q - 1 == p:
                    v = build(q - 1, t, free)
                elif not free and bit == cen:
                    v = build(q - 1, t, True) | (build(q - 1, t, False) << w)
                elif not free and bit & nbs:
                    v = build(q - 1, t, False) | (build(q - 1, t - 1, False) << w)
                else:
                    v = build(q - 1, t, free)
                    v |= v << w
            memo[q, t, free] = v
            return v
        return build(L, t, False)

    def best_of(A, ma, B, mb):
        """planewise maximum of A restricted to ma and B restricted to mb"""
        A = [x & ma for x in A]
        B = [x & mb for x in B]
        gt = 0                                                  # A > B, from the lowest plane up
        D = [x ^ y for x, y in zip(A, B)]
        for x, d in zip(A, D):
            if d:
                gt ^= d & (gt ^ x)
        return [y ^ (d & gt) if d else y for y, d in zip(B, D)]

    def plus_one(A):
        c = 0
        for x in A:
            c |= x
        A = A[:]
        for t in range(P):
            if not c:
                break
            A[t], c = A[t] ^ c, A[t] & c
        assert not c
        return A

    def minus_one(A):
        c = 0
        for x in A:
            c |= x
        A = A[:]
        for t in range(P):
            if not c:
                break
            A[t], c = A[t] ^ c, c & ~A[t]
        assert not c
        return A

    value = lambda A, bit: sum(((x >> bit) & 1) << t for t, x in enumerate(A))
    C = [ZERO for _ in range(1 << H)]
    if me == 0:
        C[0] = [1] + [0] * (P - 1)                              # value 1 = same count as empty state
    base = 0                                                    # count of the empty state
    low_all = (1 << L) - 1
    for i in range(n + 1):                                      # row n is a virtual empty row
        for j in range(n):
            new = i * n + j
            p = new % M
            rules = [rule(i - 1, j - 1, new)]
            if j == n - 1:
                rules.append(rule(i - 1, j, new))
            rules = [r for r in rules if r]
            pl = p if p < L else -1
            cache = {}

            def ok(h, a, b):
                """low patterns allowed in chunk h (full index), for oldest cell a and new cell b"""
                key = []
                for cen, nbs, lim, old, isn in rules:
                    if cen >> L and not cen >> L & h:
                        continue                                # cell empty: rule holds
                    t = lim - a * old - b * isn - bin(nbs >> L & h).count("1")
                    key.append((cen & low_all, nbs & low_all, t))
                key = tuple(key)
                if key not in cache:
                    m = low_mask(pl, 0, 0, 0)
                    for cen, nbs, t in key:
                        if cen:
                            m &= low_mask(pl, cen, nbs, t)
                        else:
                            m &= low_mask(pl, 0, nbs, t)
                    cache[key] = m
                return cache[key]

            # value that the empty state receives: 2 means that all relative values drop by one
            if p == M - 1:
                if me == 0:
                    e = max(value(C[0], 0), conn.recv())
                    conn.send(e)
                else:
                    conn.send(value(C[0], 0))
                    e = conn.recv()
            elif me == 0:
                e = max(value(C[0], 0), value(C[0], 1 << p) if p < L else value(C[1 << (p - L)], 0))
                conn.send(e)
            else:
                e = conn.recv()
            assert e in (1, 2)
            base += e - 1

            if p < L:
                w = 1 << p
                for h in range(1 << H):
                    X = C[h]
                    if not any(X):
                        continue
                    g = h | top
                    Y = [x >> w for x in X]
                    Z = best_of(X, ok(g, 0, 0), Y, ok(g, 1, 0))
                    if e == 2:
                        Z = minus_one(Z)
                    if i < n:
                        O = best_of(X, ok(g, 0, 1), Y, ok(g, 1, 1))
                        if e == 1:
                            O = plus_one(O)
                        Z = [z | (o << w) for z, o in zip(Z, O)]
                    C[h] = Z
            elif p < M - 1:
                w = 1 << (p - L)
                for h in range(1 << H):
                    if h & w:
                        continue
                    X, Y = C[h], C[h | w]
                    if not any(X) and not any(Y):
                        continue
                    g = h | top
                    Z = best_of(X, ok(g, 0, 0), Y, ok(g, 1, 0))
                    C[h] = minus_one(Z) if e == 2 else Z
                    if i < n:
                        O = best_of(X, ok(g, 0, 1), Y, ok(g, 1, 1))
                        C[h | w] = plus_one(O) if e == 1 else O
                    else:
                        C[h | w] = ZERO
            else:                                               # the two processes exchange chunks
                for h in range(1 << H):
                    if me == 0:
                        conn.send(C[h])
                        X, Y = C[h], conn.recv()
                        Z = best_of(X, ok(h, 0, 0), Y, ok(h, 1, 0))
                        C[h] = minus_one(Z) if e == 2 else Z
                    else:
                        X, Y = conn.recv(), C[h]
                        conn.send(Y)
                        if i < n:
                            O = best_of(X, ok(h, 0, 1), Y, ok(h, 1, 1))
                            C[h] = plus_one(O) if e == 1 else O
                        else:
                            C[h] = ZERO
        if me == 0 and n > 11:
            print(f"  n={n}: row {i + 1}/{n + 1} ({time.time() - START:.0f}s)", flush=True)
    best = 0
    for X in C:
        v, cand = 0, None
        for t in reversed(range(P)):
            c = X[t] if cand is None else cand & X[t]
            if c:
                v |= 1 << t
                cand = c
        best = max(best, v)
    out.send(base + best - 1)


def exact_max(n):
    a, b = multiprocessing.Pipe()
    res, ps = [], []
    for me, c in ((0, a), (1, b)):
        r, s = multiprocessing.Pipe(False)
        q = multiprocessing.Process(target=worker, args=(n, me, c, s))
        q.start()
        s.close()
        res.append(r)
        ps.append(q)
    a.close()
    b.close()
    vals = [r.recv() for r in res]                              # EOFError if a process failed
    for q in ps:
        q.join()
        if q.exitcode != 0:
            sys.exit("[VERIFY FAIL] a process ended abnormally")
    return max(vals)


def main():
    todo = [int(x) for x in sys.argv[1:]] or sorted(CLAIM)
    for n in range(1, 12):
        if exact_max(n) != KNOWN[n - 1]:
            sys.exit(f"[VERIFY FAIL] calibration n={n}")
    print("calibration: a(1..11) reproduced", flush=True)
    for n in todo:
        k, t0 = CLAIM[n], time.time()
        cells = load(n, k)
        if not check_set(n, k, cells):
            sys.exit(f"[VERIFY FAIL] set n={n}")
        if not mutations(n, k, cells):
            sys.exit(f"[VERIFY FAIL] a damaged copy was accepted, n={n}")
        print(f"n={n}: explicit set of {k} kings valid, all damaged copies rejected", flush=True)
        m = exact_max(n)
        if m != k:
            sys.exit(f"[VERIFY FAIL] exact maximum n={n} is {m}, claimed {k}")
        print(f"n={n}: exact maximum over all placements = {m} ({time.time() - t0:.0f}s)", flush=True)
    print("[VERIFY PASS]")


if __name__ == "__main__":
    main()
