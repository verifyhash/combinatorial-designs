#!/usr/bin/env python3
"""Checks the boards in sets/: k kings on an n x n board, each attacking at most as many kings as
empty squares (OEIS A103139). Lower bounds only. Python standard library only."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
BOARDS = [(24, 346), (26, 407), (27, 440), (28, 472), (29, 507), (30, 542),
          (31, 579), (32, 617), (33, 658), (34, 696), (35, 740), (36, 781)]


def valid(n, k, cells):
    if len(cells) != k or len(set(cells)) != k:
        return False
    if any(not (0 <= r < n and 0 <= c < n) for r, c in cells):
        return False
    s = set(cells)
    for r, c in cells:
        kings = empty = 0
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                if (a or b) and 0 <= r + a < n and 0 <= c + b < n:
                    if (r + a, c + b) in s:
                        kings += 1
                    else:
                        empty += 1
        if kings > empty:
            return False
    return True


def check(N, K):
    rows = open(os.path.join(HERE, "sets", f"n{N}_k{K}.txt")).read().split()
    if len(rows) != N or any(len(r) != N or set(r) - set("K.") for r in rows):
        sys.exit("[VERIFY FAIL] bad board file")
    cells = [(i, j) for i in range(N) for j in range(N) if rows[i][j] == "K"]
    if not valid(N, K, cells):
        sys.exit("[VERIFY FAIL] the set breaks the rule")
    empty = [(i, j) for i in range(N) for j in range(N) if rows[i][j] == "."]
    bad = [(K, cells[:-1]), (K, cells[:-1] + [cells[0]]), (K, cells[:-1] + [(N, 0)]), (K, cells[:-1] + [(-1, 0)])]
    bad += [(K, cells + [e]) for e in empty]          # wrong count
    bad += [(K + 1, cells + [e]) for e in empty]      # one more king always breaks the rule
    if any(valid(N, k, b) for k, b in bad):
        sys.exit("[VERIFY FAIL] a damaged copy was accepted")
    print(f"n={N}: {K} kings, rule holds for every king; {len(bad)} damaged copies rejected")


for n, k in BOARDS:
    check(n, k)
print("[VERIFY PASS]")
