# Maximal independent sets in the m x n rectangular grid graph: exact counts for m = 17 and m = 18

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25254229.svg)](https://doi.org/10.5281/zenodo.25254229)

## Definition

The *m* x *n* rectangular grid graph is the Cartesian product P_m box P_n: its vertices are
the pairs (i,j) with 1 <= i <= m, 1 <= j <= n, two vertices being adjacent exactly when they
agree in one coordinate and differ by 1 in the other. A set S of vertices is **independent**
if no two of its vertices are adjacent, and **maximal independent** if moreover every vertex
outside S has a neighbour in S (equivalently, S is an independent dominating set). Put

&nbsp;&nbsp;&nbsp;&nbsp;**T(m,n) = the number of maximal independent sets in P_m box P_n.**

T is symmetric: T(m,n) = T(n,m).

## Published prior art (live sources retrieved 2026-12-15)

| source | coverage |
|---|---|
| [OEIS A293177](https://oeis.org/A293177) | triangle T(m,n), 52 terms: rows m = 1..8 complete, then T(9,1..8) and T(10,1..8); **nothing with m >= 11** |
| [OEIS A197054](https://oeis.org/A197054) | array by antidiagonals, b-file 780 terms = exactly the cells with m + n <= 40 |
| [A197049](https://oeis.org/A197049)-[A197053](https://oeis.org/A197053) | fixed widths 3, 4, 5, 6, 7 only |
| [OEIS A197048](https://oeis.org/A197048) | main diagonal T(n,n) only |
| S. Oh, *Maximal independent sets on a grid graph*, Discrete Math. 340 (2017) 2762-2768, [arXiv:1709.03678](https://arxiv.org/abs/1709.03678) | no tables beyond the above |
| earlier VerifyHash dataset [maximal-independent-sets-grid-graph-m8-16](https://github.com/verifyhash/maximal-independent-sets-grid-graph-m8-16) | T(m,n) for m = 8..16 only |
| earlier VerifyHash dataset [maximal-independent-sets-grid-graph-rows-8-10-n1200](https://github.com/verifyhash/maximal-independent-sets-grid-graph-rows-8-10-n1200) | T(m,n) for m = 8, 9, 10, n <= 1200 |

Hence for m = 17 the published range stops at n = 23, and for m = 18 at n = 22, and no
earlier dataset covers any m >= 17.

## New exact values

`graphs/A293177_rows_17_18.txt` gives T(17,n) for n = 1..45 and T(18,n) for n = 1..40
(85 cells; 45 of them reproduce the published A197054 values exactly, and the remaining
**40 cells are new**: m = 17 with n = 24..45, and m = 18 with n = 23..40).

Smallest new cell of each row:

```
T(17,24) = 25795817840077616001249052569459896024690
T(18,23) = 99670747988344621814982790954686155075614
```

Largest values in the dataset:

```
T(17,45) = 4030617335216666926936600632697402692527336532426647601386987489431912241654
T(18,40) = 141910758617752806709807095924396720059394025172157743807851329807228596
```

All values are exact integers.

## Verification

```
python3 verify_mis_grid_rows_17_18.py            # full: recomputes all 85 cells (several minutes, a few GB RAM)
python3 verify_mis_grid_rows_17_18.py --quick    # fast subset: n <= 24 of each row
```

The verifier is dependency-free. It (1) cross-checks a brute-force enumeration over all
vertex subsets of tiny grids, (2) reproduces all 52 published terms of A293177 and checks
all 45 published A197054 cells present in the dataset, (3) recomputes every listed value
from the graph definition, and (4) runs fail-closed mutation tests. It prints
`[VERIFY PASS]` and exits 0 only when every exact check succeeds.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T20:43:10Z`
- **Strongest Prior Published Record Checked:** OEIS A197054 b-file by Andrew Howroyd (https://oeis.org/A197054/b197054.txt, 780 terms = first 39 antidiagonals covering m + n <= 40, stopping at T(17, 23) and T(18, 22)); OEIS A197048 b-file (https://oeis.org/A197048/b197048.txt, main diagonal T(n, n) for n <= 22); OEIS A293177 (https://oeis.org/A293177, 52 terms for m <= 10, n <= 8); OEIS A197049-A197053 (fixed widths m = 3..7); S. Oh, Discrete Math. 340(12) (2017) 2762-2768 (https://arxiv.org/abs/1709.03678); and prior VerifyHash release 350 (https://github.com/verifyhash/combinatorial-designs/tree/main/releases/350-maximal-independent-sets-grid-graph-m8-16, covering m = 8..16 only).
- **Live External Sources Checked:**
  - https://oeis.org/A293177
  - https://oeis.org/A197054
  - https://oeis.org/A197054/b197054.txt
  - https://oeis.org/A197048
  - https://oeis.org/A197048/b197048.txt
  - https://oeis.org/A197049
  - https://oeis.org/A197050
  - https://oeis.org/A197051
<!-- VERIFYHASH_PRIOR_ART_END -->
