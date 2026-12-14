# Point sets of 20, 21 and 22 points with many crossing-free matchings

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25212119.svg)](https://doi.org/10.5281/zenodo.25212119)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25206416.svg)](https://doi.org/10.5281/zenodo.25206416)

OEIS A063550: a(n) is the largest number of crossing-free matchings on a set of n points
in the plane (general position), a matching being floor(n/2) pairwise non-intersecting
segments with endpoints in the set and no common endpoint.

The live entry (https://oeis.org/A063550, retrieved 2026-12-14T17:35:12Z) lists
a(1..10) = 1, 1, 3, 3, 14, 12, 79, 56, 497, 311 and no value or bound for n >= 11.

This dataset gives explicit integer point sets in general position establishing:

| n  | live A063550 | this dataset (lower bound) |
|----|--------------|----------------------------|
| 20 | not listed   | a(20) >= 3919214           |
| 21 | not listed   | a(21) >= 81348539          |
| 22 | not listed   | a(22) >= 28751563          |

Files: `sets/points_n20.txt`, `sets/points_n21.txt`, `sets/points_n22.txt`, one `x y`
integer pair per line.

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

- **Verified (UTC):** `2026-12-14T21:07:18Z`
- **Strongest Prior Published Record Checked:** OEIS A063550 (https://oeis.org/A063550) lists exact maxima only for n<=10 (a(10)=311). Aichholzer et al. (Algorithmica 2024, doi:10.1007/s00453-023-01147-7) give exhaustive counts from the order-type database for even n<=10 only. Asinowski & Rote (CGTA 68 (2018), arXiv:1502.04925) give asymptotic constructions (double zigzag chain about 3.0532^n; double 11-chain about 3.0840^n) but no exact counts at n=20, 21 or 22. I found no published explicit lower bound for a(20), a(21) or a(22).
- **Live External Sources Checked:**
  - https://oeis.org/A063550
  - https://arxiv.org/abs/1502.04925
  - https://page.mi.fu-berlin.de/rote/Papers/pdf/Point+sets+with+many+non-crossing+matchings.pdf
  - https://link.springer.com/article/10.1007/s00453-023-01147-7
  - https://pmc.ncbi.nlm.nih.gov/articles/PMC10927806
  - https://arxiv.org/pdf/1902.09841
  - https://arxiv.org/pdf/1701.05909
  - https://arxiv.org/pdf/1012.5664
<!-- VERIFYHASH_PRIOR_ART_END -->
