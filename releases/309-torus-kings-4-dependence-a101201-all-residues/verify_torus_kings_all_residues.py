#!/usr/bin/env python3
"""Verifier (standard library only): kings on n x n tori, each attacking at most four others,
for every n = 1, 3, 4, 7, 8 or 9 (mod 10) with n >= 17. GAP is floor(3n^2/5) - k."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GAP = {7: 1, 9: 1, 1: 0, 3: 0, 4: 0, 8: 0}  # by n mod 10
SINGLE = [(17, 172), (18, 194), (19, 215), (21, 264), (23, 317), (24, 345)]
BASES = [(27, 436), (28, 470), (29, 503), (31, 576), (33, 653), (34, 693)]  # B(n+10t) exists for all t >= 0
P = 10
DIRECT = 8  # boards t = 0..DIRECT are also built and checked cell by cell


def load(n, k):
    with open(os.path.join(HERE, "sets", "n%d_k%d.txt" % (n, k))) as fh:
        return fh.read().split()


def good(rows, n, k):
    """n x n board of K and '.', exactly k kings, k = floor(3n^2/5) - GAP, each king has <= 4 neighbours."""
    if n < 3 or len(rows) != n or any(len(r) != n or set(r) - set("K.") for r in rows):
        return False
    if sum(r.count("K") for r in rows) != k or k != 3 * n * n // 5 - GAP[n % 10]:
        return False
    for i in range(n):
        for j in range(n):
            if rows[i][j] == "K":
                t = sum(rows[(i + a) % n][(j + b) % n] == "K"
                        for a in (-1, 0, 1) for b in (-1, 0, 1)) - 1
                if t > 4:
                    return False
    return True


def src(i, t):
    """Index in the base board of row (or column) i of the board with t inserted blocks."""
    return i % P if i < P * t else i - P * t


def grow(rows, t):
    m = len(rows) + P * t
    ix = [src(i, t) for i in range(m)]
    return ["".join(rows[i][j] for j in ix) for i in ix]


def growable(rows, n, k):
    """The finite conditions used by the proof in README.md."""
    if n < P + 2 or not good(rows, n, k):
        return False
    cols = ["".join(c) for c in zip(*rows)]
    for lines in (rows, cols):
        if lines[0] != lines[P] or lines[1] != lines[P + 1]:
            return False
        if sum(x.count("K") for x in lines[:P]) != 6 * n:
            return False
    return sum(r[:P].count("K") for r in rows[:P]) == 60


def flip(rows, i, j):
    r = rows[i]
    c = "." if r[j] == "K" else "K"
    return rows[:i] + [r[:j] + c + r[j + 1:]] + rows[i + 1:]


def must(cond, text):
    if not cond:
        print("[VERIFY FAIL] " + text)
        sys.exit(1)


def mutations(rows, n, k, test):
    """Every single-cell change, every move of one king to a crowded place, wrong counts, bad shapes."""
    for i in range(n):
        for j in range(n):
            must(not test(flip(rows, i, j), n, k), "accepted a flipped cell")
    i, j = next((i, j) for i in range(n) for j in range(n) if rows[i][j] == "K" and
                sum(rows[(i + a) % n][(j + b) % n] == "K" for a in (-1, 0, 1) for b in (-1, 0, 1)) == 5)
    near = [((i + a) % n, (j + b) % n) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    e = next(c for c in near if rows[c[0]][c[1]] == ".")
    f = next((a, b) for a in range(n) for b in range(n) if rows[a][b] == "K" and (a, b) not in near)
    moved = flip(flip(rows, *e), *f)
    must(sum(r.count("K") for r in moved) == k and not test(moved, n, k), "accepted a moved king")
    must(not test(rows, n, k + 1) and not test(rows, n, k - 1), "accepted a wrong count")
    must(not test(rows[:-1], n, k), "accepted a missing row")
    must(not test([rows[0][:-1] + "x"] + rows[1:], n, k), "accepted a bad symbol")


def main():
    for n, k in SINGLE:
        rows = load(n, k)
        must(good(rows, n, k), "n=%d" % n)
        mutations(rows, n, k, good)
        print("n=%d k=%d ok" % (n, k))
    for n, k in BASES:
        rows = load(n, k)
        must(growable(rows, n, k), "base n=%d" % n)
        mutations(rows, n, k, growable)
        # a valid board whose strip is out of place must be refused
        s = next(s for s in range(1, n) if any(rows[s + q - n if s + q >= n else s + q] !=
                 rows[(s + q + P) % n] for q in (0, 1)))
        shifted = rows[s:] + rows[:s]
        must(good(shifted, n, k) and not growable(shifted, n, k), "accepted a misplaced strip")
        # the 3-window argument, on indices: windows of the grown board are windows of the base
        for t in range(1, DIRECT + 1):
            m = n + P * t
            for i in range(m):
                w = [src((i + d) % m, t) for d in (-1, 0, 1)]
                a = w[0]
                for d in (1, 2):
                    x, y = w[d], (a + d) % n
                    must(x == y or (x, y) in ((0, P), (1, P + 1)), "window %d of t=%d" % (i, t))
        for t in range(DIRECT + 1):
            m = n + P * t
            kk = k + 12 * n * t + 60 * t * t
            must(good(grow(rows, t), m, kk), "n=%d" % m)
        print("n=%d+10t: base conditions ok, boards t=0..%d checked directly" % (n, DIRECT))
    print("[VERIFY PASS]")


if __name__ == "__main__":
    main()
