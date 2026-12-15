#!/usr/bin/env python3
"""Verifier (standard library only): kings on an n x n torus, each attacking at most four others."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# n, number of kings, does the count equal floor(3 n^2 / 5)?
CLAIMS = [(19, 215, False), (24, 345, True), (26, 405, True), (32, 614, True), (36, 777, True)]


def load(n, k):
    with open(os.path.join(HERE, "sets", "n%d_k%d.txt" % (n, k))) as fh:
        rows = fh.read().split()
    if len(rows) != n or any(len(r) != n or set(r) - set("K.") for r in rows):
        raise ValueError("malformed board")
    return [(i, j) for i in range(n) for j in range(n) if rows[i][j] == "K"]


def check(n, k, cells, tight):
    if n < 3 or len(cells) != k:
        return False
    if any(not (0 <= i < n and 0 <= j < n) for i, j in cells):
        return False
    s = set(cells)
    if len(s) != k:
        return False
    for i, j in cells:
        nb = {((i + a) % n, (j + b) % n) for a in (-1, 0, 1) for b in (-1, 0, 1)} - {(i, j)}
        if len(nb) != 8 or len(nb & s) > 4:
            return False
    return k == 3 * n * n // 5 if tight else k < 3 * n * n // 5


def must(cond, text):
    if not cond:
        print("[VERIFY FAIL] " + text)
        sys.exit(1)


def main():
    for n, k, tight in CLAIMS:
        c = load(n, k)
        must(check(n, k, c, tight), "n=%d k=%d" % (n, k))
        s = set(c)
        full = next(x for x in c if sum(((x[0] + a) % n, (x[1] + b) % n) in s
                    for a in (-1, 0, 1) for b in (-1, 0, 1)) == 5)
        extra = next(((full[0] + a) % n, (full[1] + b) % n) for a in (-1, 0, 1) for b in (-1, 0, 1)
                     if ((full[0] + a) % n, (full[1] + b) % n) not in s)
        # same size, one king moved next to a king that already has four neighbours
        near = {((full[0] + a) % n, (full[1] + b) % n) for a in (-1, 0, 1) for b in (-1, 0, 1)}
        far = next(x for x in c if x not in near)
        bad = [
            (k, [x for x in c if x != far] + [extra]),
            (k + 1, c + [extra]),
            (k, c[:-1] + [c[0]]),
            (k, c[:-1] + [(n, 0)]),
            (k, c[:-1]),
            (k - 1, c),
        ]
        for m, (kk, cc) in enumerate(bad):
            must(not check(n, kk, cc, tight), "damaged copy %d accepted for n=%d" % (m, n))
        must(not check(n, k, c, not tight), "wrong bound status accepted for n=%d" % n)
        # no king can be added to the board
        must(all(not (len(s | {(i, j)}) == k + 1 and all(
            sum(((x + a) % n, (y + b) % n) in s | {(i, j)} for a in (-1, 0, 1) for b in (-1, 0, 1)) <= 5
            for x, y in s | {(i, j)})) for i in range(n) for j in range(n)), "board can be extended, n=%d" % n)
        print("n=%d: %d kings, each attacking at most 4; floor(3n^2/5)=%d; damaged copies rejected"
              % (n, k, 3 * n * n // 5))
    print("[VERIFY PASS]")


if __name__ == "__main__":
    main()
