# Point sets of 24 and 25 points with many crossing-free matchings

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25212408.svg)](https://doi.org/10.5281/zenodo.25212408)

OEIS A063550: a(n) is the largest number of crossing-free matchings on a set of n points
in the plane (general position), a matching being floor(n/2) pairwise non-intersecting
segments with endpoints in the set and no common endpoint.

The live entry (https://oeis.org/A063550, retrieved 2026-12-14T18:13:06Z) lists
a(1..10) = 1, 1, 3, 3, 14, 12, 79, 56, 497, 311 and no value or bound for n >= 11;
no exact published values for n >= 11 are known to us.

For asymptotic lower and upper bounds on crossing-free matchings of plane point sets,
see the standard constructions and bounds in the literature:
- A. García, M. Noy, and J. Tejel, "Lower bounds on the number of crossing-free subgraphs of K_N",
  *Computational Geometry: Theory and Applications* 16(4) (2000), 211–221 (double-chain
  construction, Theta*(3^n); computed with the exact counter in this bundle, the double chain
  gives 78,055,165 matchings for n = 24 with chains (12, 12) and 1,925,560,585 matchings for
  n = 25 with chains (12, 13)).
- M. Sharir and E. Welzl, "On the Number of Crossing-Free Matchings, Cycles, and Partitions",
  *SIAM Journal on Computing* 36(3) (2006), 695–720 (upper bound O(10.05^n), cited by OEIS A063550).
- A. Asinowski and G. Rote, "Point sets with many non-crossing perfect matchings",
  *Computational Geometry: Theory and Applications* 68 (2018), 7–33,
  https://arxiv.org/abs/1502.04925 (double zigzag chain, ~3.0532^n, and double r-chain, ~3.0930^n).

This dataset gives explicit integer point sets in general position establishing:

| n  | live A063550 | double chain | this dataset (lower bound) |
|----|--------------|--------------|----------------------------|
| 24 | not listed   | 78055165     | a(24) >= 126535233         |
| 25 | not listed   | 1925560585   | a(25) >= 3000196924        |

Files: `sets/points_n24.txt`, `sets/points_n25.txt`, one `x y` integer pair per line.

## Verification

    python3 verify_crossing_free_matchings.py

The verifier uses only exact integer arithmetic. It checks that no three points are
collinear and counts every matching with floor(n/2) segments exactly: points are taken in
lexicographic order, the lowest free point is either left unmatched (once, for odd n) or
paired with each admissible partner, partial matchings containing a crossing pair are
discarded, and the number of completions is memoised on the exact pair (set of free
points, set of still-allowed segments among them), which determines it. It then runs
fail-closed mutation tests (a point moved onto a line through two others is rejected; a
perturbed coordinate changes the count) and prints `[VERIFY PASS]` on success.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T21:18:22Z`
- **Strongest Prior Published Record Checked:** OEIS A063550 gives exact values only for n<=10. For n=24 and n=25 the only published results are asymptotic constructions. García–Noy–Tejel (CGTA 2000) give the double chain at Theta*(3^n). Asinowski & Rote (CGTA 68, 2018, arXiv:1502.04925) give the double zigzag chain at ~3.0532^n and double r-chains at ~3.0930^n. Neither gives an exact count for n=24 or n=25. The comparable baseline the README computes is the double chain: 78,055,165 for n=24 with chains (12,12) and 1,925,560,585 for n=25 with chains (12,13). I reproduced both numbers independently.
- **Live External Sources Checked:**
  - https://oeis.org/A063550 (lists a(1..10)=1,1,3,3,14,12,79,56,497,311 only; no terms or bounds for n>=11)
  - https://arxiv.org/abs/1502.04925 (Asinowski & Rote, Point sets with many non-crossing matchings, CGTA 68 (2018) 7-33; double zigzag ~3.0532^n, double chains up to ~3.0930^n; asymptotic only, no exact counts for n=24/25 found)
  - https://page.mi.fu-berlin.de/rote/Papers/pdf/Point+sets+with+many+non-crossing+matchings.pdf
  - https://web.mat.upc.edu/marc.noy/uploads/2013/05/Crossing-free-Kn.pdf (Garcia, Noy & Tejel 2000, double chain Theta*(3^n))
  - https://arxiv.org/pdf/1701.05909 (improvement of the Sharir-Welzl upper bound)
  - https://link.springer.com/article/10.1007/s00453-023-01147-7 (Algorithmica 2024, perfect matchings with crossings; exhaustive order-type data only for n<=10)
  - https://arxiv.org/pdf/1502.05332 (convex position minimizes; Catalan)
  - https://arxiv.org/pdf/1902.09841
<!-- VERIFYHASH_PRIOR_ART_END -->
