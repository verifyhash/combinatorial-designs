# A point set of 23 points with many crossing-free matchings

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25212303.svg)](https://doi.org/10.5281/zenodo.25212303)

OEIS A063550: a(n) is the largest number of crossing-free matchings on a set of n points
in the plane (general position), a matching being floor(n/2) pairwise non-intersecting
segments with endpoints in the set and no common endpoint.

The live entry (https://oeis.org/A063550, retrieved 2026-12-14T18:17:20Z) lists
a(1..10) = 1, 1, 3, 3, 14, 12, 79, 56, 497, 311 and no value or bound for n >= 11;
no exact published values for n >= 11 are known to us.

For asymptotic lower and upper bounds on crossing-free matchings of plane point sets,
see the standard constructions and bounds in the literature:
- A. García, M. Noy, and J. Tejel, "Lower bounds on the number of crossing-free subgraphs of K_N",
  *Computational Geometry: Theory and Applications* 16(4) (2000), 211–221 (double-chain
  construction, Theta*(3^n); on n = 23 points with chain sizes 11 and 12, the double chain
  has 257,038,860 crossing-free matchings, computed by the exact counter in this bundle).
- M. Sharir and E. Welzl, "On the Number of Crossing-Free Matchings, Cycles, and Partitions",
  *SIAM Journal on Computing* 36(3) (2006), 695–720 (upper bound O(10.05^n), cited by OEIS A063550).
- A. Asinowski and G. Rote, "Point sets with many non-crossing perfect matchings",
  *Computational Geometry: Theory and Applications* 68 (2018), 7–33,
  https://arxiv.org/abs/1502.04925 (double zigzag chain, ~3.0532^n, and double r-chain, ~3.0930^n).

This dataset gives an explicit integer point set in general position establishing:

| n  | live A063550 | double chain (11,12) | this dataset (lower bound) |
|----|--------------|----------------------|----------------------------|
| 23 | not listed   | 257038860            | a(23) >= 430896504         |

File: `sets/points_n23.txt`, one `x y` integer pair per line.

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

- **Verified (UTC):** `2026-12-14T21:14:15Z`
- **Strongest Prior Published Record Checked:** OEIS A063550 (https://oeis.org/A063550) lists exact maxima only up to n=10 (a(10)=311), so no value or bound for n=23 is published there. The best general constructions are asymptotic: García–Noy–Tejel's double chain, CGTA 16(4) (2000), Θ*(3^n); and Asinowski & Rote, CGTA 68 (2018), arXiv:1502.04925, with the double zigzag chain (~3.0532^n) and double r-chains (~3.0930^n). Neither gives an exact count for any 23-point set. The README's (11,12) double-chain baseline of 257,038,860 was reproduced independently. I found no published exact n=23 value that ties or beats 430,896,504.
- **Live External Sources Checked:**
  - https://oeis.org/A063550 (lists a(1..10)=1,1,3,3,14,12,79,56,497,311 only; cites Sharir–Welzl)
  - https://arxiv.org/abs/1502.04925 (Asinowski & Rote, CGTA 68 (2018) 7–33; PDF text extracted: Table 1 gives per-r-chain down-free matching counts and growth constants up to ~3.0930, Table 2 gives asymptotic pm/dfm/am; no exact count for any concrete 23-point set and no odd-n near-perfect maximum)
  - https://page.mi.fu-berlin.de/rote/Papers/pdf/Point+sets+with+many+non-crossing+matchings.pdf
  - https://arxiv.org/pdf/1012.5664 (Bounds on the maximum multiplicity of some common geometric graphs)
  - https://arxiv.org/pdf/1902.09841 (Huemer–Pilz–Silveira, production matrices; plane graphs, not exact matching counts)
  - https://link.springer.com/article/10.1007/s00453-023-01147-7 (Aichholzer et al., Perfect Matchings with Crossings, Algorithmica 2024; exhaustive tables only for n=6,8,10)
  - https://publications.ist.tugraz.at/abstracts/ahhhkv-npg-06/index.html (Aichholzer et al., On the number of plane graphs, SODA 2006)
<!-- VERIFYHASH_PRIOR_ART_END -->
