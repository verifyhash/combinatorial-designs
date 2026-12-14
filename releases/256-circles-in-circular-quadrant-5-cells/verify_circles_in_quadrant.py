#!/usr/bin/env python3
"""Exact verifier for equal-circle packings in the unit circular quadrant
Q = {(x, y) in R^2 : x >= 0, y >= 0, x^2 + y^2 <= 1}.

Every centre coordinate and certified radius is a decimal string with at most
12 fractional digits and is scaled to an exact integer multiple of 10^-12
(S = 10^12). Live and monotone-prior table radii (up to 30 fractional digits)
are compared in exact integer arithmetic at scale 10^30.

All geometric and record checks use exact arbitrary-precision integers (zero
floating point):
  * exactly n centres,
  * X_i >= R and Y_i >= R                              (inside x >= 0, y >= 0),
  * X_i^2 + Y_i^2 <= (S - R)^2  with 0 < R < S        (inside x^2 + y^2 <= 1),
  * (X_i - X_j)^2 + (Y_i - Y_j)^2 >= 4 R^2  all i < j (non-overlapping disks),
  * R_30 - prior_30 > 10^18  (i.e. new_radius - prior_radius > 10^-12),
  * prior_30 >= live_30,
  * strictly decreasing new_radius across increasing n in the dataset.

Prints [VERIFY PASS] and exits 0 only if every packing passes and every
fail-closed mutation test is rejected.
"""
import json
import os
import sys

S = 10 ** 12
S30 = 10 ** 30
SCALE_12_TO_30 = 10 ** 18
HERE = os.path.dirname(os.path.abspath(__file__))


def dec_scaled(s, digits):
    s = s.strip()
    neg = s.startswith("-")
    if s[:1] in "+-":
        s = s[1:]
    a, _, b = s.partition(".")
    if not (a + b).isdigit() or len(b) > digits:
        raise ValueError("bad decimal " + s)
    v = int(a or "0") * (10 ** digits) + int((b + "0" * digits)[:digits])
    return -v if neg else v


def load(path):
    pts = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            x, y = line.split()
            pts.append((dec_scaled(x, 12), dec_scaled(y, 12)))
    return pts


def check(n, pts, r, prior30, live30):
    """Return None if valid, else a reason string."""
    if len(pts) != n:
        return "wrong number of circles"
    if prior30 < live30:
        return "prior below live table radius"
    if r <= 0 or r >= S:
        return "radius out of range"
    if r * SCALE_12_TO_30 - prior30 <= SCALE_12_TO_30:
        return "radius does not strictly beat prior value by > 1e-12"
    arc_lim2 = (S - r) ** 2
    for x, y in pts:
        if x < r or y < r:
            return "circle crosses axis wall"
        if x * x + y * y > arc_lim2:
            return "circle leaves unit circular arc"
    need = 4 * r * r
    for i in range(n):
        xi, yi = pts[i]
        for j in range(i + 1, n):
            dx = xi - pts[j][0]
            dy = yi - pts[j][1]
            if dx * dx + dy * dy < need:
                return "circles overlap"
    return None


def mutations(n, pts, r, prior30, live30):
    """Each mutated instance must be rejected."""
    bad = []
    bad.append(("inflated radius", n, pts, r + 10 ** 6, prior30, live30))
    p = list(pts)
    p[0] = (p[1][0] + r, p[1][1])
    bad.append(("overlapping pair", n, p, r, prior30, live30))
    p = list(pts)
    p[0] = (r - 1, p[0][1])
    bad.append(("outside x>=0 wall", n, p, r, prior30, live30))
    p = list(pts)
    p[0] = (p[0][0], r - 1)
    bad.append(("outside y>=0 wall", n, p, r, prior30, live30))
    p = list(pts)
    p[0] = (S - r + 1, r)
    bad.append(("outside unit arc", n, p, r, prior30, live30))
    bad.append(("missing circle", n, pts[:-1], r, prior30, live30))
    bad.append(("extra circle", n, pts + [pts[0]], r, prior30, live30))
    bad.append(("no strict gain", n, pts, r, r * SCALE_12_TO_30 - SCALE_12_TO_30, live30))
    bad.append(("zero radius", n, pts, 0, -5, -5))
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
    prev_n = -1
    prev_r = None
    for cell in index:
        n = int(cell["n"])
        if n in seen or n <= prev_n:
            print("[VERIFY FAIL] unsorted or duplicate n", n)
            return 1
        seen.add(n)
        r = dec_scaled(cell["new_radius"], 12)
        prior30 = dec_scaled(cell["prior_radius"], 30)
        live30 = dec_scaled(cell["live_radius"], 30)
        if prev_r is not None and r >= prev_r:
            print("[VERIFY FAIL] non-monotone radius at n=%d" % n)
            return 1
        pts = load(os.path.join(HERE, "sets", "ccq_%d.txt" % n))
        why = check(n, pts, r, prior30, live30)
        if why is not None:
            print("[VERIFY FAIL] n=%d: %s" % (n, why))
            return 1
        m = mutations(n, pts, r, prior30, live30)
        if m is not None:
            print("[VERIFY FAIL] n=%d: mutation accepted: %s" % (n, m))
            return 1
        prev_n = n
        prev_r = r
    print(
        "verified %d circular-quadrant packings (n from %d to %d; all %d mutation suites rejected)"
        % (len(index), min(seen), max(seen), len(index))
    )
    print("[VERIFY PASS]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
