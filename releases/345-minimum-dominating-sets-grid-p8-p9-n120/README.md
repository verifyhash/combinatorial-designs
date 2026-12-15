# Number of minimum dominating sets of the grid graphs P_8 x P_n and P_9 x P_n for n = 1..120 (OEIS A350820)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25244764.svg)](https://doi.org/10.5281/zenodo.25244764)

## Definition

For a graph G, a set D of vertices is *dominating* if every vertex of G is in D or
adjacent to a vertex of D. The *domination number* gamma(G) is the smallest size of
a dominating set, and T(m,n) denotes the number of dominating sets of size exactly
gamma(P_m x P_n) in the grid graph P_m x P_n (the m x n rook-step lattice with
unit-distance edges). The array T(m,n) read by antidiagonals is
[OEIS A350820](https://oeis.org/A350820); its main diagonal is
[OEIS A347632](https://oeis.org/A347632).

## Prior art (retrieved 2026-12-15)

* The A350820 b-file (946 terms) covers exactly the antidiagonals m+n <= 44, hence
  row m = 8 only for n <= 36 and row m = 9 only for n <= 35.
* A347632 lists only n = 1..22 (a(22) = 200997249200).
* Earlier verified rows of this array: T(5,40..120), T(6,39..120), T(7,38..120)
  (VerifyHash, <https://doi.org/10.5281/zenodo.PENDING>, dataset
  `minimum-dominating-sets-grid-pm-pn-a350820`).
* No published source gives T(8,n) for n >= 37 or T(9,n) for n >= 36.

## New verified values

`graphs/A350820_rows_m8_m9.txt` lists, for m = 8 and m = 9 and every n = 1..120, the
pair (gamma(P_m x P_n), T(m,n)). Lines flagged `P` (71 of them) lie inside the
published range m+n <= 44 and agree exactly with the A350820 b-file; the 169 lines
flagged `N` are new.

| m | n | gamma(P_m x P_n) | T(m,n) | status |
|---|---|---|---|---|
| 8 | 36 | 69 | 218568 | published |
| 8 | 37 | 71 | 916850 | **new** |
| 8 | 60 | 114 | 3265312 | **new** |
| 8 | 120 | 226 | 262592 | **new** |
| 9 | 35 | 75 | 781563 | published |
| 9 | 36 | 77 | 465440 | **new** |
| 9 | 60 | 127 | 3170320 | **new** |
| 9 | 120 | 252 | 95944704 | **new** |

## Verification

```
python3 verify_mds_count_grid.py
```

The verifier is zero-dependency. It recomputes gamma and T(m,n) for every line of the
data file from the graph definition, after first validating its computation against an
exhaustive enumeration of all 2^(m*n) vertex subsets on every grid with m*n <= 20, and
it includes fail-closed mutation tests. It prints `[VERIFY PASS]` and exits 0 only if
every value matches. (Full recomputation out to n = 120 takes on the order of ten
minutes.)

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T15:27:23Z`
- **Strongest Prior Published Record Checked:** OEIS A350820 b-file (946 terms, Stephan Mertens / Andrew Howroyd, https://oeis.org/A350820 and https://oeis.org/A350820/b350820.txt) and Stephan Mertens, 'Domination Polynomials of the Grid, the Cylinder, the Torus, and the King Graph' (arXiv:2408.08053, https://arxiv.org/abs/2408.08053, Tables 3 & 5), which cover exactly m+n <= 44 (row m=8 up to n=36 with T(8,36)=218568, row m=9 up to n=35 with T(9,35)=781563); OEIS A347632 (https://oeis.org/A347632) covers only the diagonal n=1..22.
- **Live External Sources Checked:**
  - https://oeis.org/A350820
  - https://oeis.org/A350820/b350820.txt
  - https://oeis.org/A347632
  - https://oeis.org/A350823
  - https://oeis.org/A350823/b350823.txt
  - https://arxiv.org/abs/2408.08053
  - https://arxiv.org/html/2408.08053v1
  - https://mathworld.wolfram.com/MinimumDominatingSet.html
<!-- VERIFYHASH_PRIOR_ART_END -->
