# Point sets of 17 points with many crossing-free matchings

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25212061.svg)](https://doi.org/10.5281/zenodo.25212061)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25206351.svg)](https://doi.org/10.5281/zenodo.25206351)

OEIS A063550: a(n) is the largest number of crossing-free matchings on a set of n points
in the plane (general position), a matching being floor(n/2) pairwise non-intersecting
segments with endpoints in the set and no common endpoint.

The live entry (https://oeis.org/A063550, retrieved 2026-12-14T17:07:16Z) lists
a(1..10) = 1, 1, 3, 3, 14, 12, 79, 56, 497, 311 and no value or bound for n >= 11.

This dataset gives explicit integer point sets in general position establishing:

| n  | live A063550 | this dataset (lower bound) |
|----|--------------|----------------------------|
| 17 | not listed   | a(17) >= 1138723           |

Files: `sets/points_n17.txt`, one `x y` integer pair per line. For context, 17 points in convex position admit `17 * C_8 = 24310` crossing-free 8-segment matchings (where `C_8 = 1430` is the 8th Catalan number; cf. OEIS A063549).

## Prior Art

No explicit value or lower bound for `a(17)` appears in OEIS A063550 (which lists exact values only for `n <= 10`). Prior literature establishes asymptotic bounds for crossing-free matchings:

- M. Sharir and E. Welzl, *"On the number of crossing-free matchings, cycles, and partitions"*, SIAM J. Comput. 36(3) (2006), 695–720 (cited in OEIS A063550; `O(10.0438^n)` upper bound).
- A. García, M. Noy, and J. Tejel, *"Lower bounds on the number of crossing-free subgraphs of K_N"*, Comput. Geom. 16(4) (2000), 211–221 (double chain construction giving `Theta*(3^n)` crossing-free perfect matchings for even `n`).
- A. Asinowski and G. Rote, *"Point sets with many non-crossing matchings"*, Comput. Geom. 68 (2018), 7–33, arXiv:1502.04925 (double r-chain construction giving `Omega(3.0930^n)` crossing-free perfect matchings for even `n`).

## Verification

    python3 verify_crossing_free_matchings.py

The verifier uses only exact integer arithmetic. It checks that no three points are
collinear, counts all crossing-free matchings with floor(n/2) = 8 segments via exhaustive
backtracking with crossing pruning (out of `17 * 15!! = 34459425` total 8-segment
matchings), and runs fail-closed mutation tests (a point moved onto a line through two
others is rejected; a perturbed coordinate changes the count). It prints `[VERIFY PASS]`
on success.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T21:05:00Z`
- **Strongest Prior Published Record Checked:** OEIS A063550 (https://oeis.org/A063550) lists only a(1..10) = 1,1,3,3,14,12,79,56,497,311 and gives no value or bound for n=17. The literature is asymptotic only: Sharir–Welzl (SIAM J. Comput. 36(3), 2006) give an O(10.0438^n) upper bound, You (arXiv:1701.05909) improves that upper bound, García–Noy–Tejel (Comput. Geom. 16, 2000) give the double chain at Theta*(3^n), and Asinowski–Rote (Comput. Geom. 68, 2018; arXiv:1502.04925) give Omega(3.0930^n) for even n with perfect matchings. The Algorithmica 2023 order-type tables cover only even n <= 10. No explicit published lower bound for a(17) was found, so this is a first-published explicit bound.
- **Live External Sources Checked:**
  - https://oeis.org/A063550
  - https://oeis.org/A063549
  - https://arxiv.org/pdf/1502.04925
  - https://page.mi.fu-berlin.de/rote/Papers/pdf/Point+sets+with+many+non-crossing+matchings.pdf
  - https://arxiv.org/pdf/1701.05909
  - https://arxiv.org/pdf/1502.05332
  - https://link.springer.com/article/10.1007/s00453-023-01147-7
  - https://pmc.ncbi.nlm.nih.gov/articles/PMC10927806
<!-- VERIFYHASH_PRIOR_ART_END -->
