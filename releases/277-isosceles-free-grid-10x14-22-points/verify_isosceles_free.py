#!/usr/bin/env python3
"""Exhaustive verifier: 22 points in the 10 x 14 grid with no isosceles triangle.

A triple of distinct chosen points is rejected if it is non-collinear and two of its
three squared side lengths are equal. Every triple of chosen points is checked.
Also runs fail-closed mutation tests. Prints [VERIFY PASS] on success.
"""
import itertools, os, sys

N, K, CLAIM = 10, 14, 22
HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "sets", "grid_10x14_22.txt")


def load(path):
    lines = [l.strip() for l in open(path) if l.strip()]
    n, k = map(int, lines[0].split())
    rows = lines[1:]
    return n, k, rows


def check(n, k, rows, claim):
    if (n, k) != (N, K) or len(rows) != n:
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
    n, k, rows = load(FILE)
    err = check(n, k, rows, CLAIM)
    if err:
        print("[VERIFY FAIL]", err)
        sys.exit(1)
    print("points:", sum(r.count("1") for r in rows), "in", n, "x", k, "- no isosceles triple")
    # fail-closed mutations
    # 1) a grid containing (0,0),(2,0),(1,1) must be rejected
    bad = ["0" * K for _ in range(N)]
    bad = [list(r) for r in bad]
    for (i, j) in [(0, 0), (2, 0), (1, 1)]:
        bad[i][j] = "1"
    bad = ["".join(r) for r in bad]
    assert check(N, K, bad, 3) and "isosceles" in check(N, K, bad, 3)
    # 2) adding any further point to the witness either creates an isosceles triangle or is checked
    added = 0
    for i in range(n):
        for j in range(k):
            if rows[i][j] == "0":
                m = [list(r) for r in rows]
                m[i][j] = "1"
                m = ["".join(r) for r in m]
                if check(n, k, m, CLAIM + 1) is None:
                    added += 1
    print("single-point extensions that stay isosceles-free:", added)
    # 3) wrong dimensions / wrong count rejected
    assert check(n + 1, k, rows, CLAIM) is not None
    assert check(n, k, rows[:-1], CLAIM) is not None
    assert check(n, k, rows, CLAIM + 1) is not None
    drop = [list(r) for r in rows]
    for i in range(n):
        if "1" in drop[i]:
            drop[i][drop[i].index("1")] = "0"
            break
    assert check(n, k, ["".join(r) for r in drop], CLAIM) is not None
    print("fail-closed mutation tests: rejected as expected")
    print("[VERIFY PASS]")


if __name__ == "__main__":
    main()
