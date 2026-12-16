#!/usr/bin/env python3
"""Exact verification of orthogonal double covers (ODC) of K_n by Hamiltonian paths.

Reads graphs/odc_*.txt ; each file holds n lines, each line a permutation of 0..n-1
listing the vertex sequence of one Hamiltonian path of K_n.

ODC conditions checked exactly (no sampling, no estimation):
  (1) exactly n paths, each a Hamiltonian path of K_n (vertex sequence = permutation of Z_n);
  (2) every edge of K_n lies in exactly two of the paths;
  (3) every unordered pair of distinct paths shares exactly one edge.
"""
import sys, os, glob

def edges(seq):
    return set(frozenset((seq[i], seq[i+1])) for i in range(len(seq)-1))

def check(path_file, verbose=True):
    with open(path_file) as f:
        rows = [[int(x) for x in line.split()] for line in f if line.strip()]
    n = len(rows)
    if n < 3:
        return False, "too few paths"
    for r in rows:
        if sorted(r) != list(range(n)):
            return False, "row is not a Hamiltonian vertex sequence on %d vertices" % n
    E = [edges(r) for r in rows]
    for i, e in enumerate(E):
        if len(e) != n - 1:
            return False, "path %d has repeated edge" % i
    # (2) double cover
    cover = {}
    for e in E:
        for ed in e:
            cover[ed] = cover.get(ed, 0) + 1
    allE = set(frozenset((i, j)) for i in range(n) for j in range(i+1, n))
    if set(cover.keys()) != allE:
        return False, "paths do not cover all edges of K_n"
    bad = [ed for ed in allE if cover[ed] != 2]
    if bad:
        return False, "%d edges not covered exactly twice" % len(bad)
    # (3) orthogonality
    for i in range(n):
        for j in range(i+1, n):
            s = len(E[i] & E[j])
            if s != 1:
                return False, "paths %d,%d share %d edges" % (i, j, s)
    if verbose:
        print("  n=%d: %d Hamiltonian paths, all %d edges doubly covered, all %d path pairs share exactly 1 edge"
              % (n, n, len(allE), n*(n-1)//2))
    return True, "ok"

def mutate_tests(path_file):
    """Fail-closed tests: corrupted data must be rejected."""
    with open(path_file) as f:
        rows = [[int(x) for x in line.split()] for line in f if line.strip()]
    n = len(rows)
    tmp = path_file + ".mut"
    results = []
    # mutation A: swap two vertices in one path (breaks cover/orthogonality)
    m = [r[:] for r in rows]; m[0][1], m[0][2] = m[0][2], m[0][1]
    with open(tmp, "w") as f: f.write("\n".join(" ".join(map(str, r)) for r in m))
    results.append(check(tmp, verbose=False)[0])
    # mutation B: duplicate a path (breaks orthogonality)
    m = [r[:] for r in rows]; m[1] = m[0][:]
    with open(tmp, "w") as f: f.write("\n".join(" ".join(map(str, r)) for r in m))
    results.append(check(tmp, verbose=False)[0])
    # mutation C: reverse one path (edge set unchanged -> must still PASS)
    m = [r[:] for r in rows]; m[0] = m[0][::-1]
    with open(tmp, "w") as f: f.write("\n".join(" ".join(map(str, r)) for r in m))
    okC = check(tmp, verbose=False)[0]
    os.remove(tmp)
    return (results == [False, False]) and okC

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    files = sorted(glob.glob(os.path.join(here, "graphs", "odc_*.txt")))
    if not files:
        print("no data files found"); sys.exit(1)
    for fn in files:
        print("checking", os.path.basename(fn))
        ok, msg = check(fn)
        if not ok:
            print("  FAIL:", msg); sys.exit(1)
        if not mutate_tests(fn):
            print("  FAIL: mutation tests did not fail closed"); sys.exit(1)
        print("  mutation tests fail closed as required")
    print("[VERIFY PASS]")
    sys.exit(0)

main()
