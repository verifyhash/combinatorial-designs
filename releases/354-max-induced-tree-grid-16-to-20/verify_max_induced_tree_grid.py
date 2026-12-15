#!/usr/bin/env python3
"""Independent verifier for maximum induced trees in the n x n grid graph (OEIS A360921).

For each witness file graphs/tree_<n>x<n>_<k>.txt:
  * parse the n x n 0/1 grid ('O' = vertex kept, '.' = vertex deleted);
  * build the INDUCED subgraph of the n x n grid graph on the kept cells;
  * check it is connected and has |E| = |V| - 1  (<=> it is a tree);
  * check |V| == k == n^2 - A354673(n), where
        A354673(n) = ceil(n^2/3 - n/6 + 4/3) - ceil(n/2)   (n >= 3)
    is the (proven) decycling number of the n x n grid graph, so that
    n^2 - A354673(n) is an upper bound for any induced forest, hence for any
    induced tree.  Matching the bound certifies a(n) = k exactly.
Zero dependencies.  Prints [VERIFY PASS] and exits 0 only on full success.
"""
import os, re, sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))

def ceil_frac(x: Fraction) -> int:
    return -((-x.numerator) // x.denominator)

def decycling_ub(n: int) -> int:
    """Proven decycling number A354673(n) for n >= 3."""
    assert n >= 3
    return ceil_frac(Fraction(n * n, 3) - Fraction(n, 6) + Fraction(4, 3)) - ceil_frac(Fraction(n, 2))

def parse(path):
    rows = [ln.rstrip("\n") for ln in open(path) if ln.strip() != ""]
    n = len(rows)
    for r in rows:
        if len(r) != n:
            raise ValueError("not a square grid: %s" % path)
        if set(r) - set("O."):
            raise ValueError("bad characters in %s" % path)
    return n, rows

def analyse(n, rows):
    """Return (|V|, |E|, number_of_components) of the induced subgraph."""
    keep = [[rows[i][j] == 'O' for j in range(n)] for i in range(n)]
    V = sum(sum(r) for r in keep)
    E = 0
    for i in range(n):
        for j in range(n):
            if not keep[i][j]:
                continue
            if i + 1 < n and keep[i + 1][j]:
                E += 1
            if j + 1 < n and keep[i][j + 1]:
                E += 1
    seen = [[False] * n for _ in range(n)]
    comps = 0
    for si in range(n):
        for sj in range(n):
            if not keep[si][sj] or seen[si][sj]:
                continue
            comps += 1
            stack = [(si, sj)]
            seen[si][sj] = True
            while stack:
                i, j = stack.pop()
                for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    a, b = i + di, j + dj
                    if 0 <= a < n and 0 <= b < n and keep[a][b] and not seen[a][b]:
                        seen[a][b] = True
                        stack.append((a, b))
    return V, E, comps

def check_file(path, verbose=True):
    m = re.search(r"tree_(\d+)x(\d+)_(\d+)\.txt$", os.path.basename(path))
    if not m:
        raise ValueError("unexpected file name: %s" % path)
    n1, n2, k = int(m.group(1)), int(m.group(2)), int(m.group(3))
    n, rows = parse(path)
    if not (n1 == n2 == n):
        raise ValueError("file name size disagrees with content: %s" % path)
    V, E, comps = analyse(n, rows)
    if V != k:
        raise ValueError("%s: |V|=%d but file name claims %d" % (path, V, k))
    if comps != 1:
        raise ValueError("%s: induced subgraph has %d components (not connected)" % (path, comps))
    if E != V - 1:
        raise ValueError("%s: |E|=%d != |V|-1=%d (contains a cycle)" % (path, E, V - 1))
    ub = n * n - decycling_ub(n)
    if V != ub:
        raise ValueError("%s: |V|=%d does not meet the upper bound %d" % (path, V, ub))
    if verbose:
        print("  n=%2d  |V|=%3d  |E|=%3d  components=1  tree=yes  upper bound n^2-A354673(n)=%3d  OPTIMAL"
              % (n, V, E, ub))
    return n, V

def self_tests():
    """Fail-closed mutation tests: the checker must REJECT corrupted witnesses."""
    import tempfile, shutil
    src = sorted(os.listdir(os.path.join(HERE, "graphs")))[0]
    n, rows = parse(os.path.join(HERE, "graphs", src))
    V, E, comps = analyse(n, rows)
    tmp = tempfile.mkdtemp()
    try:
        def write(rws, name):
            p = os.path.join(tmp, name)
            open(p, "w").write("\n".join(rws) + "\n")
            return p
        # (1) adding a vertex must create a cycle or break the size/bound check
        mut = [list(r) for r in rows]
        placed = False
        for i in range(n):
            for j in range(n):
                if mut[i][j] == '.':
                    mut[i][j] = 'O'
                    placed = True
                    break
            if placed:
                break
        p = write(["".join(r) for r in mut], "tree_%dx%d_%d.txt" % (n, n, V + 1))
        try:
            check_file(p, verbose=False)
            print("MUTATION TEST FAILED: oversized grid accepted"); return False
        except ValueError:
            pass
        # (2) deleting a vertex: still a forest but misses the bound / disconnects
        mut = [list(r) for r in rows]
        done = False
        for i in range(n):
            for j in range(n):
                if mut[i][j] == 'O':
                    mut[i][j] = '.'
                    done = True
                    break
            if done:
                break
        p = write(["".join(r) for r in mut], "tree_%dx%d_%d.txt" % (n, n, V - 1))
        try:
            check_file(p, verbose=False)
            print("MUTATION TEST FAILED: undersized grid accepted"); return False
        except ValueError:
            pass
        # (3) a full grid (massively cyclic) must be rejected
        p = write(["O" * n] * n, "tree_%dx%d_%d.txt" % (n, n, n * n))
        try:
            check_file(p, verbose=False)
            print("MUTATION TEST FAILED: full grid accepted"); return False
        except ValueError:
            pass
        # (4) closed-form decycling numbers must reproduce published A354673 terms
        known = {3: 2, 4: 4, 5: 6, 6: 10, 7: 13, 8: 18, 9: 22, 10: 28, 11: 34,
                 12: 42, 13: 49, 14: 58, 15: 66, 16: 76, 17: 86, 18: 98, 19: 109, 20: 122}
        for nn, val in known.items():
            if decycling_ub(nn) != val:
                print("MUTATION TEST FAILED: A354673(%d) mismatch" % nn); return False
        # (5) published A360921 terms must equal n^2 - A354673(n)
        pub = {3: 7, 4: 12, 5: 19, 6: 26, 7: 36, 8: 46, 9: 59, 10: 72, 11: 87,
               12: 102, 13: 120, 14: 138, 15: 159}
        for nn, val in pub.items():
            if nn * nn - decycling_ub(nn) != val:
                print("MUTATION TEST FAILED: A360921(%d) mismatch" % nn); return False
        return True
    finally:
        shutil.rmtree(tmp)

def main():
    gdir = os.path.join(HERE, "graphs")
    files = sorted(os.listdir(gdir), key=lambda s: int(re.search(r"tree_(\d+)x", s).group(1)))
    if not files:
        print("no witness files found"); sys.exit(1)
    print("Verifying maximum induced trees in the n x n grid graph:")
    got = {}
    for fn in files:
        n, V = check_file(os.path.join(gdir, fn))
        got[n] = V
    print("Fail-closed mutation tests ...")
    if not self_tests():
        sys.exit(1)
    print("  all mutation tests rejected corrupted input, reference terms reproduced")
    print("Verified values a(n):", ", ".join("a(%d)=%d" % (n, got[n]) for n in sorted(got)))
    print("[VERIFY PASS]")
    sys.exit(0)

if __name__ == "__main__":
    main()
