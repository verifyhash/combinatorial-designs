#!/usr/bin/env python3
"""Checks, with the standard library only, the finite facts behind
  a(n) <= n^2/2 + 2*ceil(n/12)         (n even, n >= 61)
  a(n) <= n^2/2 + 2*ceil(n/12) + 11/2  (n odd,  n >= 61)
for A181018 (no three consecutive 1's in a row, column or diagonal).

M(m,w) = maximum number of 1's in an m x w board.  For w = 10, 11, 12 an exact
row-by-row table f_m(x,y) = 2*(ones) - m*w, maximised over m x w boards whose
last two rows are x,y, is computed.  The step f_m -> f_(m+1) is monotone and
commutes with adding constants, so one entrywise inequality f_(s+p) <= f_s
gives f_(m+p) <= f_m for every m >= s.  Finitely many m then bound all m."""
import json, os, sys
from multiprocessing import Pool
from operator import add, le

HERE = os.path.dirname(os.path.abspath(__file__))
NEG = -10**6


def rows(w):
    return [x for x in range(1 << w) if not x & (x >> 1) & (x >> 2)]


def forbidden(y, z):
    """Cells x may not contain when rows x,y,z are consecutive."""
    return (y & z) | ((y >> 1) & (z >> 2)) | ((y << 1) & (z << 2))


def make_tables(w, R):
    """pos: mask -> row index (len(R) if illegal); allow[y][z]: cells x may use."""
    U = 1 << w
    pos = [len(R)] * U
    for i, x in enumerate(R):
        pos[x] = i
    allow = [[(U - 1) & ~forbidden(y, z) for z in R] for y in R]
    ones = [2 * bin(z).count("1") - w for z in R]
    mir = [pos[int(format(x, "0%db" % w)[::-1], 2)] for x in R]   # mirrored row
    return pos, allow, ones, mir


def step(f, w, tables):
    """f[j][i] = best value with last two rows R[i], R[j] (R[j] is the last)."""
    pos, allow, ones, mir = tables
    U = 1 << w
    cols = [None] * len(f)
    for j, row in enumerate(f):
        if mir[j] < j:                     # mirror image of a column already done
            cols[j] = list(map(cols[mir[j]].__getitem__, mir))
            continue
        t = list(map((list(row) + [NEG]).__getitem__, pos))
        for b in range(w):                 # t[S] = max over rows x contained in S
            h = 1 << b
            for lo in range(0, U, 2 * h):
                mid = lo + h
                t[mid:mid + h] = map(max, t[lo:mid], t[mid:mid + h])
        cols[j] = list(map(add, map(t.__getitem__, allow[j]), ones))
    return list(zip(*cols))


def start(w, R):
    c = [2 * bin(x).count("1") - w for x in R]
    return [[p + q for p in c] for q in c]


def excess_table(w, p, limit):
    """Return (s, E): E[m] = 2*M(m,w) - m*w for 2 <= m < s+p, and
    f_(s+p) <= f_s entrywise, hence E[m+p] <= E[m] for all m >= s."""
    R = rows(w)
    f = start(w, R)
    tables = make_tables(w, R)
    hist, E, m = {}, {}, 2
    while m <= limit:
        if m - p in hist:
            g = hist.pop(m - p)
            if all(all(map(le, u, v)) for u, v in zip(f, g)):
                return m - p, E
        E[m] = max(map(max, f))
        hist[m] = f
        f = step(f, w, tables)
        m += 1
    raise AssertionError("no closing inequality found")


def brute(m, w):
    """Independent maximum by plain enumeration of all boards."""
    trip = []
    for r in range(m):
        for c in range(w):
            for dr, dc in ((0, 1), (1, 0), (1, 1), (1, -1)):
                if r + 2 * dr < m and 0 <= c + 2 * dc < w:
                    trip.append(sum(1 << ((r + i * dr) * w + c + i * dc) for i in range(3)))
    return max(bin(b).count("1") for b in range(1 << (m * w)) if all(b & t != t for t in trip))


def claims_hold(E, s, p, claim):
    """claim = {'from': m0, 'even': e, 'odd': o}: E[m] <= e/o for all m >= m0."""
    if claim["from"] < 2 or p % 2 or s + p - 1 not in E:
        return False
    # every m >= s+p reduces, by steps of p, to one of s..s+p-1
    todo = set(range(s, s + p)) | set(range(claim["from"], s + p))
    return all(E[m] <= claim["odd" if m % 2 else "even"] for m in todo)


def main():
    data = json.load(open(os.path.join(HERE, "sets", "strip_bounds.json")))
    # 1. the table step agrees with plain enumeration on small boards
    for w in (3, 4, 5):
        R = rows(w)
        f = start(w, R)
        tables = make_tables(w, R)
        for m in range(2, 20 // w + 1):
            best = max(map(max, f))
            assert best == 2 * brute(m, w) - m * w, (m, w)
            f = step(f, w, tables)
    print("small boards: table equals plain enumeration")
    # 2. strips
    tab = {}
    with Pool(3) as pool:
        done = pool.starmap(excess_table, [(c["width"], c["period"], 80) for c in data["strips"]], 1)
    for c, (s, E) in zip(data["strips"], done):
        w, p = c["width"], c["period"]
        assert claims_hold(E, s, p, c), c
        tab[w] = (s, p, E, c)
        print("width %d: closes at s=%d, p=%d; 2M(m,%d)-%dm <= %d (m even), %d (m odd), all m >= %d"
              % (w, s, p, w, w, c["even"], c["odd"], c["from"]), flush=True)
    # 3. cutting n columns into t = ceil(n/12) strips; n = 12t - i, 0 <= i <= 11
    #    i even: i/2 strips of width 10, the rest 12
    #    i odd : one strip of width 11, (i-1)/2 of width 10, the rest 12
    assert sorted(tab) == [10, 11, 12]
    n0 = data["n_from"]
    assert n0 == 61 and all(tab[w][3]["from"] <= n0 for w in tab)
    for n in range(n0, n0 + 240):
        t = -(-n // 12)
        i = 12 * t - n
        parts = {11: i % 2, 10: i // 2}
        parts[12] = t - parts[10] - parts[11]
        assert min(parts.values()) >= 0 and sum(w * c for w, c in parts.items()) == n, n
        side = "odd" if n % 2 else "even"
        total = sum(tab[w][3][side] * c for w, c in parts.items())
        assert total <= 4 * t + (data["extra_doubled_odd"] if n % 2 else 0), n
    # 4. mutations must be rejected
    for w in tab:
        s, p, E, c = tab[w]
        for key in ("even", "odd"):
            bad = dict(c)
            bad[key] -= 1
            assert not claims_hold(E, s, p, bad), "mutation accepted"
        low = dict(c)
        low["from"] = 1
        assert not claims_hold(E, s, p, low), "mutation accepted"
        cut = {m: v for m, v in E.items() if m != s + p - 1}
        assert not claims_hold(cut, s, p, c), "mutation accepted"
    print("mutation tests: all altered claims rejected")
    print("[VERIFY PASS] for n >= 61: a(n) <= n^2/2 + 2*ceil(n/12) (n even), "
          "n^2/2 + 2*ceil(n/12) + 11/2 (n odd)")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print("[VERIFY FAIL]", e)
        sys.exit(1)
