#!/usr/bin/env python3
"""Zero-dependency verifier: a 34-point subset of the 19 x 19 grid with no three
points forming an isosceles triangle of nonzero area (OEIS A271907 convention:
collinear triples are allowed). Exhaustive check of all ordered apex/pair triples,
plus fail-closed mutation tests."""
import os, sys

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sets")
CASES = [(19, 34, os.path.join(D, "isosceles_free_19x19_34.txt"))]


def load(path):
    rows = [l.strip() for l in open(path) if l.strip()]
    pts = []
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch == "X":
                pts.append((r, c))
            elif ch != ".":
                raise ValueError("bad character")
    return len(rows), [len(x) for x in rows], pts


def violation(pts):
    """Return an offending triple (apex, b, c) or None. Exhaustive O(m^3)."""
    m = len(pts)
    for a in pts:
        for i in range(m):
            b = pts[i]
            if b == a:
                continue
            for j in range(i + 1, m):
                c = pts[j]
                if c == a:
                    continue
                db = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2
                dc = (c[0] - a[0]) ** 2 + (c[1] - a[1]) ** 2
                det = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
                if db == dc and det != 0:
                    return (a, b, c)
    return None


def check(n_rows, widths, pts, n, k):
    if n_rows != n or any(w != n for w in widths):
        return False
    if len(set(pts)) != len(pts) or len(pts) < k:
        return False
    if any(not (0 <= r < n and 0 <= c < n) for r, c in pts):
        return False
    return violation(pts) is None


def run(N, K, PATH):
    n_rows, widths, pts = load(PATH)
    ok = check(n_rows, widths, pts, N, K)
    print(f"grid {n_rows}x{widths[0] if widths else 0}, points {len(pts)}, isosceles-free: {ok}")
    if not ok:
        print("[VERIFY FAIL]"); sys.exit(1)
    # Fail-closed mutation tests.
    # 1) insert an apex equidistant from two chosen points (non-collinear) -> must be rejected
    S = set(pts); rejected = 0; tried = 0
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            b, c = pts[i], pts[j]
            for r in range(N):
                for q in range(N):
                    a = (r, q)
                    if a in S:
                        continue
                    if (b[0]-r)**2 + (b[1]-q)**2 == (c[0]-r)**2 + (c[1]-q)**2 and \
                       (b[0]-r)*(c[1]-q) - (b[1]-q)*(c[0]-r) != 0:
                        tried += 1
                        if not check(n_rows, widths, pts + [a], N, K):
                            rejected += 1
                        break
                else:
                    continue
                break
    assert tried > 0 and rejected == tried, "mutation test (equidistant apex) failed"
    # 3) wrong n / wrong k / removed point must be rejected
    assert not check(n_rows, widths, pts, N + 1, K), "wrong n accepted"
    assert not check(n_rows, widths, pts, N, K + 1), "wrong k accepted"
    assert not check(n_rows, widths, pts[1:], N, K), "removed point accepted"
    assert not check(n_rows, widths, pts + [pts[0]], N, K), "duplicate accepted"
    # 4) a planted known isosceles triple must be detected
    assert violation([(0, 0), (0, 2), (2, 1)]) is not None, "detector broken"
    assert violation([(0, 0), (0, 1), (0, 2)]) is None, "collinear triple wrongly rejected"
    print(f"mutation tests: {rejected}/{tried} equidistant-apex insertions rejected; wrong n/k rejected")


def main():
    for N, K, PATH in CASES:
        run(N, K, PATH)
    print("[VERIFY PASS]")


if __name__ == "__main__":
    main()
