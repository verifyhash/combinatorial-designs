#!/usr/bin/env python3
"""Zero-dependency verifier: each graphs/cycle_n<N>.txt must be an induced cycle
in the N x N torus grid graph C_N [] C_N of the claimed length.

Exact criteria:
  (1) grid is N x N over {'X','.'};
  (2) every chosen cell has EXACTLY 2 chosen neighbours (torus 4-adjacency)
      -> induced subgraph is 2-regular, hence a disjoint union of chordless cycles;
  (3) the chosen cells form ONE connected component
      -> the induced subgraph is a single chordless (induced) cycle;
  (4) number of chosen cells equals the claimed length.
"""
import sys, os

CLAIM = {15: 135, 16: 144}

def load(path):
    rows = [ln.rstrip("\n") for ln in open(path) if ln.strip() != ""]
    return rows

def cells(rows, N):
    return set((i, j) for i in range(N) for j in range(N) if rows[i][j] == 'X')

def nbrs(i, j, N):
    return [((i+1) % N, j), ((i-1) % N, j), (i, (j+1) % N), (i, (j-1) % N)]

def check(rows, N, L):
    if len(rows) != N:
        return False, "row count %d != %d" % (len(rows), N)
    for r in rows:
        if len(r) != N or any(c not in "X." for c in r):
            return False, "bad row %r" % r
    S = cells(rows, N)
    if len(S) != L:
        return False, "size %d != claimed %d" % (len(S), L)
    for (i, j) in S:
        d = sum(1 for p in nbrs(i, j, N) if p in S)
        if d != 2:
            return False, "cell %s has degree %d != 2" % ((i, j), d)
    start = next(iter(S))
    seen = {start}
    stack = [start]
    while stack:
        i, j = stack.pop()
        for p in nbrs(i, j, N):
            if p in S and p not in seen:
                seen.add(p)
                stack.append(p)
    if len(seen) != len(S):
        return False, "disconnected: %d of %d reachable" % (len(seen), len(S))
    return True, "induced cycle of length %d in the %dx%d torus grid" % (L, N, N)

def main():
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "graphs")
    ok = True
    for N in sorted(CLAIM):
        path = os.path.join(base, "cycle_n%d.txt" % N)
        good, msg = check(load(path), N, CLAIM[N])
        print("n=%d: %s -- %s" % (N, "OK" if good else "FAIL", msg))
        ok = ok and good

    # ---- fail-closed mutation tests: the checker must REJECT corrupted inputs ----
    rows = load(os.path.join(base, "cycle_n15.txt"))
    muts = []
    # (a) flip one cell
    r = list(rows); r[0] = ('.' if r[0][0] == 'X' else 'X') + r[0][1:]
    muts.append(("single flip", r, 15, CLAIM[15]))
    # (b) overstate the length by one
    muts.append(("claim L+1", rows, 15, CLAIM[15] + 1))
    # (c) two disjoint 4-cycles (2-regular but disconnected)
    g = [['.'] * 15 for _ in range(15)]
    for (i, j) in [(0,0),(0,1),(1,0),(1,1),(6,6),(6,7),(7,6),(7,7)]:
        g[i][j] = 'X'
    muts.append(("two disjoint 4-cycles", ["".join(x) for x in g], 15, 8))
    for name, mrows, N, L in muts:
        good, msg = check(mrows, N, L)
        print("mutation [%s]: %s" % (name, "correctly rejected" if not good else "WRONGLY ACCEPTED"))
        if good:
            ok = False

    if ok:
        print("[VERIFY PASS]")
        return 0
    print("[VERIFY FAIL]")
    return 1

if __name__ == "__main__":
    sys.exit(main())
