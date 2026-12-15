#!/usr/bin/env python3
"""Exhaustive verifier: 22-point subsets of the 5 x 19, 9 x 15 and 11 x 13 grids
with no three points forming an isosceles triangle of nonzero area.

Every triple of chosen points is checked: it is rejected if it is non-collinear and two of its
three squared side lengths are equal. Fail-closed mutation tests follow. Prints [VERIFY PASS].
"""
import itertools, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CLAIMS = [(5, 19), (9, 15), (11, 13)]
CLAIM = 22


def load(path):
    lines = [l.strip() for l in open(path) if l.strip()]
    n, k = map(int, lines[0].split())
    return n, k, lines[1:]


def check(n, k, rows, en, ek, claim):
    if (n, k) != (en, ek) or len(rows) != n:
        return "wrong dimensions"
    for r in rows:
        if len(r) != k or set(r) - {"0", "1"}:
            return "bad row"
    pts = [(i, j) for i in range(n) for j in range(k) if rows[i][j] == "1"]
    if len(pts) < claim:
        return "count %d < %d" % (len(pts), claim)
    for a, b, c in itertools.combinations(pts, 3):
        if (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) == 0:
            continue
        ab = (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
        bc = (b[0] - c[0]) ** 2 + (b[1] - c[1]) ** 2
        ca = (c[0] - a[0]) ** 2 + (c[1] - a[1]) ** 2
        if ab == bc or bc == ca or ca == ab:
            return "isosceles triangle %s %s %s" % (a, b, c)
    return None


def main():
    ok = True
    for en, ek in CLAIMS:
        n, k, rows = load(os.path.join(HERE, "sets", "grid_%dx%d_22.txt" % (en, ek)))
        err = check(n, k, rows, en, ek, CLAIM)
        print("T(%d,%d) >= %d: %s" % (en, ek, CLAIM, "ok" if err is None else "FAIL " + err))
        ok &= err is None
        # mutation 1: the isosceles triple (0,0),(0,2),(1,1) must be rejected
        m = [list("0" * k) for _ in range(n)]
        for (i, j) in [(0, 0), (0, 2), (1, 1)]:
            m[i][j] = "1"
        if check(n, k, ["".join(r) for r in m], en, ek, 3) is None:
            print("mutation (0,0),(0,2),(1,1) not rejected"); ok = False
        # mutation 2: wrong dimensions / too few points
        if check(n, k, rows, en + 1, ek, CLAIM) is None:
            print("wrong dims not rejected"); ok = False
        if check(n, k, rows, en, ek, CLAIM + 1) is None:
            print("count not rejected"); ok = False
        # mutation 3 (informational): report whether one added point keeps the set valid
        bad = 0
        for i in range(n):
            for j in range(k):
                if rows[i][j] == "0":
                    r2 = list(rows); r2[i] = r2[i][:j] + "1" + r2[i][j + 1:]
                    if check(n, k, r2, en, ek, CLAIM + 1) is not None:
                        bad += 1
        if bad != n * k - CLAIM:
            print("T(%d,%d): witness extends to 23 points" % (en, ek))
    print("[VERIFY PASS]" if ok else "[VERIFY FAIL]")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
