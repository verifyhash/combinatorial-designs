# Maximal independent sets in the 11 x n and 12 x n king graphs

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25255453.svg)](https://doi.org/10.5281/zenodo.25255453)

For the m x n king graph (vertices = cells of an m x n board, two cells adjacent iff they are
a king's move apart, i.e. they differ by at most 1 in each coordinate), let T(m,n) be the number
of maximal independent sets, equivalently the number of minimal vertex covers
(OEIS [A332347](https://oeis.org/A332347), array read by antidiagonals).

## New verified results

* Exact values of **T(11,n) for all 1 <= n <= 2000** and **T(12,n) for all 1 <= n <= 2000**
  (`graphs/king_mis_T_m11.txt`, `graphs/king_mis_T_m12.txt`).
* The **minimal linear recurrences** (equivalently, the denominators of the rational generating
  functions sum_n T(m,n) x^n) for these two rows (`graphs/king_mis_recurrences.json`):
  * row m = 11: order **564**, integer coefficients (largest 102 digits);
  * row m = 12: order **961**, integer coefficients (largest 192 digits).

Sample values:

| m | n | T(m,n) |
|---|---|---|
| 11 | 100 | 30564287261098963157981989669526856420664956111561243453807503396498490842337715937939897170405940681788685253096 |
| 12 | 100 | 269496006410897598377355574708961509357340932905421936242774046744489158217337000121251399006096495655242043892105511157474 |

(Full values, 2000 per row, are in the data files; T(11,2000) has 2244 decimal digits and
T(12,2000) has 2442 decimal digits.)

## Comparison with the live prior art

Live source retrieved 2026-12-15: <https://oeis.org/A332347> and its b-file
<https://oeis.org/A332347/b332347.txt>.

| | public prior art | this dataset |
|---|---|---|
| T(11,n) | n <= 21 (b-file, antidiagonals m+n <= 32) | n <= 2000, exact |
| T(12,n) | n <= 20 (b-file) | n <= 2000, exact |
| row generating functions | published only for m <= 4 (A000931, A107383, A332348, A332349) | rows 11 and 12, orders 564 and 961 |

Earlier VerifyHash datasets for this array cover other rows and symmetry classes; see
<https://github.com/verifyhash> for the full list.

## Verification

```
python3 -I verify_king_mis_rows_11_12.py
```

Prints `[VERIFY PASS]` and exits 0 only if all checks succeed. The script is dependency-free and
re-derives the king-graph column transfer system from scratch, cross-checks it against
brute-force enumeration over all 2^(mn) subsets on small boards, against the published
A332347 b-file values for rows 11 and 12, and against independent modular dynamic programming
covering every seed index of each recurrence; it then verifies the exact integer recurrence
identity on all listed terms and runs fail-closed mutation tests.

Runtime: a few minutes.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T21:20:46Z`
- **Strongest Prior Published Record Checked:** OEIS A332347 (Andrew Howroyd, b-file b332347.txt, 496 terms covering antidiagonals m+n <= 32): T(11,n) published only for n <= 21 (max T(11,21) = 755812525343885682905563) and T(12,n) published only for n <= 20 (max T(12,20) = 5912522817179907812265262), https://oeis.org/A332347 and https://oeis.org/A332347/b332347.txt; row generating functions/recurrences published on OEIS only for m <= 4 (A000931, A107383, A332348, A332349), and main diagonal A288956 only for n <= 18 (https://oeis.org/A288956).
- **Live External Sources Checked:**
  - https://oeis.org/A332347
  - https://oeis.org/A332347/b332347.txt
  - https://oeis.org/A332348
  - https://oeis.org/A332349
  - https://oeis.org/A288956
  - https://oeis.org/A107383
  - https://mathworld.wolfram.com/KingGraph.html
  - https://mathworld.wolfram.com/MaximalIndependentVertexSet.html
<!-- VERIFYHASH_PRIOR_ART_END -->
