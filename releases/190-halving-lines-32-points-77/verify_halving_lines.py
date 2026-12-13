#!/usr/bin/env python3
"""Exact verifier: 32 integer points in general position with 77 halving lines.

A halving line of a set of 2n points in general position is a line through two
of the points that leaves exactly n-1 of the remaining points strictly on each
side.  Everything below is integer arithmetic (python3 standard library only).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "sets", "halving_32_points_77_lines.txt")
N_POINTS = 32
CLAIM = 77

# Control sets attaining the known maxima 9, 13, 18 for 8, 10, 12 points.
CONTROLS = {8: [[12568886, -7280225], [-12923419, -9733520], [-8253644, -7419516], [-4189894, 10793521], [-5989812, -152092], [-13767286, -10697191], [-5972192, 1656876], [381321, -6789268]], 10: [[4743412, 13573781], [-2323645, 11181893], [11818, 10298207], [-531803, 16136161], [-12835297, 284151], [-10504095, 2197521], [5303328, 13903608], [-1118928, 11092901], [-10768254, 1946951], [-1029312, 12639386]], 12: [[10574029, -1324905], [13498507, 10259382], [10059547, 675647], [10522909, 2924827], [14742009, 12702394], [10916889, 9486963], [7531289, 9088958], [4211917, 9243229], [15633085, 14102769], [5237659, 9047769], [7871683, 8198581], [10691734, -4580279]]}


class Reject(Exception):
    pass


def load(path):
    pts = []
    with open(path) as f:
        for line in f:
            t = line.split()
            if not t:
                continue
            if len(t) != 2:
                raise Reject("bad line: %r" % line)
            pts.append((int(t[0]), int(t[1])))
    return pts


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def halving_lines(pts):
    """Exhaustive: checks general position over all triples, returns the count."""
    n = len(pts)
    if n % 2:
        raise Reject("odd number of points")
    if len(set(pts)) != n:
        raise Reject("repeated point")
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if cross(pts[i], pts[j], pts[k]) == 0:
                    raise Reject("three collinear points %d %d %d" % (i, j, k))
    half = (n - 2) // 2
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            left = right = 0
            for k in range(n):
                if k == i or k == j:
                    continue
                if cross(pts[i], pts[j], pts[k]) > 0:
                    left += 1
                else:
                    right += 1
            if left == half and right == half:
                count += 1
    return count


def check(pts, n_points, claim):
    if len(pts) != n_points:
        raise Reject("expected %d points, got %d" % (n_points, len(pts)))
    h = halving_lines(pts)
    if h != claim:
        raise Reject("claimed %d halving lines, counted %d" % (claim, h))
    return h


def must_reject(label, pts, n_points, claim):
    try:
        check(pts, n_points, claim)
    except Reject as e:
        print("  mutation rejected (%s): %s" % (label, e))
        return
    print("[VERIFY FAIL] mutation accepted: %s" % label)
    sys.exit(1)


def main():
    for n, want in ((8, 9), (10, 13), (12, 18)):
        got = check([tuple(p) for p in CONTROLS[n]], n, want)
        print("control: %d points -> %d halving lines (known maximum %d)" % (n, got, want))
    pts = load(DATA)
    h = check(pts, N_POINTS, CLAIM)
    print("%d points, general position verified over all triples, %d halving lines" % (len(pts), h))

    # fail-closed mutation tests
    m = list(pts)
    m[2] = (2 * m[1][0] - m[0][0], 2 * m[1][1] - m[0][1])
    must_reject("point moved onto a line through two others", m, N_POINTS, CLAIM)
    m = list(pts)
    m[5] = m[4]
    must_reject("repeated point", m, N_POINTS, CLAIM)
    must_reject("claim + 1", pts, N_POINTS, CLAIM + 1)
    big = 1000 * max(max(abs(x), abs(y)) for x, y in pts)
    for idx in range(N_POINTS):
        m = list(pts)
        m[idx] = (big + 7 * idx + 1, big + 13 * idx * idx + 3)
        try:
            check(m, N_POINTS, CLAIM)
        except Reject:
            continue
        print("[VERIFY FAIL] far perturbation of point %d accepted" % idx)
        sys.exit(1)
    print("  mutation rejected (each point in turn moved far away): all %d variants" % N_POINTS)
    must_reject("point removed", pts[:-1], N_POINTS, CLAIM)
    print("[VERIFY PASS] 32 points in general position with 77 halving lines")


if __name__ == "__main__":
    try:
        main()
    except Reject as e:
        print("[VERIFY FAIL] %s" % e)
        sys.exit(1)
