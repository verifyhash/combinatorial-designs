#!/usr/bin/env python3
"""Verifier (Python 3 standard library only) for induced paths in the n X n torus grid, n = 3m.
1. Every file sets/nN.txt is checked over all pairs of its cells.
2. The closed-form set P(m) of the README is checked cell by cell for m = 4..80 (n = 12..240).
3. Altered paths must all be rejected."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
EXPECT = {24: 375, 27: 476, 30: 589, 33: 714, 36: 851, 39: 1000, 42: 1161, 45: 1334, 48: 1519}


def size(n):
    return (2 * n - 3) * (n + 1) // 3


def adjacent(p, q, n):
    a, b = (p[0] - q[0]) % n, (p[1] - q[1]) % n
    return (a == 0 and b in (1, n - 1)) or (b == 0 and a in (1, n - 1))


def valid(path, n, k):
    """Full check: k distinct cells in range; cells i < j are adjacent exactly when j = i + 1."""
    if len(path) != k or len(set(path)) != k:
        return False
    if any(not (0 <= r < n and 0 <= c < n) for r, c in path):
        return False
    for i in range(k):
        for j in range(i + 1, k):
            if adjacent(path[i], path[j], n) != (j == i + 1):
                return False
    return True


def family(m):
    n = 3 * m
    cells = set()
    for r in range(n):
        empty = {x for x in range(n) if (x + r - 1) % 3 == 0}
        if r == 0:
            empty.add(5)
        elif r <= m - 2:
            p = 2 * r + 2
            empty = {(p + 1) % n, (p + 3) % n} | {(p + 5 + 3 * i) % n for i in range(m - 1)}
        elif r == m - 1:
            empty.remove(2 * m + 2)
            empty.add(2 * m + 1)
        elif r == m:
            empty |= {2 * m + 2, 2 * m + 3}
        cells |= {(r, c) for c in range(n) if c not in empty}
    return cells


def order(cells, n):
    """Path order of a set that induces a path, or None."""
    def nb(p):
        r, c = p
        return [q for q in (((r + 1) % n, c), ((r - 1) % n, c), (r, (c + 1) % n), (r, (c - 1) % n)) if q in cells]
    deg = {p: len(nb(p)) for p in cells}
    ends = sorted(p for p in cells if deg[p] == 1)
    if len(ends) != 2 or any(d not in (1, 2) for d in deg.values()):
        return None
    path, prev = [ends[0]], None
    while True:
        step = [q for q in nb(path[-1]) if q != prev]
        if not step:
            break
        prev = path[-1]
        path.append(step[0])
    return path if len(path) == len(cells) else None


def main():
    ok = True
    files = sorted(os.listdir(os.path.join(HERE, "sets")))
    if files != sorted("n%d.txt" % n for n in EXPECT):
        print("unexpected file list"); ok = False
    for n, k in sorted(EXPECT.items()):
        with open(os.path.join(HERE, "sets", "n%d.txt" % n)) as f:
            path = [tuple(map(int, l.split())) for l in f if l.strip()]
        good = k == size(n) and valid(path, n, k) and set(path) == family(n // 3)
        print("n=%d: induced path with %d cells: %s" % (n, k, "ok" if good else "FAIL"), flush=True)
        ok &= good
        if n == 24:
            base = path
    good = True
    for m in range(4, 81):
        cells = family(m)
        good &= len(cells) == size(3 * m) and order(cells, 3 * m) is not None
    print("closed form, n = 12, 15, ..., 240: %s" % ("ok" if good else "FAIL"), flush=True)
    ok &= good
    n, k = 24, 375
    s = set(base)
    hole = next((r, c) for r in range(n) for c in range(n) if (r, c) not in s)
    wrap = next(i for i in range(k - 1) if abs(base[i][0] - base[i + 1][0]) + abs(base[i][1] - base[i + 1][1]) == n - 1)
    chord = next((r, c) for r in (0, n - 1) for c in range(n)
                 if (r, c) not in s and ((n - 1 - r, c) in s) and (n - 1 - r, c) not in (base[0], base[-1]))
    mutants = {
        "duplicated cell": base[:-1] + [base[0]],
        "two cells swapped": base[:5] + [base[6], base[5]] + base[7:],
        "cell out of range": base[:-1] + [(base[-1][0], n)],
        "cell removed, size kept": base[:-1],
        "cell moved to an empty place": base[:9] + [hole] + base[10:],
        "chord through the wrap-around edge": base[:-1] + [chord],
        "cut and rejoined at a wrap-around edge": base[wrap + 1:] + base[:wrap + 1],
        "shifted halves": base[k // 2:] + base[:k // 2],
        "extra cell": base + [hole],
    }
    for name, bad in mutants.items():
        rej = not valid(bad, n, k)
        print("mutation, %s: %s" % (name, "rejected" if rej else "ACCEPTED"))
        ok &= rej
    for p in base[::25]:
        ok &= order(s - {p} | {hole}, n) is None
    extendable = any(valid([q] + base, n, k + 1) or valid(base + [q], n, k + 1)
                     for q in ((r, c) for r in range(n) for c in range(n) if (r, c) not in s)
                     if adjacent(q, base[0], n) or adjacent(q, base[-1], n))
    print("the n=24 path can be extended by one cell: %s" % extendable)
    print("[VERIFY PASS]" if ok else "[VERIFY FAIL]")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
