#!/usr/bin/env python3
"""Verifier: a(n) >= ceil(n^2/2)+1 (n odd) and n^2/2+2 (n even) for every n >= 17 (OEIS A181018).

Standard library only.  Checks the boards in sets/, the repeatable bands that carry the proof for all n >= 23,
independently rebuilds every size up to 150, and checks that damaged data are rejected.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SMALL = range(17, 23)      # explicit boards
BASES = range(23, 31)      # boards with repeatable bands, one for each residue modulo 8
TOP = 150

def target(n):
    return (n * n + 1) // 2 + 1 if n % 2 else n * n // 2 + 2

def check(rows, n, k):
    """True iff rows is an n x n 0/1 matrix with exactly k ones and no 111 in any of the 4 directions."""
    if len(rows) != n or any(len(r) != n for r in rows):
        return False
    if any(c not in "01" for r in rows for c in r):
        return False
    if sum(r.count("1") for r in rows) != k:
        return False
    for i in range(n):
        for j in range(n):
            for di, dj in ((0, 1), (1, 0), (1, 1), (1, -1)):
                u, v = i + 2 * di, j + 2 * dj
                if u < n and 0 <= v < n and rows[i][j] == rows[i + di][j + dj] == rows[u][v] == "1":
                    return False
    return True

def band_ok(rows, n, r, p, c, q):
    """Rows r,r+1 equal rows r+p,r+p+1; columns c,c+1 equal columns c+q,c+q+1; the p rows hold p*n/2 ones,
    the q columns q*n/2 ones, and the p x q block where they cross p*q/2 ones; p and q divide 8."""
    if 8 % p or 8 % q or r < 0 or c < 0 or r + p + 1 >= n or c + q + 1 >= n:
        return False
    if rows[r] != rows[r + p] or rows[r + 1] != rows[r + p + 1]:
        return False
    if any(x[c] != x[c + q] or x[c + 1] != x[c + q + 1] for x in rows):
        return False
    if 2 * sum(x.count("1") for x in rows[r:r + p]) != p * n:
        return False
    if 2 * sum(x[c:c + q].count("1") for x in rows) != q * n:
        return False
    return 2 * sum(x[c:c + q].count("1") for x in rows[r:r + p]) == p * q

def grow(rows, r, p, c, q, t):
    """Insert 8t rows and 8t columns by repeating the bands."""
    tall = rows[:r + p] + rows[r:r + p] * (8 * t // p) + rows[r + p:]
    return [x[:c + q] + x[c:c + q] * (8 * t // q) + x[c + q:] for x in tall]

def put(rows, i, j, ch):
    out = list(rows)
    out[i] = out[i][:j] + ch + out[i][j + 1:]
    return out

def mutations(rows, n, k):
    """Every damaged copy must be rejected.  Returns the number of copies tried."""
    t = 0
    for di, dj in ((0, 1), (1, 0), (1, 1), (1, -1)):
        for i in range(n):
            for j in range(n):
                if i + 2 * di < n and 0 <= j + 2 * dj < n:
                    m = rows
                    for s in range(3):
                        m = put(m, i + s * di, j + s * dj, "1")
                    assert not check(m, n, sum(x.count("1") for x in m)), "completed line accepted"
                    t += 1
    for i in range(n):
        for j in range(n):
            if rows[i][j] == "1":
                assert not check(put(rows, i, j, "0"), n, k), "missing 1 accepted"
                t += 1
    assert not check(put(rows, 0, 0, "2"), n, k)
    assert not check([rows[0][:-1]] + rows[1:], n, k)
    assert not check(rows[:-1], n, k)
    assert not check(rows, n, k + 1)
    return t + 4

def load(n):
    with open(os.path.join(HERE, "sets", "n%d_k%d.txt" % (n, target(n)))) as f:
        return f.read().split()

def main():
    tried = 0
    for n in list(SMALL) + list(BASES):
        b = load(n)
        assert check(b, n, target(n)), "bad board n=%d" % n
        tried += mutations(b, n, target(n))
    print("boards n=17..30 valid; %d damaged copies rejected" % tried)
    bands = {}
    with open(os.path.join(HERE, "sets", "bands.txt")) as f:
        for line in f:
            if line.strip() and line[0] != "#":
                n, r, p, c, q = map(int, line.split())
                bands[n] = (r, p, c, q)
    assert sorted(bands) == list(BASES) and {n % 8 for n in BASES} == set(range(8))
    broken = 0
    for n in BASES:
        b, (r, p, c, q) = load(n), bands[n]
        assert band_ok(b, n, r, p, c, q), "bad bands n=%d" % n
        # Changing any one cell of the repeated rows or of the repeated columns must be noticed.
        for i in range(n):
            for j in range(n):
                if i in (r, r + 1, r + p, r + p + 1) or j in (c, c + 1, c + q, c + q + 1):
                    m = put(b, i, j, "0" if b[i][j] == "1" else "1")
                    assert not band_ok(m, n, r, p, c, q), "broken band accepted"
                    broken += 1
        print("n=%d: rows %d..%d and columns %d..%d repeatable" % (n, r, r + p - 1, c, c + q - 1))
    print("%d broken bands rejected" % broken)
    for n in range(23, TOP + 1):
        base = 23 + (n - 23) % 8
        assert check(grow(load(base), *bands[base], (n - base) // 8), n, target(n)), "bad grown board n=%d" % n
    print("grown boards n=23..%d checked cell by cell" % TOP)
    for n in range(17, 100001):
        old = max((n * n + 1) // 2, ((2 * n + 2) // 3) ** 2, 0 if n % 3 else (2 * n // 3) * (2 * n // 3 + 1))
        assert target(n) > old
    print("[VERIFY PASS] a(n) >= ceil(n^2/2)+1 for odd n >= 17 and a(n) >= n^2/2+2 for even n >= 18")

if __name__ == "__main__":
    try:
        main()
    except (AssertionError, OSError, ValueError, KeyError) as e:
        print("[VERIFY FAIL]", e)
        sys.exit(1)
