# Number of minimal dominating sets of the grid graph P_6 x P_n, n = 1..20

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25242449.svg)](https://doi.org/10.5281/zenodo.25242449)

## Definition

Let G = P_6 x P_n be the 6 x n grid graph and let N[v] denote the closed
neighbourhood of a vertex v. A set D of vertices is a **minimal dominating set**
of G if

* (domination) |N[w] cap D| >= 1 for every vertex w of G, and
* (minimality) every v in D has a *private neighbour*: some w in N[v] with
  N[w] cap D = {v}.

The second condition is equivalent to no proper subset of D being dominating.
T(6,n) denotes the number of such sets.

## Values

| n | T(6,n) | status |
|---|---|---|
| 1 | 7 | published (OEIS A286847) |
| 2 | 75 | published (OEIS A286847) |
| 3 | 436 | published (OEIS A286847) |
| 4 | 4939 | published (OEIS A286847) |
| 5 | 40931 | published (OEIS A286847) |
| 6 | 349178 | published (OEIS A286847) |
| 7 | 3118754 | published (OEIS A286847) |
| 8 | 26797630 | published (OEIS A286847) |
| 9 | 235301802 | published (OEIS A286847) |
| 10 | 2048568369 | published (OEIS A286847) |
| 11 | 17851951996 | published (OEIS A286847) |
| 12 | 155844519542 | published (OEIS A286847) |
| 13 | 1358137487670 | **new** |
| 14 | 11847523461189 | **new** |
| 15 | 103314204837443 | **new** |
| 16 | 900919050012429 | **new** |
| 17 | 7857124862089946 | **new** |
| 18 | 68517871210066516 | **new** |
| 19 | 597529314762119570 | **new** |
| 20 | 5210887228731228969 | **new** |

## Comparison with the live prior art

* Live source: <https://oeis.org/A286847> (array T(m,n) of minimal dominating
  set counts of P_m x P_n, read by antidiagonals), retrieved 2026-12-15.
* The b-file <https://oeis.org/A286847/b286847.txt> lists 153 terms, i.e. the
  antidiagonals with m + n <= 18, so row 6 was published only up to
  T(6,12) = 155844519542. The diagonal entries appear in
  <https://oeis.org/A290382> (known through a(12)).
* The 8 values T(6,13) .. T(6,20) given above are new; T(6,1) .. T(6,12)
  reproduce the published terms exactly and serve as calibration.

## Verification

```
python3 -I verify_mds_grid.py
```

The verifier is zero-dependency. It (i) counts minimal dominating sets of
small boards by brute force over all vertex subsets, (ii) recomputes the whole
row independently, (iii) cross-checks both against every published value of
OEIS A286847 / A290382 that falls in range, and (iv) runs fail-closed mutation
tests. It prints `[VERIFY PASS]` and exits 0 only if every value above is
reproduced exactly.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T14:26:13Z`
- **Strongest Prior Published Record Checked:** OEIS A286847 (Andrew Howroyd, b-file https://oeis.org/A286847/b286847.txt, 153 terms covering antidiagonals m+n <= 18) publishes row m=6 only through T(6,12) = 155844519542; OEIS A290382 (main diagonal, updated Aug 2026 through a(12)) intersects row 6 only at T(6,6) = 349178, and no dedicated OEIS sequence or public repository covers P_6 x P_n for n >= 13.
- **Live External Sources Checked:**
  - https://oeis.org/A286847
  - https://oeis.org/A286847/b286847.txt
  - https://oeis.org/A290382
  - https://oeis.org/A286848
  - https://oeis.org/A398747
  - https://mathworld.wolfram.com/MinimalDominatingSet.html
  - https://mathworld.wolfram.com/GridGraph.html
  - https://github.com/chrispbsmolen?tab=repositories
<!-- VERIFYHASH_PRIOR_ART_END -->
