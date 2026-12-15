#!/usr/bin/env python3
"""Exact verification of induced cycles in the n x n torus grid graph C_n x C_n.

Checks, for every witness in graphs/, that the marked cell set induces a single
cycle (every marked cell has exactly two marked torus neighbours, and the marked
cells form one connected component), and that its length equals the claimed
value n(2n-1)/3.  Stdlib only.  Prints [VERIFY PASS] and exits 0 only if all
checks and all fail-closed mutation tests succeed.
"""
import os, sys

def neighbours(i, j, n):
    return ((i + 1) % n, j), ((i - 1) % n, j), (i, (j + 1) % n), (i, (j - 1) % n)

def is_induced_cycle(grid, n):
    """Return (ok, length, reason). ok iff marked cells induce a single cycle."""
    cells = [(i, j) for i in range(n) for j in range(n) if grid[i][j]]
    if len(cells) < 3:
        return False, len(cells), "fewer than 3 marked cells"
    for (i, j) in cells:
        d = sum(1 for (a, b) in neighbours(i, j, n) if grid[a][b])
        if d != 2:
            return False, len(cells), "cell (%d,%d) has %d marked neighbours" % (i, j, d)
    seen = {cells[0]}
    stack = [cells[0]]
    while stack:
        i, j = stack.pop()
        for p in neighbours(i, j, n):
            if grid[p[0]][p[1]] and p not in seen:
                seen.add(p); stack.append(p)
    if len(seen) != len(cells):
        return False, len(cells), "not connected (%d of %d reached)" % (len(seen), len(cells))
    return True, len(cells), "ok"

def read_grid(path):
    rows = [ln.strip() for ln in open(path) if ln.strip() and not ln.startswith('#')]
    n = len(rows)
    for r in rows:
        if len(r) != n or set(r) - set('X.'):
            raise ValueError("bad witness file %s" % path)
    return [[1 if c == 'X' else 0 for c in r] for r in rows], n

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, 'graphs')
    files = sorted(f for f in os.listdir(folder) if f.endswith('.txt'))
    if not files:
        print("no witnesses found"); return 1
    results = {}
    for fn in files:
        grid, n = read_grid(os.path.join(folder, fn))
        ok, L, why = is_induced_cycle(grid, n)
        claim = n * (2 * n - 1) // 3
        if not ok:
            print("FAIL %s: %s" % (fn, why)); return 1
        if n % 3 != 2 or L != claim:
            print("FAIL %s: length %d != n(2n-1)/3 = %d" % (fn, L, claim)); return 1
        results[n] = L
        print("  n=%3d: induced cycle of length %4d = n(2n-1)/3   OK" % (n, L))

    # ---- fail-closed mutation tests on the n=11 witness ----
    grid, n = read_grid(os.path.join(folder, 'torus_11.txt'))
    # (1) flip one marked cell off -> must no longer be a single cycle of that length
    g = [row[:] for row in grid]
    i, j = next((a, b) for a in range(n) for b in range(n) if g[a][b])
    g[i][j] = 0
    ok, L, _ = is_induced_cycle(g, n)
    if ok and L == n * (2 * n - 1) // 3:
        print("MUTATION TEST 1 FAILED (cell deletion accepted)"); return 1
    # (2) flip one empty cell on -> degree condition must break
    g = [row[:] for row in grid]
    i, j = next((a, b) for a in range(n) for b in range(n) if not g[a][b])
    g[i][j] = 1
    if is_induced_cycle(g, n)[0]:
        print("MUTATION TEST 2 FAILED (cell addition accepted)"); return 1
    # (3) two disjoint 4-cycles (2-regular but disconnected) must be rejected
    g = [[0] * 12 for _ in range(12)]
    for (a, b) in [(0,0),(0,1),(1,0),(1,1),(6,6),(6,7),(7,6),(7,7)]:
        g[a][b] = 1
    if is_induced_cycle(g, 12)[0]:
        print("MUTATION TEST 3 FAILED (disconnected 2-regular accepted)"); return 1
    # (4) a genuine single 4-cycle on the 12-torus must be ACCEPTED (no vacuous pass)
    g = [[0] * 12 for _ in range(12)]
    for (a, b) in [(0,0),(0,1),(1,0),(1,1)]:
        g[a][b] = 1
    if not is_induced_cycle(g, 12)[0]:
        print("MUTATION TEST 4 FAILED (valid cycle rejected)"); return 1
    print("  mutation tests: 4/4 fail-closed checks passed")
    print("verified lower bounds a(n) >= n(2n-1)/3 for n = %s" % ', '.join(str(k) for k in sorted(results)))
    print("[VERIFY PASS]")
    return 0

if __name__ == '__main__':
    sys.exit(main())
