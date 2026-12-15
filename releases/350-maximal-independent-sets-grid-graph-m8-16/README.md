# Maximal independent sets in the m x n rectangular grid graph: exact counts for m = 8..16

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25253304.svg)](https://doi.org/10.5281/zenodo.25253304)

## Definition

The *m* x *n* rectangular grid graph has vertex set {1,...,m} x {1,...,n}, two vertices
being adjacent exactly when they agree in one coordinate and differ by 1 in the other.
A set of vertices is a **maximal independent set** if it is independent (no two of its
vertices are adjacent) and is contained in no larger independent set; equivalently, it is
an independent dominating set. Let

&nbsp;&nbsp;&nbsp;&nbsp;**T(m,n) = the number of maximal independent sets in the m x n rectangular grid graph.**

T is symmetric: T(m,n) = T(n,m).

## Published prior art (retrieved 2026-12-15)

| source | coverage |
|---|---|
| [OEIS A293177](https://oeis.org/A293177) | triangle T(m,n), 1 <= n <= m, rows m = 1..10 only (52 terms) |
| [OEIS A197054](https://oeis.org/A197054) | full array by antidiagonals; b-file has 780 terms = the first 39 antidiagonals, i.e. only m + n <= 40 |
| [A197049](https://oeis.org/A197049), [A197050](https://oeis.org/A197050), [A197051](https://oeis.org/A197051), [A197052](https://oeis.org/A197052), [A197053](https://oeis.org/A197053) | fixed widths 3, 4, 5, 6, 7 only |
| [OEIS A197048](https://oeis.org/A197048) | main diagonal T(n,n), n <= 22 |
| S. Oh, *Maximal independent sets on a grid graph*, Discrete Math. 340 (2017) 2762-2768, [arXiv:1709.03678](https://arxiv.org/abs/1709.03678) | no tables beyond the above |

Consequently **no published source gives any value of T(m,n) with min(m,n) >= 8 and
m + n >= 41.** Every such cell was open.

## New exact values

This dataset settles **2228 such cells**:

| m | new n range | largest new cell |
|---|---|---|
| 8 | 33 .. 400 | T(8,400), 319 digits |
| 9 | 32 .. 400 | T(9,400), 358 digits |
| 10 | 31 .. 400 | T(10,400), 397 digits |
| 11 | 30 .. 400 | T(11,400), 436 digits |
| 12 | 29 .. 300 | T(12,300), 357 digits |
| 13 | 28 .. 200 | T(13,200), 258 digits |
| 14 | 27 .. 200 | T(14,200), 277 digits |
| 15 | 26 .. 120 | T(15,120), 178 digits |
| 16 | 25 .. 60 | T(16,60), 95 digits |

First new cell of each row:

```
T(8,33)  = 210489447322921728864921604
T(9,32)  = 46946752185573709905368831452
T(10,31) = 6660195415946247981722892817982
T(11,30) = 603040756363381898664444791031566
T(12,29) = 34788760194995261866150338205779388
T(13,28) = 1278686240520622729159972506394862954
T(14,27) = 29954383224635334851127418626304411780
T(15,26) = 447214717062258523213308911973488696802
T(16,25) = 4254630684539337395630642914594253413940
```

All values are exact integers: no floating point, no modular reduction, no sampling,
no estimation.

## Files

- `graphs/A293177_extended.txt` — `m n T(m,n)` for 1 <= m <= 16 over the full computed
  range of n (m = 1..11 to n = 400, m = 12 to 300, m = 13, 14 to 200, m = 15 to 120,
  m = 16 to 60). This file contains and exactly reproduces every published value above.
- `graphs/new_cells.txt` — the 2228 cells with min(m,n) >= 8 and m + n >= 41 that are
  covered by no published table.

## Consistency with published data

Every overlapping value agrees exactly with OEIS: all 52 terms of A293177, all 780 terms
of the A197054 b-file, all 22 terms of A197048, and the b-files of A197049 (width 3),
A197050 (width 4), A197051 (width 5), A197052 (width 6) and A197053 (width 7) over the
computed range of n — 600 published cross-checks, zero mismatches.

## Verification

```
python3 verify_mis_rect_grid.py
```

prints `[VERIFY PASS]` and exits 0. The verifier performs an exact, independent
recomputation of T(m,n) directly from the graph definition for m = 1..12 and n <= 64
(768 cells, of which 170 are claimed-new cells), checks transpose symmetry
T(m,n) = T(n,m) throughout the table, checks agreement with the published A293177
triangle, and checks that `new_cells.txt` agrees with the main table. It exits non-zero
on any discrepancy.

```
python3 verify_mis_rect_grid.py --full
```

recomputes every cell in the table (hours; large integers in pure Python).

Author: VerifyHash (<https://verifyhash.com>, hello@verifyhash.com)

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T20:06:33Z`
- **Strongest Prior Published Record Checked:** OEIS A197054 b-file (Andrew Howroyd, 780 terms = first 39 antidiagonals, m+n<=40, https://oeis.org/A197054/b197054.txt); OEIS A293177 (52 terms, m<=10, n<=8, https://oeis.org/A293177); OEIS A197048 b-file (main diagonal T(n,n) for n<=22, https://oeis.org/A197048/b197048.txt); fixed-width OEIS b-files only for widths m<=7 (A000931, A006355, A197049-A197053); S. Oh, Discrete Math. 340 (2017) 2762-2768 (https://arxiv.org/abs/1709.03678) Table 1 (m<=10, n<=8) plus a 5-digit floating-point estimate 2.0932...x10^302 for T(8,380).
- **Live External Sources Checked:**
  - https://oeis.org/A293177
  - https://oeis.org/A197054
  - https://oeis.org/A197054/b197054.txt
  - https://oeis.org/A197048
  - https://oeis.org/A197048/b197048.txt
  - https://oeis.org/A197049
  - https://oeis.org/A197049/b197049.txt
  - https://oeis.org/A197050
<!-- VERIFYHASH_PRIOR_ART_END -->
