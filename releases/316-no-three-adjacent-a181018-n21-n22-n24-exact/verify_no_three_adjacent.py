#!/usr/bin/env python3
"""OEIS A181018: most 1's in an n x n 0/1 matrix with no three consecutive 1's in a row, column or diagonal.

usage: python3 verify_no_three_adjacent.py

Part 1 checks each explicit matrix in sets/ (lower bounds) and that damaged copies are rejected.
Part 2 proves that no n x n matrix has K = claim + 1 ones (upper bound):
 (a) M(j), the largest number of 1's in a j x n strip, is computed exactly for j <= n - floor(n/2).
 (b) Let h = floor(n/2) and t + u = K + 1. If the first h rows hold < t ones and the other n-h rows hold < u,
     the total is < K. So, after turning the matrix upside down if needed, its first h rows hold >= t ones
     or its first n-h rows hold >= u ones. All such strips are generated column by column with the exact
     completion bound, and merged when their last two rows agree (the largest count is kept).
 (c) Every strip is extended by every allowed next row. After i rows the count must be >= K - M(n-i),
     because the remaining rows hold at most M(n-i) ones.
 (d) The last r rows, turned upside down, are again a strip. At r = 3, and earlier if there are more than
     100000 states and r <= (n+2)/3, every state that needs at least M(r) - 1 ones in the last r rows is joined to all
     such strips, generated as in (b); the other
     states are extended further, and for r = 3 the best three last rows are computed directly. If nothing fits with K ones, K is impossible.
Part 2 is first run for n = 6..13, where it must find the published value and refuse the next one.
Left-right mirror images are merged. Python standard library only; uses three processes.
"""
import multiprocessing, os, time
from array import array
HERE = os.path.dirname(os.path.abspath(__file__))
KNOWN = {6: 20, 7: 26, 8: 36, 9: 42, 10: 52, 11: 64, 12: 74, 13: 86}
CLAIM = {21: 222, 22: 244, 24: 290}
FILES = {"n21_k222.txt": (21, 222), "n22_k244.txt": (22, 244), "n24_k290.txt": (24, 290)}
START = time.time()


def check(rows, n, k):
    """True only if rows is an n x n 0/1 matrix with exactly k ones and no three consecutive ones."""
    if len(rows) != n or any(len(r) != n or set(r) - {"0", "1"} for r in rows):
        return False
    if sum(r.count("1") for r in rows) != k:
        return False
    for i in range(n):
        for j in range(n):
            for di, dj in ((0, 1), (1, 0), (1, 1), (1, -1)):
                a, b = i + 2 * di, j + 2 * dj
                if a < n and 0 <= b < n and rows[i][j] == rows[i + di][j + dj] == rows[a][b] == "1":
                    return False
    return True


def put(rows, i, j, c):
    return [r if a != i else r[:j] + c + r[j + 1:] for a, r in enumerate(rows)]


def mutations(rows, n, k):
    """Every damaged copy must be rejected; also the count must be adjusted for, so the rule itself is tested."""
    for di, dj in ((0, 1), (1, 0), (1, 1), (1, -1)):
        done = 0
        for i in range(n - 2 * di):
            for j in range(2 if dj < 0 else 0, n - (2 if dj > 0 else 0)):
                bad = rows
                for t in range(3):
                    bad = put(bad, i + t * di, j + t * dj, "1")
                assert not check(bad, n, sum(r.count("1") for r in bad)), "completed line accepted"
                done += 1
        assert done
    i = next(a for a in range(n) if "1" in rows[a])
    j = rows[i].index("1")
    assert not check(put(rows, i, j, "0"), n, k), "missing 1 accepted"
    assert not check(put(rows, i, j, "2"), n, k), "non-binary character accepted"
    assert not check(rows[:-1] + [rows[-1][:-1]], n, k), "short row accepted"
    assert not check(rows[:-1], n, k), "missing row accepted"
    assert not check(rows, n, k + 1) and not check(rows, n, k - 1), "wrong count accepted"


def forb(x, y, full):
    """cells that may not be 1 in the line after lines x, y."""
    return (x & y | (x << 1 & y) << 1 | (x >> 1 & y) >> 1) & full


def layer_rows(job):
    """for each last column y: the best totals after adding each admissible column z."""
    lo, hi = job
    W, pc, masks, prev, w = SHARED
    full = (1 << w) - 1
    N = len(W)
    gaps = [full & ~z for z in W]
    out = []
    for yi in range(lo, hi):
        H = [0] * (full + 1)
        for b, v in zip(masks[yi], prev[yi * N:yi * N + N]):
            if v > H[b]:
                H[b] = v
        for b in range(w):                          # H[m] = max over subsets of m
            s = 1 << b
            if s < 8:
                for m in range(full + 1):
                    if m & s and H[m - s] > H[m]:
                        H[m] = H[m - s]
            else:
                for m in range(0, full + 1, 2 * s):
                    H[m + s:m + 2 * s] = map(max, H[m + s:m + 2 * s], H[m:m + s])
        out.append(bytes([H[g] + c for g, c in zip(gaps, pc)]))
    return b"".join(out)


def strip_tables(w, length):
    """W = admissible columns; F[i][y * N + x] = most 1's in i columns of height w ending with columns x, y."""
    global SHARED
    full = (1 << w) - 1
    W = [v for v in range(full + 1) if not v & v >> 1 & v >> 2]
    N = len(W)
    pc = [v.bit_count() for v in W]
    masks = [array("H", [forb(x, y, full) for x in W]) for y in W]
    F = [None, None, b"".join(bytes([a + b for a in pc]) for b in pc)]
    step = max(1, N // 24)
    jobs = [(a, min(N, a + step)) for a in range(0, N, step)]
    for i in range(3, length + 1):
        SHARED = (W, pc, masks, F[-1], w)
        if w < 8:
            G = b"".join(map(layer_rows, jobs))
        else:
            with multiprocessing.get_context("fork").Pool(3) as pool:
                G = b"".join(pool.map(layer_rows, jobs, 1))
        F.append(b"".join(G[z::N] for z in range(N)))
    SHARED = None
    return W, pc, masks, F


def strip_max(F):
    return max(F[-1])


def heavy_strips(w, length, t, tables):
    """{(row w-1, row w): most 1's} over all w x length strips with at least t ones."""
    W, pc, masks, F = tables
    N = len(W)
    top = [(v >> (w - 2) & 1, v >> (w - 1) & 1) for v in W]
    cur = {}
    for y in range(N):
        for x in range(N):
            v = F[length][y * N + x]
            if v >= t:                              # value = exact best total for this partial strip
                a = (top[x][0] << 1 | top[y][0], top[x][1] << 1 | top[y][1])
                cur[x, y] = {a: v}
    for i in range(length, 2, -1):
        new = {}
        bit = length - i + 2                        # position of the column that is added
        for (x, y), d in cur.items():
            base = F[i][y * N + x] - pc[y]
            big = max(d.values())
            row, wy = F[i - 1][x * N:x * N + N], W[y]
            mx = masks[x]
            low = t - big + base                    # the rest must hold at least this many
            for p in [p for p, g in enumerate(row) if g >= low]:
                loss = base - row[p]
                if not mx[p] & wy:
                    assert loss >= 0
                    e = new.setdefault((p, x), {})
                    ba, bb = top[p][0] << bit, top[p][1] << bit
                    for (a, b), v in d.items():
                        if v - loss >= t:
                            k = (a | ba, b | bb)
                            if e.get(k, 0) < v - loss:
                                e[k] = v - loss
        cur = new
    out = {}
    for d in cur.values():
        for k, v in d.items():
            if out.get(k, 0) < v:
                out[k] = v
    return out


def rows_avoiding(mask, n, need):
    """all rows of length n without 111, avoiding mask, with at least need ones."""
    best = [(0, 0, 0)]                              # best[j][r]: most ones in the first j cells, r = ones just above
    for j in range(n):
        a, b, c = best[-1]
        best.append((max(a, b + 1), max(a, c + 1), a) if not mask >> j & 1 else (a, a, a))
    out = []
    stack = [(n, 0, 0, need)]
    while stack:
        j, r, v, k = stack.pop()
        if best[j][r] < k:
            continue
        if j == 0:
            out.append(v)
            continue
        stack.append((j - 1, 0, v, k))
        if r < 2 and not mask >> (j - 1) & 1:
            stack.append((j - 1, r + 1, v | 1 << (j - 1), k - 1))
    return out


def reflect(d, n):
    """keep one of each pair of mirror images (left-right), the joins and extensions are mirror symmetric."""
    half = n // 2 + 1
    lowm = (1 << half) - 1
    R = [int(format(v, "0%db" % half)[::-1], 2) for v in range(1 << half)]
    up = n - half
    cut = half - up                                 # the high part has up cells
    out = {}
    for (x, y), v in d.items():
        a = R[x & lowm] << up | R[x >> half] >> cut
        if a < x:
            x, y = a, R[y & lowm] << up | R[y >> half] >> cut
        elif a == x:
            y = min(y, R[y & lowm] << up | R[y >> half] >> cut)
        if out.get((x, y), 0) < v:
            out[x, y] = v
    return out


def join(n, K, upper, lower):
    """largest total >= K of an upper part and an upside-down lower part that fit together, else 0."""
    full = (1 << n) - 1
    first = {}                                      # first lower row -> [(ones in the lower part, second lower row)]
    for (b, a), v in lower.items():
        first.setdefault(a, []).append((v, b))
    ends = sorted(((max(e)[0], a, sorted(e, reverse=True)) for a, e in first.items()), reverse=True)
    found = 0
    for (x, y), v in upper.items():
        f = forb(x, y, full)
        for m, a, e in ends:
            if v + m < K:
                break
            if not a & f:
                g = forb(y, a, full)
                for s, b in e:
                    if v + s < K:
                        break
                    if not b & g:
                        found = max(found, v + s)
                        break
    return found


def best_three(n, x, y):
    """most ones in three rows below the rows x, y (column by column, columns of height 5)."""
    cols = [[c | a for c in range(0, 32, 4) if not (c | a) & (c | a) >> 1 & (c | a) >> 2] for a in range(4)]
    cur = {(0, 0): 0}
    for j in range(n):
        new = {}
        for (p, q), v in cur.items():
            f = forb(p, q, 31)
            for c in cols[(x >> j & 1) | (y >> j & 1) << 1]:
                if not c & f:
                    s = v + (c >> 2).bit_count()
                    if new.get((q, c), -1) < s:
                        new[q, c] = s
        cur = new
    return max(cur.values())


def largest(n, K, T, M, log=False):
    """largest number of ones >= K of an n x n matrix, or None if every matrix has fewer than K ones."""
    full = (1 << n) - 1
    h = n // 2
    if n % 2 == 0:
        starts = [(h, (K + 1) // 2)]
    else:
        slack = max(0, M[h] + M[n - h] - K - 1)
        t = M[h] - slack // 2
        starts = [(h, t), (n - h, K + 1 - t)]
    found = None
    for w, t in starts:
        cur = reflect(heavy_strips(w, n, t, T[w]), n)
        if log:
            print("  n=%d: %d x %d strips with >= %d ones (max %d): %d pairs of last rows, %.0f s"
                  % (n, w, n, t, M[w], len(cur), time.time() - START), flush=True)
        i = w
        while cur:
            r = n - i                               # rows still missing
            if r == 3 or 3 < r <= (n + 2) // 3 and len(cur) > 100000:
                least = M[r] - 1                    # join every state that needs at least M(r) - 1 ones below it
                ready = {k: v for k, v in cur.items() if K - v >= least}
                cur = {k: v for k, v in cur.items() if K - v < least}
                if ready:
                    got = join(n, K, ready, heavy_strips(r, n, max(least, K - max(ready.values())), T[r]))
                    found = max(found or 0, got) or None
                if log:
                    print("    last %d rows with >= %d ones (max %d): %d pairs joined, %d left, %.0f s"
                          % (r, least, M[r], len(ready), len(cur), time.time() - START), flush=True)
                if r == 3:
                    for (x, y), v in cur.items():
                        v += best_three(n, x, y)
                        if v >= K:
                            found = max(found or 0, v)
                    break
            i += 1
            th = K - M[n - i]
            new = {}
            for (x, y), v in cur.items():
                for z in rows_avoiding(forb(x, y, full), n, th - v):
                    s = v + z.bit_count()
                    if new.get((y, z), 0) < s:
                        new[y, z] = s
            cur = reflect(new, n)
            if log:
                print("    rows 1..%d with >= %d ones: %d pairs, %.0f s" % (i, th, len(cur), time.time() - START), flush=True)
    return found


def prepare(n):
    T = {w: strip_tables(w, n) for w in range(1, n - n // 2 + 1)}
    M = [0] + [strip_max(T[w][3]) for w in range(1, n - n // 2 + 1)]
    return T, M


def main():
    names = sorted(os.listdir(os.path.join(HERE, "sets")))
    assert names == sorted(FILES), "unexpected content of sets/"
    for name in names:
        n, k = FILES[name]
        rows = open(os.path.join(HERE, "sets", name)).read().split("\n")
        assert rows.pop() == "", "file must end with a newline"
        assert check(rows, n, k), name + " is not valid"
        mutations(rows, n, k)
        print("%s: valid, %d ones, so a(%d) >= %d; damaged copies rejected" % (name, k, n, k), flush=True)
    for n, v in KNOWN.items():
        T, M = prepare(n)
        assert largest(n, v, T, M) == v, "published value not found"
        assert largest(n, v + 1, T, M) is None, "published value exceeded"
        print("n=%d: published %d reproduced (%.0f s)" % (n, v, time.time() - START), flush=True)
    for n, v in CLAIM.items():
        T, M = prepare(n)
        print("n=%d: strip maxima %s (%.0f s)" % (n, M[1:], time.time() - START), flush=True)
        assert largest(n, v + 1, T, M, True) is None, "claim exceeded"
        print("a(%d) = %d exactly" % (n, v), flush=True)
    print("[VERIFY PASS] %.0f s" % (time.time() - START))


if __name__ == "__main__":
    main()
