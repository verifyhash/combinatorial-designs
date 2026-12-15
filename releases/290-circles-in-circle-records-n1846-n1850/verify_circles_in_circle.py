#!/usr/bin/env python3
"""Exact verifier for equal-circle packings in the unit circle.

Every coordinate and radius is a decimal string with at most 12 decimals and
is converted to an integer multiple of 10^-12. All tests are exact integer
comparisons (no floating point):
  * exactly n centres,
  * |c_i|^2 <= (1 - r)^2            (circle i lies inside the unit circle),
  * |c_i - c_j|^2 >= (2 r)^2        (circles i, j do not overlap),
  * r - prior_radius > 10^-12       (strictly beyond the 12-digit rounding
                                     of the prior table value).
Pairs are enumerated through a grid of cell width 2r: two centres closer than
2r necessarily lie in the same or in adjacent cells, so no pair is missed.
Prints [VERIFY PASS] and exits 0 only if every cell passes and every
mutation test is rejected.
"""
import json
import os
import sys

S = 10 ** 12
HERE = os.path.dirname(os.path.abspath(__file__))


def dec(s):
    s = s.strip()
    neg = s.startswith("-")
    if s[:1] in "+-":
        s = s[1:]
    a, _, b = s.partition(".")
    if not (a + b).isdigit() or len(b) > 12:
        raise ValueError("bad decimal " + s)
    v = int(a or "0") * S + int((b + "0" * 12)[:12])
    return -v if neg else v


def load(path):
    pts = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            x, y = line.split()
            pts.append((dec(x), dec(y)))
    return pts


def check(n, pts, r, prior):
    """Return None if valid, else a reason string."""
    if len(pts) != n:
        return "wrong number of circles"
    if r <= 0 or r - prior <= 1:
        return "radius does not strictly beat prior value"
    lim = (S - r) ** 2
    for x, y in pts:
        if x * x + y * y > lim:
            return "circle leaves container"
    c = 2 * r
    need = c * c
    grid = {}
    for i, (x, y) in enumerate(pts):
        grid.setdefault((x // c, y // c), []).append(i)
    for (gx, gy), cell in grid.items():
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                other = grid.get((gx + dx, gy + dy))
                if not other:
                    continue
                for i in cell:
                    xi, yi = pts[i]
                    for j in other:
                        if j <= i:
                            continue
                        xj, yj = pts[j]
                        if (xi - xj) ** 2 + (yi - yj) ** 2 < need:
                            return "circles overlap"
    return None


def mutations(n, pts, r, prior):
    """Each mutated instance must be rejected."""
    bad = []
    bad.append(("inflated radius", n, pts, r + 10 ** 6, prior))
    p = list(pts)
    p[0] = (p[1][0] + r, p[1][1])
    bad.append(("overlapping pair", n, p, r, prior))
    p = list(pts)
    p[0] = (S - r + 1, 0)
    bad.append(("outside container", n, p, r, prior))
    bad.append(("missing circle", n, pts[:-1], r, prior))
    bad.append(("extra circle", n, pts + [pts[0]], r, prior))
    bad.append(("no strict gain", n, pts, r, r - 1))
    bad.append(("zero radius", n, pts, 0, -5))
    for name, *args in bad:
        if check(*args) is None:
            return name
    return None


def main():
    with open(os.path.join(HERE, "sets", "index.json")) as f:
        index = json.load(f)
    if not index:
        print("[VERIFY FAIL] empty index")
        return 1
    seen = set()
    for k, cell in enumerate(index):
        n = int(cell["n"])
        if n in seen:
            print("[VERIFY FAIL] duplicate n", n)
            return 1
        seen.add(n)
        r = dec(cell["new_radius"])
        prior = dec(cell["prior_radius"])
        pts = load(os.path.join(HERE, "sets", "cci_%d.txt" % n))
        why = check(n, pts, r, prior)
        if why is not None:
            print("[VERIFY FAIL] n=%d: %s" % (n, why))
            return 1
        if k % 10 == 0 or k == len(index) - 1:
            m = mutations(n, pts, r, prior)
            if m is not None:
                print("[VERIFY FAIL] n=%d: mutation accepted: %s" % (n, m))
                return 1
    print("verified %d packings, n from %d to %d" % (len(index), min(seen), max(seen)))
    print("[VERIFY PASS]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
